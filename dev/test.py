from typing import Final, TypeVar

import schemas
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
        self._allowed_versions = ['v4', 'v3', 'v2']
        client = Session()
        self.api = self._get_api(url, client)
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
        if username_or_email and password:
            self.login(username_or_email, password)

    def _get_api(self, url: str, client: T) -> LemmyAPI[T]:
        for version in self._allowed_versions:
            try:
                api = LemmyAPI(client, base_url=url, version=version)
                # Check a public endpoint with the current version
                # to see if we get a 200
                api.GetSite()
                return api
            except Exception:
                continue
        raise RuntimeError(
            f'{url}: Does not support any of {self._allowed_versions}'
        )

    def login(self, username_or_email: str, password: str) -> None:
        jwt = self.api.Login(
            username_or_email=username_or_email,
            password=password,
        ).get('jwt', None)
        if jwt is None:
            raise PermissionError(f'Unable to login: {username_or_email}')
        self.api.client.cookies['jwt'] = jwt
        self._is_logged_in = True

    def logout(self) -> None:
        if self._is_logged_in:
            self.api.Logout()
            self._is_logged_in = False

    @property
    def logged_in(self) -> bool:
        return self._is_logged_in

    @property
    def me(self) -> schemas.MyUserInfo | None:
        if self.logged_in:
            return self.api.GetMyUser()

    @property
    def nodeinfo(self) -> schemas.NodeInfo:
        return self.api.Nodeinfo()

    @property
    def site(self) -> schemas.GetSiteResponse:
        return self.api.GetSite()

    @property
    def communities(self) -> list[schemas.Community]:
        if self.version in {'v2', 'v3'}:
            key = 'communities'
            page = self.api.ListCommunities(limit=1000)
        else:
            key = 'items'
            page = self.api.ListCommunities()
        communities = [c['community'] for c in page.get(key, [])]
        while (next_page := page.get('next_page')) is not None:
            page = self.api.ListCommunities(page_cursor=next_page)
            communities.extend([c['community'] for c in page.get(key, [])])
        return communities


if __name__ == '__main__':
    lemmy = Lemmy('https://lemmy.ml')
    print(lemmy.nodeinfo.get('software', {}).get('repository'))
    print(lemmy.api.version)
    lemmy.api.client.post
