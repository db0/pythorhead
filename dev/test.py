from datetime import datetime, timezone
from io import TextIOWrapper
from pathlib import Path
from typing import Final, TypeVar, overload

import components
from endpoints import ClientLike, LemmyAPI
from requests import Session

T = TypeVar('T', bound=ClientLike)


def get_version():
    return 'v0.34.4'


class Lemmy:
    def __init__(
        self,
        url: str,
        username_or_email: str | None = None,
        password: str | None = None,
    ) -> None:
        url = url.rstrip('/')
        self._allowed_versions = ['v4']  # , 'v3', 'v2'
        client = Session()
        self.api, self._site = self._get_api(url, client)
        self.version: Final = self.api.version

        self.api.headers = {
            'Content-Type': 'application/json',
            "Sec-Fetch-Dest": "document",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "none",
            "Sec-Fetch-User": "?1",
            "Sec-GPC": "1",
            "User-Agent": f"pythorhead/{get_version()}",
        }

        self._is_logged_in = False
        self._logged_in_at: datetime | None = None
        if username_or_email and password:
            self.login(username_or_email=username_or_email, password=password)

    def _get_api(self, url: str, client: T) -> tuple[LemmyAPI[T], components.GetSiteResponse]:
        for version in self._allowed_versions:
            try:
                api = LemmyAPI(client, base_url=url, version=version)
                # Check a public endpoint with the current version
                # to see if we get a 200
                site = api.GetSite()
                return api, site
            except Exception:
                continue
        raise RuntimeError(
            f'{url}: Does not support any of {self._allowed_versions}',
        )

    def login(self, username_or_email: str, password: str,
              *,
              stay_logged_in: bool = False,
              totp_2fa_token: str | None = None,
        ) -> None:
        """Login to the host instance.

        Params:
            username_or_email: ...
            password: ...
            stay_logged_in: ...
            totp_2fa_token: ...
        """
        if not self.logged_in:
            jwt = self.api.Login(
                username_or_email=username_or_email,
                password=password,
                stay_logged_in=stay_logged_in,
                totp_2fa_token=totp_2fa_token,
            ).jwt
            if jwt is None:
                raise PermissionError(f'Unable to login: {username_or_email}')
            self.api.client.cookies['jwt'] = jwt
            self._is_logged_in = True
            if stay_logged_in:
                self._logged_in_at = None
            self._logged_in_at = datetime.now(tz=timezone.utc)

    def logout(self) -> None:
        if self._is_logged_in:
            self.api.Logout()
            self._is_logged_in = False

    @property
    def logged_in(self) -> bool:
        return self._is_logged_in

    @property
    def me(self) -> components.MyUserInfo | None:
        if self.logged_in:
            return self.api.GetMyUser()

    @property
    def nodeinfo(self) -> components.NodeInfo:
        return self.api.Nodeinfo()

    @property
    def site(self) -> components.GetSiteResponse:
        return self._site

    def communities(self) -> list[components.Community]:
        page = self.api.ListCommunities(sort='active_daily', type_='all')
        communities = [components.Community(c['community']) for c in page.items]
        while next_page := page.next_page:
            page = self.api.ListCommunities(page_cursor=next_page)
            communities.extend([components.Community(c['community']) for c in page.items])
        return communities

    @overload
    def backup_user(self, to: None = None) -> str: ...
    @overload
    def backup_user(self, to: Path | str | TextIOWrapper) -> None: ...
    def backup_user(self, to: Path | str | TextIOWrapper | None = None) -> str | None:
        backup = self.api.ExportUserSettings()
        if to is None:
            return backup
        if not isinstance(to, TextIOWrapper):
            to = open(to, 'wt')
        to.write(backup)
        to.flush()
        to.close()


if __name__ == '__main__':
    lemmy = Lemmy('https://ds9.lemmy.ml', username_or_email='pythorhead_2', password='PMg1yv!1^Y3cHrZ6Y0c$G*2q!M4PXn')
    print(lemmy.api.version)
