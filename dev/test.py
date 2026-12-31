
import json
import logging
from collections.abc import Callable
from functools import wraps
from pathlib import Path
from typing import Any

# Allow the messages to be written in other config formats
try:
    import toml
except ImportError:
    toml = None
try:
    import yaml
except ImportError:
    yaml = None

from endpoints import LemmyAPI, T

# from httpx import Client
from requests import Session as Client
from typing_extensions import Literal

MessageDict = dict[str, dict[Literal['ok', 'err'], str]]


DEFAULT_MESSAGES: MessageDict = {}


def _load_messages(custom_messages: Path) -> MessageDict:
    """Load ok/err messages for endpoints from a config.

    Format:
        `{<EndpointName>: {'ok': '...', 'err': '...'}, ...}`

    Note:
        For `ok` responses, the message will be formatted with the avaiable data in the json response:
        ```
        response = {'name': 'My Item', 'id': 1}
        ok_message = '[OK] Got {name}:{id} {}'
        logged_message = '[]'
        ```
    """
    if custom_messages.suffix == '.json':
        m_dict = json.loads(custom_messages.read_text())
    elif custom_messages.suffix in ('.yml', '.yaml'):
        if yaml is not None:
            m_dict = yaml.full_load(custom_messages.read_text())
        else:
            raise ValueError('pyyaml is not available, please use toml or json')
    elif custom_messages.suffix == '.toml':
        if toml is not None:
            m_dict = toml.loads(custom_messages.read_text())
        else:
            raise ValueError('toml is not available, please use yaml or json')
    else:
        raise ValueError(
            f'Unknown file format {custom_messages.suffix}, must be one yaml/yml, json, toml',
        )

    return m_dict


def _wrap_api(
    api: LemmyAPI[T],
    raise_exceptions: bool,
    logger: logging.Logger,
    custom_messages: MessageDict | Path | str | None = None,
) -> LemmyAPI[T]:
    if isinstance(custom_messages, str):
        custom_messages = Path(custom_messages)
    if isinstance(custom_messages, Path):
        custom_messages = _load_messages(custom_messages)
    if isinstance(custom_messages, dict):
        DEFAULT_MESSAGES.update(custom_messages)

    def _logged_endpoint(endpoint: Callable[..., Any]) -> Any:
        messages = DEFAULT_MESSAGES.get(endpoint.__name__)
        if not messages:
            messages = {
                'ok': '{__meth_name}',
                'err': '{__meth_name} {__exc}',
            }

        @wraps(endpoint)
        def _inner(*args: Any, **kwargs: Any) -> Any:
            try:
                res = endpoint(*args, **kwargs)
                logger.info(messages['ok'].format(**res, __meth_name=endpoint.__name__))
                return res
            except Exception as exc:
                logger.error(messages['err'].format(__meth_name=endpoint.__name__, __exc=exc))
                if raise_exceptions:
                    raise exc
                return {}

    for name, endpoint in vars(api).items():
        if not callable(endpoint) or name.startswith('_'):
            continue
        setattr(api, name, _logged_endpoint(endpoint))

    return api


def _apply_requests_timeout_adapters(client: T, timeout: int = 3) -> T:
    from requests.adapters import HTTPAdapter

    class timeout_adapter(HTTPAdapter):
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            self.timeout = kwargs.pop("timeout", None)
            super().__init__(*args, **kwargs)

        def send(self, *args: Any, **kwargs: Any) -> Any:
            kwargs['timeout'] = kwargs.get('timeout', getattr(self, 'timeout', None))
            return super().send(*args, **kwargs)

    client.mount('http://', timeout_adapter(timeout=timeout))  # type: ignore (using requests)
    client.mount('https://', timeout_adapter(timeout=timeout))  # type: ignore (using requests)
    return client


def _apply_timeout(client: T, timeout: int = 3) -> T:
    try:
        # httpx client timout
        client.timeout = timeout  # type: ignore (using httpx)
    except AttributeError:
        # requests timeout adapters
        _apply_requests_timeout_adapters(client, timeout=timeout)
    return client


class Lemmy:
    def __init__(self, api_base_url: str, raise_exceptions: bool = False, request_timeout: int = 3,
        *,
        username_or_email: str | None = None,
        password: str | None = None,
        stay_logged_in: bool = False,
        totp: str | None = None,
    ) -> None:
        client = _apply_timeout(Client(), timeout=request_timeout)
        logger = logging.getLogger(name=f'{type(self).__name__}({api_base_url})')
        api = LemmyAPI(client=client, base_url=api_base_url)
        self.logger = logger
        # Add logging and exception skipping to the api
        self.api = _wrap_api(api=api, raise_exceptions=raise_exceptions, logger=logger)
        self.__logged_in = False
        if username_or_email and password:
            self.login(
                username_or_email=username_or_email,
                password=password,
                stay_logged_in=stay_logged_in,
                totp=totp,
            )

    def is_logged_in(self) -> bool:
        return self.__logged_in

    @property
    def logged_in(self) -> bool:
        return self.is_logged_in()

    def login(self, username_or_email: str, password: str, totp: str | None = None, *, stay_logged_in: bool = False):
        jwt = self.api.Login(
            username_or_email=username_or_email,
            password=password,
            stay_logged_in=stay_logged_in,
            totp_2fa_token=totp,
        ).get('jwt')
        if jwt:
            self.api.cookies['jwt'] = jwt
            self.__logged_in = True

    log_in = login

    def logout(self) -> None:
        if self.logged_in:
            if self.api.Logout()['success']:
                self.__logged_in = False

    log_out = logout


if __name__ == '__main__':
    ...