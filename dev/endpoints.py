from __future__ import annotations

from collections.abc import MutableMapping
from typing import Any, Generic, Protocol, TypeVar

import schemas
from typing_extensions import Unpack


class ResponseLike(Protocol):
    """Protocol that defines minimal interface for Response objects."""
    def raise_for_status(self) -> Any: ...
    def json(self, **kwargs: Any) -> Any: ...


class ClientLike(Protocol):
    """Protocol that defines minimal interface for Client objects."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self.headers: MutableMapping[str, str]
        self.cookies: MutableMapping[str, str]

    def get(*args: Any, **kwargs: Any) -> ResponseLike: ...
    def put(self, *args: Any, **kwargs: Any) -> ResponseLike: ...
    def post(self, *args: Any, **kwargs: Any) -> ResponseLike: ...
    def patch(self, *args: Any, **kwargs: Any) -> ResponseLike: ...
    def delete(self, *args: Any, **kwargs: Any) -> ResponseLike: ...


T = TypeVar("T", bound=ClientLike)


class LemmyAPI(Generic[T]):
    def __init__(self, client: T, base_url: str | None = None, version: str | None = None) -> None:
        self.client = client
        self.version = version or "v4"

        # Allow httpx.Client base_url to bubble either way (arg takes precedence)
        self.base_url = base_url.rstrip("/") if base_url else str(getattr(self.client, "base_url", ""))
        if hasattr(self.client, "base_url"):
            setattr(self.client, "base_url", self.base_url)

    @property
    def url(self) -> str:
        """Get the base URL of the api"""
        return self.base_url or str(getattr(self.client, "base_url", ""))

    @url.setter
    def url(self, url: str) -> None:
        self.base_url = url
        # Allow passing to httpx Client objects
        if hasattr(self.client, "base_url"):
            setattr(self.client, "base_url", url)

    @property
    def headers(self) -> MutableMapping[str, str]:
        """Get the base client headers (attached to every request)"""
        return self.client.headers

    @headers.setter
    def headers(self, headers: MutableMapping[str, str]) -> None:
        self.client.headers = headers

    @property
    def cookies(self) -> MutableMapping[str, str]:
        """Get the base client cookies (attached to every request)"""
        return self.client.cookies

    @cookies.setter
    def cookies(self, cookies: MutableMapping[str, str]) -> None:
        self.client.cookies = cookies

    def GetSite(
        self,
    ) -> schemas.GetSiteResponse:
        """Gets the site, and your user data.

        Returns:
            schemas.GetSiteResponse
        """

        url = "/".join([self.url, "api/{version}/site".format(version=self.version)])
        r = self.client.get(url=url)
        r.raise_for_status()
        return r.json()

    def CreateSite(
        self,
        **kwargs: Unpack[schemas.CreateSite],
    ) -> schemas.SiteResponse:
        """Create your site.

        Returns:
            schemas.SiteResponse
        """

        url = "/".join([self.url, "api/{version}/site".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def EditSite(
        self,
        **kwargs: Unpack[schemas.EditSite],
    ) -> schemas.SiteResponse:
        """Edit your site.

        Returns:
            schemas.SiteResponse
        """

        url = "/".join([self.url, "api/{version}/site".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GenerateTotpSecret(
        self,
    ) -> schemas.GenerateTotpSecretResponse:
        """Generate a TOTP / two-factor secret.

        Generate a TOTP / two-factor secret.
        Afterwards you need to call `/account/auth/totp/edit` with a valid token to enable it.

        Returns:
            schemas.GenerateTotpSecretResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/totp/generate".format(version=self.version)])
        r = self.client.post(url=url)
        r.raise_for_status()
        return r.json()

    def GetMyUser(
        self,
    ) -> schemas.MyUserInfo:
        """Get data of current user.

        Returns:
            schemas.MyUserInfo
        """

        url = "/".join([self.url, "api/{version}/account".format(version=self.version)])
        r = self.client.get(url=url)
        r.raise_for_status()
        return r.json()

    def DeleteAccount(
        self,
        **kwargs: Unpack[schemas.DeleteAccount],
    ) -> schemas.SuccessResponse:
        """Delete your account.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ExportUserSettings(
        self,
    ) -> str:
        """Export a backup of your user settings.

        Export a backup of your user settings, including your saved content,
        followed communities, and blocks.

        Returns:
            str
        """

        url = "/".join([self.url, "api/{version}/account/settings/export".format(version=self.version)])
        r = self.client.get(url=url)
        r.raise_for_status()
        return r.json()

    def ImportUserSettings(
        self,
        **kwargs: Unpack[schemas.UserSettingsBackup],
    ) -> schemas.SuccessResponse:
        """Import a backup of your user settings.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/settings/import".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListLogins(
        self,
    ) -> schemas.ListLoginsResponse:
        """List login tokens for your user

        Returns:
            schemas.ListLoginsResponse
        """

        url = "/".join([self.url, "api/{version}/account/login/list".format(version=self.version)])
        r = self.client.get(url=url)
        r.raise_for_status()
        return r.json()

    def ValidateAuth(
        self,
    ) -> schemas.SuccessResponse:
        """Returns an error message if your auth token is invalid

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/validate_auth".format(version=self.version)])
        r = self.client.get(url=url)
        r.raise_for_status()
        return r.json()

    def ListMedia(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> schemas.PagedResponse_LocalImageView_:
        """List all the media for your account.

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            schemas.PagedResponse_LocalImageView_
        """

        url = "/".join([self.url, "api/{version}/account/media/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def DeleteMedia(
        self,
        **kwargs: Unpack[schemas.DeleteImageParamsI],
    ) -> schemas.SuccessResponse:
        """Delete media for your account.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/media".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def AdminDeleteMedia(
        self,
        **kwargs: Unpack[schemas.DeleteImageParamsI],
    ) -> schemas.SuccessResponse:
        """Delete any media. (Admin only)

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/image".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def UploadImage(
        self,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> schemas.UploadImageResponse:
        """Upload an image to the server.

        Returns:
            schemas.UploadImageResponse
        """

        url = "/".join([self.url, "api/{version}/image".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def AdminListMedia(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> schemas.PagedResponse_LocalImageView_:
        """List all the media known to your instance.

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            schemas.PagedResponse_LocalImageView_
        """

        url = "/".join([self.url, "api/{version}/image/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def EditTotp(
        self,
        **kwargs: Unpack[schemas.EditTotp],
    ) -> schemas.EditTotpResponse:
        """Enable / Disable TOTP / two-factor authentication.

        To enable, you need to first call `/account/auth/totp/generate` and then pass a valid token to this.

        Disabling is only possible if 2FA was previously enabled. Again it is necessary to pass a valid token.

        Returns:
            schemas.EditTotpResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/totp/edit".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetModlog(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        bulk_action_parent_id: schemas.ModlogId | None = None,
        show_bulk: bool | None = None,
        comment_id: schemas.CommentId | None = None,
        post_id: schemas.PostId | None = None,
        other_person_id: schemas.PersonId | None = None,
        listing_type: schemas.ListingType | schemas.ListingType_Opts | None = None,
        type_: schemas.ModlogKindFilter | schemas.ModlogKindFilter_Opts | None = None,
        community_id: schemas.CommunityId | None = None,
        mod_person_id: schemas.PersonId | None = None,
    ) -> schemas.PagedResponse_ModlogView_:
        """Get the modlog.

        Params:
            limit: ...
            page_cursor: ...
            bulk_action_parent_id: Return only child entries triggered by this parent modlog action.
            show_bulk: When `true` show all. When `false` or `None`, hide bulk actions (default).
            comment_id: Filter by comment.
            post_id: Filter by post. Will include comments of that post.
            other_person_id: Filter by the other / modded person.
            listing_type: Filter by listing type. When not using All, it will remove the non-community modlog entries,
                such as site bans, instance blocks, adding an admin, etc.
            type_: Filter by the modlog action type.
            community_id: Filter by the community.
            mod_person_id: Filter by the moderator.

        Returns:
            schemas.PagedResponse_ModlogView_
        """

        url = "/".join([self.url, "api/{version}/modlog".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "bulk_action_parent_id": bulk_action_parent_id,
            "show_bulk": show_bulk,
            "comment_id": comment_id,
            "post_id": post_id,
            "other_person_id": other_person_id,
            "listing_type": listing_type,
            "type_": type_,
            "community_id": community_id,
            "mod_person_id": mod_person_id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def Search(
        self,
        search_term: str,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        show_nsfw: bool | None = None,
        post_url_only: bool | None = None,
        title_only: bool | None = None,
        listing_type: schemas.ListingType | schemas.ListingType_Opts | None = None,
        time_range_seconds: int | None = None,
        type_: schemas.SearchType | schemas.SearchType_Opts | None = None,
        creator_username: str | None = None,
        creator_id: schemas.PersonId | None = None,
        community_name: str | None = None,
        community_id: schemas.CommunityId | None = None,
    ) -> schemas.SearchResponse:
        """Search lemmy. If `search_term` is a url it also attempts to fetch it, just like `resolve_object`.

        Params:
            search_term: The search query. Can be a plain text, or an object ID which will be resolved
                (eg `https://lemmy.world/comment/1` or `!fediverse@lemmy.ml`).
            limit: ...
            page_cursor: ...
            show_nsfw: If true, then show the nsfw posts (even if your user setting is to hide them)
            post_url_only: ...
            title_only: ...
            listing_type: ...
            time_range_seconds: Filter to within a given time range, in seconds.
                IE 60 would give results for the past minute.
            type_: ...
            creator_username: ...
            creator_id: ...
            community_name: ...
            community_id: ...

        Returns:
            schemas.SearchResponse
        """

        url = "/".join([self.url, "api/{version}/search".format(version=self.version)])
        params: dict[str, Any] | None = {
            "search_term": search_term,
            "limit": limit,
            "page_cursor": page_cursor,
            "show_nsfw": show_nsfw,
            "post_url_only": post_url_only,
            "title_only": title_only,
            "listing_type": listing_type,
            "time_range_seconds": time_range_seconds,
            "type_": type_,
            "creator_username": creator_username,
            "creator_id": creator_id,
            "community_name": community_name,
            "community_id": community_id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def ResolveObject(
        self,
        q: str,
    ) -> schemas.ResolveObjectView:
        """Fetch a non-local / federated object.

        Params:
            q: Can be the full url, or a shortened version like: !fediverse@lemmy.ml

        Returns:
            schemas.ResolveObjectView
        """

        url = "/".join([self.url, "api/{version}/resolve_object".format(version=self.version)])
        params: dict[str, Any] | None = {
            "q": q,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def CreateCommunity(
        self,
        **kwargs: Unpack[schemas.CreateCommunity],
    ) -> schemas.CommunityResponse:
        """Create a new community.

        Returns:
            schemas.CommunityResponse
        """

        url = "/".join([self.url, "api/{version}/community".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetCommunity(
        self,
        name: str | None = None,
        id: schemas.CommunityId | None = None,
    ) -> schemas.GetCommunityResponse:
        """Get / fetch a community.

        Params:
            name: Example: star_trek , or star_trek@xyz.tld
            id: ...

        Returns:
            schemas.GetCommunityResponse
        """

        url = "/".join([self.url, "api/{version}/community".format(version=self.version)])
        params: dict[str, Any] | None = {
            "name": name,
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def EditCommunity(
        self,
        **kwargs: Unpack[schemas.EditCommunity],
    ) -> schemas.CommunityResponse:
        """Edit a community.

        Returns:
            schemas.CommunityResponse
        """

        url = "/".join([self.url, "api/{version}/community".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteCommunity(
        self,
        **kwargs: Unpack[schemas.DeleteCommunity],
    ) -> schemas.CommunityResponse:
        """Delete a community.

        Returns:
            schemas.CommunityResponse
        """

        url = "/".join([self.url, "api/{version}/community".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListCommunities(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        search_title_only: bool | None = None,
        search_term: str | None = None,
        multi_community_id: schemas.MultiCommunityId | None = None,
        show_nsfw: bool | None = None,
        time_range_seconds: int | None = None,
        sort: schemas.CommunitySortType | schemas.CommunitySortType_Opts | None = None,
        type_: schemas.ListingType | schemas.ListingType_Opts | None = None,
    ) -> schemas.PagedResponse_CommunityView_:
        """List communities, with various filters.

        Params:
            limit: ...
            page_cursor: ...
            search_title_only: ...
            search_term: ...
            multi_community_id: ...
            show_nsfw: ...
            time_range_seconds: Filter to within a given time range, in seconds.
                IE 60 would give results for the past minute.
            sort: ...
            type_: ...

        Returns:
            schemas.PagedResponse_CommunityView_
        """

        url = "/".join([self.url, "api/{version}/community/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "search_title_only": search_title_only,
            "search_term": search_term,
            "multi_community_id": multi_community_id,
            "show_nsfw": show_nsfw,
            "time_range_seconds": time_range_seconds,
            "sort": sort,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def FollowCommunity(
        self,
        **kwargs: Unpack[schemas.FollowCommunity],
    ) -> schemas.CommunityResponse:
        """Follow / subscribe to a community.

        Returns:
            schemas.CommunityResponse
        """

        url = "/".join([self.url, "api/{version}/community/follow".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetUnreadCounts(
        self,
    ) -> schemas.UnreadCountsResponse:
        """Returns the amount of unread items of various types. For normal users this means * the number of unread notifications, mods and admins get additional unread counts for
        reports, registration applications and pending follows to private communities.

        Returns:
            schemas.UnreadCountsResponse
        """

        url = "/".join([self.url, "api/{version}/account/unread_counts".format(version=self.version)])
        r = self.client.get(url=url)
        r.raise_for_status()
        return r.json()

    def ListCommunityPendingFollows(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        all_communities: bool | None = None,
        unread_only: bool | None = None,
    ) -> schemas.PagedResponse_PendingFollowerView_:
        """Get a community's pending followers.

        Params:
            limit: ...
            page_cursor: ...
            all_communities: ...
            unread_only: Only shows the unapproved applications

        Returns:
            schemas.PagedResponse_PendingFollowerView_
        """

        url = "/".join([self.url, "api/{version}/community/pending_follows/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "all_communities": all_communities,
            "unread_only": unread_only,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def ApproveCommunityPendingFollow(
        self,
        **kwargs: Unpack[schemas.ApproveCommunityPendingFollower],
    ) -> schemas.SuccessResponse:
        """Approve a community pending follow request.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/community/pending_follows/approve".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def BlockCommunity(
        self,
        **kwargs: Unpack[schemas.BlockCommunity],
    ) -> schemas.CommunityResponse:
        """Block a community.

        Returns:
            schemas.CommunityResponse
        """

        url = "/".join([self.url, "api/{version}/account/block/community".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def RemoveCommunity(
        self,
        **kwargs: Unpack[schemas.RemoveCommunity],
    ) -> schemas.CommunityResponse:
        """A moderator remove for a community.

        Returns:
            schemas.CommunityResponse
        """

        url = "/".join([self.url, "api/{version}/community/remove".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def TransferCommunity(
        self,
        **kwargs: Unpack[schemas.TransferCommunity],
    ) -> schemas.GetCommunityResponse:
        """Transfer your community to an existing moderator.

        Returns:
            schemas.GetCommunityResponse
        """

        url = "/".join([self.url, "api/{version}/community/transfer".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def BanFromCommunity(
        self,
        **kwargs: Unpack[schemas.BanFromCommunity],
    ) -> schemas.PersonResponse:
        """Ban a user from a community.

        Returns:
            schemas.PersonResponse
        """

        url = "/".join([self.url, "api/{version}/community/ban_user".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def AddModToCommunity(
        self,
        **kwargs: Unpack[schemas.AddModToCommunity],
    ) -> schemas.AddModToCommunityResponse:
        """Add a moderator to your community.

        Returns:
            schemas.AddModToCommunityResponse
        """

        url = "/".join([self.url, "api/{version}/community/mod".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetRandomCommunity(
        self,
        show_nsfw: bool | None = None,
        type_: schemas.ListingType | schemas.ListingType_Opts | None = None,
    ) -> schemas.CommunityResponse:
        """Get a random community.

        Params:
            show_nsfw: ...
            type_: ...

        Returns:
            schemas.CommunityResponse
        """

        url = "/".join([self.url, "api/{version}/community/random".format(version=self.version)])
        params: dict[str, Any] | None = {
            "show_nsfw": show_nsfw,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def CreateCommunityReport(
        self,
        **kwargs: Unpack[schemas.CreateCommunityReport],
    ) -> schemas.CommunityReportResponse:
        """Create a report for a community.

        Returns:
            schemas.CommunityReportResponse
        """

        url = "/".join([self.url, "api/{version}/community/report".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ResolveCommunityReport(
        self,
        **kwargs: Unpack[schemas.ResolveCommunityReport],
    ) -> schemas.CommunityReportResponse:
        """Resolve a report for a private message.

        Returns:
            schemas.CommunityReportResponse
        """

        url = "/".join([self.url, "api/{version}/community/report/resolve".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def CreatePost(
        self,
        **kwargs: Unpack[schemas.CreatePost],
    ) -> schemas.PostResponse:
        """Create a post.

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetPost(
        self,
        comment_id: schemas.CommentId | None = None,
        id: schemas.PostId | None = None,
    ) -> schemas.GetPostResponse:
        """Get / fetch a post.

        Params:
            comment_id: ...
            id: ...

        Returns:
            schemas.GetPostResponse
        """

        url = "/".join([self.url, "api/{version}/post".format(version=self.version)])
        params: dict[str, Any] | None = {
            "comment_id": comment_id,
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def EditPost(
        self,
        **kwargs: Unpack[schemas.EditPost],
    ) -> schemas.PostResponse:
        """Edit a post.

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeletePost(
        self,
        **kwargs: Unpack[schemas.DeletePost],
    ) -> schemas.PostResponse:
        """Delete a post.

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ModEditPost(
        self,
        **kwargs: Unpack[schemas.ModEditPost],
    ) -> schemas.PostResponse:
        """Mods can change nsfw flag and tags for a post

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post/mod_edit".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def WarnPost(
        self,
        **kwargs: Unpack[schemas.CreatePostWarning],
    ) -> schemas.PostResponse:
        """Creates a warning against a post and notifies the user.

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post/warn".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def RemovePost(
        self,
        **kwargs: Unpack[schemas.RemovePost],
    ) -> schemas.PostResponse:
        """A moderator remove for a post.

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post/remove".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def MarkPostAsRead(
        self,
        **kwargs: Unpack[schemas.MarkPostAsRead],
    ) -> schemas.PostResponse:
        """Mark a post as read.

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post/mark_as_read".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def MarkManyPostsAsRead(
        self,
        **kwargs: Unpack[schemas.MarkManyPostsAsRead],
    ) -> schemas.SuccessResponse:
        """Mark multiple posts as read.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/post/mark_as_read/many".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def HidePost(
        self,
        **kwargs: Unpack[schemas.HidePost],
    ) -> schemas.PostResponse:
        """Hide a post from list views.

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post/hide".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def LockPost(
        self,
        **kwargs: Unpack[schemas.LockPost],
    ) -> schemas.PostResponse:
        """A moderator can lock a post ( IE disable new comments ).

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post/lock".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def FeaturePost(
        self,
        **kwargs: Unpack[schemas.FeaturePost],
    ) -> schemas.PostResponse:
        """A moderator can feature a community post ( IE stick it to the top of a community ).

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post/feature".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetPosts(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        tag_id: schemas.CommunityTagId | None = None,
        search_url_only: bool | None = None,
        search_title_only: bool | None = None,
        search_term: str | None = None,
        no_comments_only: bool | None = None,
        mark_as_read: bool | None = None,
        hide_posts_with_media: bool | None = None,
        show_nsfw: bool | None = None,
        show_read: bool | None = None,
        show_hidden: bool | None = None,
        multi_community_name: str | None = None,
        multi_community_id: schemas.MultiCommunityId | None = None,
        creator_username: str | None = None,
        creator_id: schemas.PersonId | None = None,
        community_name: str | None = None,
        community_id: schemas.CommunityId | None = None,
        time_range_seconds: int | None = None,
        sort: schemas.PostSortType | schemas.PostSortType_Opts | None = None,
        type_: schemas.ListingType | schemas.ListingType_Opts | None = None,
    ) -> schemas.PagedResponse_PostView_:
        """Get / fetch posts, with various filters.

        Params:
            limit: ...
            page_cursor: ...
            tag_id: Only show posts which have this tag
            search_url_only: ...
            search_title_only: ...
            search_term: ...
            no_comments_only: If true, then only show posts with no comments
            mark_as_read: Whether to automatically mark fetched posts as read.
            hide_posts_with_media: If false, then show posts with media attached (even if your user setting is to hide them)
            show_nsfw: If true, then show the nsfw posts (even if your user setting is to hide them)
            show_read: If true, then show the read posts (even if your user setting is to hide them)
            show_hidden: ...
            multi_community_name: ...
            multi_community_id: ...
            creator_username: ...
            creator_id: ...
            community_name: ...
            community_id: ...
            time_range_seconds: Filter to within a given time range, in seconds.
                IE 60 would give results for the past minute.
                Use Zero to override the local_site and local_user time_range.
            sort: ...
            type_: ...

        Returns:
            schemas.PagedResponse_PostView_
        """

        url = "/".join([self.url, "api/{version}/post/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "tag_id": tag_id,
            "search_url_only": search_url_only,
            "search_title_only": search_title_only,
            "search_term": search_term,
            "no_comments_only": no_comments_only,
            "mark_as_read": mark_as_read,
            "hide_posts_with_media": hide_posts_with_media,
            "show_nsfw": show_nsfw,
            "show_read": show_read,
            "show_hidden": show_hidden,
            "multi_community_name": multi_community_name,
            "multi_community_id": multi_community_id,
            "creator_username": creator_username,
            "creator_id": creator_id,
            "community_name": community_name,
            "community_id": community_id,
            "time_range_seconds": time_range_seconds,
            "sort": sort,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def LikePost(
        self,
        **kwargs: Unpack[schemas.CreatePostLike],
    ) -> schemas.PostResponse:
        """Like / vote on a post.

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post/like".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListPostLikes(
        self,
        post_id: schemas.PostId,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> schemas.PagedResponse_VoteView_:
        """List a post's likes. Admin-only.

        Params:
            post_id: ...
            limit: ...
            page_cursor: ...

        Returns:
            schemas.PagedResponse_VoteView_
        """

        url = "/".join([self.url, "api/{version}/post/like/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "post_id": post_id,
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def SavePost(
        self,
        **kwargs: Unpack[schemas.SavePost],
    ) -> schemas.PostResponse:
        """Save a post.

        Returns:
            schemas.PostResponse
        """

        url = "/".join([self.url, "api/{version}/post/save".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def CreatePostReport(
        self,
        **kwargs: Unpack[schemas.CreatePostReport],
    ) -> schemas.PostReportResponse:
        """Report a post.

        Returns:
            schemas.PostReportResponse
        """

        url = "/".join([self.url, "api/{version}/post/report".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ResolvePostReport(
        self,
        **kwargs: Unpack[schemas.ResolvePostReport],
    ) -> schemas.PostReportResponse:
        """Resolve a post report. Only a mod can do this.

        Returns:
            schemas.PostReportResponse
        """

        url = "/".join([self.url, "api/{version}/post/report/resolve".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetSiteMetadata(
        self,
        url: str,
    ) -> schemas.GetSiteMetadataResponse:
        """Fetch metadata for any given site.

        Params:
            url: ...

        Returns:
            schemas.GetSiteMetadataResponse
        """

        url = "/".join([self.url, "api/{version}/post/site_metadata".format(version=self.version)])
        params: dict[str, Any] | None = {
            "url": url,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def CreateComment(
        self,
        **kwargs: Unpack[schemas.CreateComment],
    ) -> schemas.CommentResponse:
        """Create a comment.

        Returns:
            schemas.CommentResponse
        """

        url = "/".join([self.url, "api/{version}/comment".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def EditComment(
        self,
        **kwargs: Unpack[schemas.EditComment],
    ) -> schemas.CommentResponse:
        """Edit a comment.

        Returns:
            schemas.CommentResponse
        """

        url = "/".join([self.url, "api/{version}/comment".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteComment(
        self,
        **kwargs: Unpack[schemas.DeleteComment],
    ) -> schemas.CommentResponse:
        """Delete a comment.

        Returns:
            schemas.CommentResponse
        """

        url = "/".join([self.url, "api/{version}/comment".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetComment(
        self,
        id: schemas.CommentId,
    ) -> schemas.CommentResponse:
        """Get / fetch comment.

        Params:
            id: ...

        Returns:
            schemas.CommentResponse
        """

        url = "/".join([self.url, "api/{version}/comment".format(version=self.version)])
        params: dict[str, Any] | None = {
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def RemoveComment(
        self,
        **kwargs: Unpack[schemas.RemoveComment],
    ) -> schemas.CommentResponse:
        """A moderator remove for a comment.

        Returns:
            schemas.CommentResponse
        """

        url = "/".join([self.url, "api/{version}/comment/remove".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def LockComment(
        self,
        **kwargs: Unpack[schemas.LockComment],
    ) -> schemas.CommentResponse:
        """A moderator can lock a comment (IE disable replies).

        Returns:
            schemas.CommentResponse
        """

        url = "/".join([self.url, "api/{version}/comment/lock".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def LikeComment(
        self,
        **kwargs: Unpack[schemas.CreateCommentLike],
    ) -> schemas.CommentResponse:
        """..."""

        url = "/".join([self.url, "api/{version}/comment/like".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListCommentLikes(
        self,
        comment_id: schemas.CommentId,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> schemas.PagedResponse_VoteView_:
        """List a comment's likes. Admin-only.

        Params:
            comment_id: ...
            limit: ...
            page_cursor: ...

        Returns:
            schemas.PagedResponse_VoteView_
        """

        url = "/".join([self.url, "api/{version}/comment/like/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "comment_id": comment_id,
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def SaveComment(
        self,
        **kwargs: Unpack[schemas.SaveComment],
    ) -> schemas.CommentResponse:
        """Save a comment.

        Returns:
            schemas.CommentResponse
        """

        url = "/".join([self.url, "api/{version}/comment/save".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DistinguishComment(
        self,
        **kwargs: Unpack[schemas.DistinguishComment],
    ) -> schemas.CommentResponse:
        """Distinguishes a comment (speak as moderator)

        Returns:
            schemas.CommentResponse
        """

        url = "/".join([self.url, "api/{version}/comment/distinguish".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetComments(
        self,
        search_term: str | None = None,
        parent_id: schemas.CommentId | None = None,
        post_id: schemas.PostId | None = None,
        creator_username: str | None = None,
        creator_id: schemas.PersonId | None = None,
        community_name: str | None = None,
        community_id: schemas.CommunityId | None = None,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        max_depth: int | None = None,
        time_range_seconds: int | None = None,
        sort: schemas.CommentSortType | schemas.CommentSortType_Opts | None = None,
        type_: schemas.ListingType | schemas.ListingType_Opts | None = None,
    ) -> schemas.PagedResponse_CommentView_:
        """Get / fetch comments.

        Params:
            search_term: ...
            parent_id: ...
            post_id: ...
            creator_username: ...
            creator_id: ...
            community_name: ...
            community_id: ...
            limit: ...
            page_cursor: ...
            max_depth: ...
            time_range_seconds: Filter to within a given time range, in seconds.
                IE 60 would give results for the past minute.
            sort: ...
            type_: ...

        Returns:
            schemas.PagedResponse_CommentView_
        """

        url = "/".join([self.url, "api/{version}/comment/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "search_term": search_term,
            "parent_id": parent_id,
            "post_id": post_id,
            "creator_username": creator_username,
            "creator_id": creator_id,
            "community_name": community_name,
            "community_id": community_id,
            "limit": limit,
            "page_cursor": page_cursor,
            "max_depth": max_depth,
            "time_range_seconds": time_range_seconds,
            "sort": sort,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def GetCommentsSlim(
        self,
        search_term: str | None = None,
        parent_id: schemas.CommentId | None = None,
        post_id: schemas.PostId | None = None,
        creator_username: str | None = None,
        creator_id: schemas.PersonId | None = None,
        community_name: str | None = None,
        community_id: schemas.CommunityId | None = None,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        max_depth: int | None = None,
        time_range_seconds: int | None = None,
        sort: schemas.CommentSortType | schemas.CommentSortType_Opts | None = None,
        type_: schemas.ListingType | schemas.ListingType_Opts | None = None,
    ) -> schemas.PagedResponse_CommentSlimView_:
        """Get / fetch comments, but without the post or community.

        Params:
            search_term: ...
            parent_id: ...
            post_id: ...
            creator_username: ...
            creator_id: ...
            community_name: ...
            community_id: ...
            limit: ...
            page_cursor: ...
            max_depth: ...
            time_range_seconds: Filter to within a given time range, in seconds.
                IE 60 would give results for the past minute.
            sort: ...
            type_: ...

        Returns:
            schemas.PagedResponse_CommentSlimView_
        """

        url = "/".join([self.url, "api/{version}/comment/list/slim".format(version=self.version)])
        params: dict[str, Any] | None = {
            "search_term": search_term,
            "parent_id": parent_id,
            "post_id": post_id,
            "creator_username": creator_username,
            "creator_id": creator_id,
            "community_name": community_name,
            "community_id": community_id,
            "limit": limit,
            "page_cursor": page_cursor,
            "max_depth": max_depth,
            "time_range_seconds": time_range_seconds,
            "sort": sort,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def WarnComment(
        self,
        **kwargs: Unpack[schemas.CreateCommentWarning],
    ) -> schemas.CommentResponse:
        """Creates a warning against a comment and notifies the user.

        Returns:
            schemas.CommentResponse
        """

        url = "/".join([self.url, "api/{version}/comment/warn".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def CreateCommentReport(
        self,
        **kwargs: Unpack[schemas.CreateCommentReport],
    ) -> schemas.CommentReportResponse:
        """Report a comment.

        Returns:
            schemas.CommentReportResponse
        """

        url = "/".join([self.url, "api/{version}/comment/report".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ResolveCommentReport(
        self,
        **kwargs: Unpack[schemas.ResolveCommentReport],
    ) -> schemas.CommentReportResponse:
        """Resolve a comment report. Only a mod can do this.

        Returns:
            schemas.CommentReportResponse
        """

        url = "/".join([self.url, "api/{version}/comment/report/resolve".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def CreatePrivateMessage(
        self,
        **kwargs: Unpack[schemas.CreatePrivateMessage],
    ) -> schemas.PrivateMessageResponse:
        """Create a private message.

        Returns:
            schemas.PrivateMessageResponse
        """

        url = "/".join([self.url, "api/{version}/private_message".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def EditPrivateMessage(
        self,
        **kwargs: Unpack[schemas.EditPrivateMessage],
    ) -> schemas.PrivateMessageResponse:
        """Edit a private message.

        Returns:
            schemas.PrivateMessageResponse
        """

        url = "/".join([self.url, "api/{version}/private_message".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeletePrivateMessage(
        self,
        **kwargs: Unpack[schemas.DeletePrivateMessage],
    ) -> schemas.PrivateMessageResponse:
        """Delete a private message.

        Returns:
            schemas.PrivateMessageResponse
        """

        url = "/".join([self.url, "api/{version}/private_message".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def CreatePrivateMessageReport(
        self,
        **kwargs: Unpack[schemas.CreatePrivateMessageReport],
    ) -> schemas.PrivateMessageReportResponse:
        """Create a report for a private message.

        Returns:
            schemas.PrivateMessageReportResponse
        """

        url = "/".join([self.url, "api/{version}/private_message/report".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ResolvePrivateMessageReport(
        self,
        **kwargs: Unpack[schemas.ResolvePrivateMessageReport],
    ) -> schemas.PrivateMessageReportResponse:
        """Resolve a report for a private message.

        Returns:
            schemas.PrivateMessageReportResponse
        """

        url = "/".join([self.url, "api/{version}/private_message/report/resolve".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def Register(
        self,
        **kwargs: Unpack[schemas.Register],
    ) -> schemas.LoginResponse:
        """Register a new user.

        Returns:
            schemas.LoginResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/register".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def Login(
        self,
        **kwargs: Unpack[schemas.Login],
    ) -> schemas.LoginResponse:
        """Log into lemmy.

        Returns:
            schemas.LoginResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/login".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def Logout(
        self,
    ) -> schemas.SuccessResponse:
        """Invalidate the currently used auth token.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/logout".format(version=self.version)])
        r = self.client.post(url=url)
        r.raise_for_status()
        return r.json()

    def GetPersonDetails(
        self,
        username: str | None = None,
        person_id: schemas.PersonId | None = None,
    ) -> schemas.GetPersonDetailsResponse:
        """Get the details for a person.

        Params:
            username: Example: dessalines , or dessalines@xyz.tld
            person_id: ...

        Returns:
            schemas.GetPersonDetailsResponse
        """

        url = "/".join([self.url, "api/{version}/person".format(version=self.version)])
        params: dict[str, Any] | None = {
            "username": username,
            "person_id": person_id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def ListPersonContent(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        community_name: str | None = None,
        community_id: schemas.CommunityId | None = None,
        username: str | None = None,
        person_id: schemas.PersonId | None = None,
        type_: schemas.PersonContentType | schemas.PersonContentType_Opts | None = None,
    ) -> schemas.PagedResponse_PostCommentCombinedView_:
        """List the content for a person.

        Params:
            limit: ...
            page_cursor: ...
            community_name: ...
            community_id: ...
            username: Example: dessalines , or dessalines@xyz.tld
            person_id: ...
            type_: ...

        Returns:
            schemas.PagedResponse_PostCommentCombinedView_
        """

        url = "/".join([self.url, "api/{version}/person/content".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "community_name": community_name,
            "community_id": community_id,
            "username": username,
            "person_id": person_id,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def NotePerson(
        self,
        **kwargs: Unpack[schemas.NotePerson],
    ) -> schemas.SuccessResponse:
        """Make a note for a person.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/person/note".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListPersons(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        community_id: schemas.CommunityId | None = None,
        search_title_only: bool | None = None,
        search_term: str | None = None,
        sort: schemas.PersonSortType | schemas.PersonSortType_Opts | None = None,
        type_: schemas.PersonListingType | schemas.PersonListingType_Opts | None = None,
    ) -> schemas.PagedResponse_PersonView_:
        """List persons.

        Params:
            limit: ...
            page_cursor: ...
            community_id: ...
            search_title_only: ...
            search_term: ...
            sort: ...
            type_: ...

        Returns:
            schemas.PagedResponse_PersonView_
        """

        url = "/".join([self.url, "api/{version}/person/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "community_id": community_id,
            "search_title_only": search_title_only,
            "search_term": search_term,
            "sort": sort,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def BanPerson(
        self,
        **kwargs: Unpack[schemas.BanPerson],
    ) -> schemas.PersonResponse:
        """Ban a person from your site.

        Returns:
            schemas.PersonResponse
        """

        url = "/".join([self.url, "api/{version}/admin/ban".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def AdminListUsers(
        self,
        limit: int | None = None,
        sort: schemas.LocalUserSortType | schemas.LocalUserSortType_Opts | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        banned_only: bool | None = None,
    ) -> schemas.PagedResponse_LocalUserView_:
        """Get a list of users.

        Params:
            limit: ...
            sort: ...
            page_cursor: ...
            banned_only: ...

        Returns:
            schemas.PagedResponse_LocalUserView_
        """

        url = "/".join([self.url, "api/{version}/admin/users".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "sort": sort,
            "page_cursor": page_cursor,
            "banned_only": banned_only,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def BlockPerson(
        self,
        **kwargs: Unpack[schemas.BlockPerson],
    ) -> schemas.PersonResponse:
        """Block a person.

        Returns:
            schemas.PersonResponse
        """

        url = "/".join([self.url, "api/{version}/account/block/person".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetCaptcha(
        self,
    ) -> schemas.GetCaptchaResponse:
        """Fetch a Captcha.

        Returns:
            schemas.GetCaptchaResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/get_captcha".format(version=self.version)])
        r = self.client.get(url=url)
        r.raise_for_status()
        return r.json()

    def ResetPassword(
        self,
        **kwargs: Unpack[schemas.ResetPassword],
    ) -> schemas.SuccessResponse:
        """Reset your password.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/password/reset".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ChangePasswordAfterReset(
        self,
        **kwargs: Unpack[schemas.ChangePasswordAfterReset],
    ) -> schemas.SuccessResponse:
        """Change your password from an email / token based reset.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/password/change_after_reset".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def MarkAllNotificationsAsRead(
        self,
    ) -> schemas.SuccessResponse:
        """Mark all notifications as read.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/notification/mark_as_read/all".format(version=self.version)])
        r = self.client.post(url=url)
        r.raise_for_status()
        return r.json()

    def MarkNotificationAsRead(
        self,
        **kwargs: Unpack[schemas.MarkNotificationAsRead],
    ) -> schemas.SuccessResponse:
        """Mark a notification as read.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/notification/mark_as_read".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def SaveUserSettings(
        self,
        **kwargs: Unpack[schemas.SaveUserSettings],
    ) -> schemas.SuccessResponse:
        """Save your user settings.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/settings/save".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ChangePassword(
        self,
        **kwargs: Unpack[schemas.ChangePassword],
    ) -> schemas.LoginResponse:
        """Change your user password.

        Returns:
            schemas.LoginResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/password/change".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ChangeEmail(
        self,
        **kwargs: Unpack[schemas.ChangeEmail],
    ) -> schemas.SuccessResponse:
        """Change your account email.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/email/change".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListNotifications(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        creator_id: schemas.PersonId | None = None,
        unread_only: bool | None = None,
        type_: schemas.NotificationTypeFilter | schemas.NotificationTypeFilter_Opts | None = None,
    ) -> schemas.PagedResponse_NotificationView_:
        """Get your inbox (replies, comment mentions, post mentions, and messages)

        Params:
            limit: ...
            page_cursor: ...
            creator_id: ...
            unread_only: ...
            type_: ...

        Returns:
            schemas.PagedResponse_NotificationView_
        """

        url = "/".join([self.url, "api/{version}/account/notification/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "creator_id": creator_id,
            "unread_only": unread_only,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def VerifyEmail(
        self,
        **kwargs: Unpack[schemas.VerifyEmail],
    ) -> schemas.SuccessResponse:
        """Verify your email

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/email/verify".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ResendVerificationEmail(
        self,
        **kwargs: Unpack[schemas.ResendVerificationEmail],
    ) -> schemas.SuccessResponse:
        """Resend a verification email.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/auth/email/resend_verification".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListPersonSaved(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        search_term: str | None = None,
        type_: schemas.PersonContentType | schemas.PersonContentType_Opts | None = None,
    ) -> schemas.PagedResponse_PostCommentCombinedView_:
        """List your saved content.

        Params:
            limit: ...
            page_cursor: ...
            search_term: ...
            type_: ...

        Returns:
            schemas.PagedResponse_PostCommentCombinedView_
        """

        url = "/".join([self.url, "api/{version}/account/saved".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "search_term": search_term,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def ListPersonRead(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> schemas.PagedResponse_PostView_:
        """List your read content.

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            schemas.PagedResponse_PostView_
        """

        url = "/".join([self.url, "api/{version}/account/read".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def ListPersonHidden(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> schemas.PagedResponse_PostView_:
        """List your hidden content.

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            schemas.PagedResponse_PostView_
        """

        url = "/".join([self.url, "api/{version}/account/hidden".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def ListPersonLiked(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        like_type: schemas.LikeType | schemas.LikeType_Opts | None = None,
        type_: schemas.PersonContentType | schemas.PersonContentType_Opts | None = None,
    ) -> schemas.PagedResponse_PostCommentCombinedView_:
        """List your liked content.

        Params:
            limit: ...
            page_cursor: ...
            like_type: ...
            type_: ...

        Returns:
            schemas.PagedResponse_PostCommentCombinedView_
        """

        url = "/".join([self.url, "api/{version}/account/liked".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "like_type": like_type,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def AddAdmin(
        self,
        **kwargs: Unpack[schemas.AddAdmin],
    ) -> schemas.AddAdminResponse:
        """Add an admin to your site.

        Returns:
            schemas.AddAdminResponse
        """

        url = "/".join([self.url, "api/{version}/admin/add".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListRegistrationApplications(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        unread_only: bool | None = None,
    ) -> schemas.PagedResponse_RegistrationApplicationView_:
        """List the registration applications.

        Params:
            limit: ...
            page_cursor: ...
            unread_only: Only shows the unread applications (IE those without an admin actor)

        Returns:
            schemas.PagedResponse_RegistrationApplicationView_
        """

        url = "/".join([self.url, "api/{version}/admin/registration_application/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "unread_only": unread_only,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def ApproveRegistrationApplication(
        self,
        **kwargs: Unpack[schemas.ApproveRegistrationApplication],
    ) -> schemas.RegistrationApplicationResponse:
        """Approve a registration application

        Returns:
            schemas.RegistrationApplicationResponse
        """

        url = "/".join([self.url, "api/{version}/admin/registration_application/approve".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetRegistrationApplication(
        self,
        person_id: schemas.PersonId,
    ) -> schemas.RegistrationApplicationResponse:
        """Get the application a user submitted when they first registered their account

        Params:
            person_id: ...

        Returns:
            schemas.RegistrationApplicationResponse
        """

        url = "/".join([self.url, "api/{version}/admin/registration_application".format(version=self.version)])
        params: dict[str, Any] | None = {
            "person_id": person_id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def PurgePerson(
        self,
        **kwargs: Unpack[schemas.PurgePerson],
    ) -> schemas.SuccessResponse:
        """Purge / Delete a person from the database.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/admin/purge/person".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def PurgeCommunity(
        self,
        **kwargs: Unpack[schemas.PurgeCommunity],
    ) -> schemas.SuccessResponse:
        """Purge / Delete a community from the database.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/admin/purge/community".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def PurgePost(
        self,
        **kwargs: Unpack[schemas.PurgePost],
    ) -> schemas.SuccessResponse:
        """Purge / Delete a post from the database.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/admin/purge/post".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def PurgeComment(
        self,
        **kwargs: Unpack[schemas.PurgeComment],
    ) -> schemas.SuccessResponse:
        """Purge / Delete a comment from the database.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/admin/purge/comment".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def CreateCustomEmoji(
        self,
        **kwargs: Unpack[schemas.CreateCustomEmoji],
    ) -> schemas.CustomEmojiResponse:
        """Create a new custom emoji.

        Returns:
            schemas.CustomEmojiResponse
        """

        url = "/".join([self.url, "api/{version}/custom_emoji".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def EditCustomEmoji(
        self,
        **kwargs: Unpack[schemas.EditCustomEmoji],
    ) -> schemas.CustomEmojiResponse:
        """Edit an existing custom emoji.

        Returns:
            schemas.CustomEmojiResponse
        """

        url = "/".join([self.url, "api/{version}/custom_emoji".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteCustomEmoji(
        self,
        **kwargs: Unpack[schemas.DeleteCustomEmoji],
    ) -> schemas.SuccessResponse:
        """Delete a custom emoji.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/custom_emoji".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListCustomEmojis(
        self,
        category: str | None = None,
    ) -> schemas.ListCustomEmojisResponse:
        """List custom emojis

        Params:
            category: ...

        Returns:
            schemas.ListCustomEmojisResponse
        """

        url = "/".join([self.url, "api/{version}/custom_emoji/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "category": category,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def CreateTagline(
        self,
        **kwargs: Unpack[schemas.CreateTagline],
    ) -> schemas.TaglineResponse:
        """Create a new tagline

        Returns:
            schemas.TaglineResponse
        """

        url = "/".join([self.url, "api/{version}/admin/tagline".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def EditTagline(
        self,
        **kwargs: Unpack[schemas.EditTagline],
    ) -> schemas.TaglineResponse:
        """Edit an existing tagline

        Returns:
            schemas.TaglineResponse
        """

        url = "/".join([self.url, "api/{version}/admin/tagline".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteTagline(
        self,
        **kwargs: Unpack[schemas.DeleteTagline],
    ) -> schemas.SuccessResponse:
        """Delete a tagline

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/admin/tagline".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListTaglines(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> schemas.PagedResponse_Tagline_:
        """List taglines.

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            schemas.PagedResponse_Tagline_
        """

        url = "/".join([self.url, "api/{version}/admin/tagline/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def CreateCommunityTag(
        self,
        **kwargs: Unpack[schemas.CreateCommunityTag],
    ) -> schemas.CommunityTag:
        """Create a community post tag.

        Returns:
            schemas.CommunityTag
        """

        url = "/".join([self.url, "api/{version}/community/tag".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def EditCommunityTag(
        self,
        **kwargs: Unpack[schemas.EditCommunityTag],
    ) -> schemas.CommunityTag:
        """Edit a community post tag.

        Returns:
            schemas.CommunityTag
        """

        url = "/".join([self.url, "api/{version}/community/tag".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteCommunityTag(
        self,
        **kwargs: Unpack[schemas.DeleteCommunityTag],
    ) -> schemas.CommunityTag:
        """Delete a post tag in a community.

        Returns:
            schemas.CommunityTag
        """

        url = "/".join([self.url, "api/{version}/community/tag".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def CreateOAuthProvider(
        self,
        **kwargs: Unpack[schemas.CreateOAuthProvider],
    ) -> schemas.AdminOAuthProvider:
        """Create a new oauth provider method

        Returns:
            schemas.AdminOAuthProvider
        """

        url = "/".join([self.url, "api/{version}/oauth_provider".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def EditOAuthProvider(
        self,
        **kwargs: Unpack[schemas.EditOAuthProvider],
    ) -> schemas.AdminOAuthProvider:
        """Edit an existing oauth provider method

        Returns:
            schemas.AdminOAuthProvider
        """

        url = "/".join([self.url, "api/{version}/oauth_provider".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteOAuthProvider(
        self,
        **kwargs: Unpack[schemas.DeleteOAuthProvider],
    ) -> schemas.SuccessResponse:
        """Delete an oauth provider method

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/oauth_provider".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def AuthenticateWithOAuth(
        self,
        **kwargs: Unpack[schemas.AuthenticateWithOauth],
    ) -> schemas.LoginResponse:
        """Authenticate with OAuth

        Returns:
            schemas.LoginResponse
        """

        url = "/".join([self.url, "api/{version}/oauth/authenticate".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetFederatedInstances(
        self,
        kind: schemas.GetFederatedInstancesKind | schemas.GetFederatedInstancesKind_Opts,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        domain_filter: str | None = None,
    ) -> schemas.PagedResponse_FederatedInstanceView_:
        """Fetch federated instances.

        Params:
            kind: ...
            limit: ...
            page_cursor: ...
            domain_filter: ...

        Returns:
            schemas.PagedResponse_FederatedInstanceView_
        """

        url = "/".join([self.url, "api/{version}/federated_instances".format(version=self.version)])
        params: dict[str, Any] | None = {
            "kind": kind,
            "limit": limit,
            "page_cursor": page_cursor,
            "domain_filter": domain_filter,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def ListReports(
        self,
        my_reports_only: bool | None = None,
        show_community_rule_violations: bool | None = None,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        sort: schemas.ReportSortType | schemas.ReportSortType_Opts | None = None,
        community_id: schemas.CommunityId | None = None,
        post_id: schemas.PostId | None = None,
        type_: schemas.ReportType | schemas.ReportType_Opts | None = None,
        unresolved_only: bool | None = None,
    ) -> schemas.PagedResponse_ReportCombinedView_:
        """List user reports.

        Params:
            my_reports_only: If true, view all your created reports. Works for non-admins/mods also.
            show_community_rule_violations: Only for admins: also show reports with `violates_instance_rules=false`
            limit: ...
            page_cursor: ...
            sort: If this is None, then the default sort is Old / First In First Out if viewing unresolved
                reports, but new if viewing all reports. Setting this overrides the default.
            community_id: if no community is given, it returns reports for all communities moderated by the auth user
            post_id: Filter by the post id. Can return either comment or post reports.
            type_: Filter the type of report.
            unresolved_only: Only shows the unresolved reports

        Returns:
            schemas.PagedResponse_ReportCombinedView_
        """

        url = "/".join([self.url, "api/{version}/report/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "my_reports_only": my_reports_only,
            "show_community_rule_violations": show_community_rule_violations,
            "limit": limit,
            "page_cursor": page_cursor,
            "sort": sort,
            "community_id": community_id,
            "post_id": post_id,
            "type_": type_,
            "unresolved_only": unresolved_only,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def UserBlockInstanceCommunities(
        self,
        **kwargs: Unpack[schemas.UserBlockInstanceCommunitiesParams],
    ) -> schemas.SuccessResponse:
        """Block an instance's communities as a user.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/block/instance/communities".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def UserBlockInstancePersons(
        self,
        **kwargs: Unpack[schemas.UserBlockInstancePersonsParams],
    ) -> schemas.SuccessResponse:
        """Block an instance's persons as a user.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/block/instance/persons".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def AdminBlockInstance(
        self,
        **kwargs: Unpack[schemas.AdminBlockInstanceParams],
    ) -> schemas.SuccessResponse:
        """Globally block an instance as admin.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/admin/instance/block".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def AdminAllowInstance(
        self,
        **kwargs: Unpack[schemas.AdminAllowInstanceParams],
    ) -> schemas.SuccessResponse:
        """Globally allow an instance as admin.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/admin/instance/allow".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def UploadUserAvatar(
        self,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> schemas.UploadImageResponse:
        """Upload new user avatar.

        Returns:
            schemas.UploadImageResponse
        """

        url = "/".join([self.url, "api/{version}/account/avatar".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteUserAvatar(
        self,
    ) -> schemas.SuccessResponse:
        """Delete the user avatar.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/avatar".format(version=self.version)])
        r = self.client.delete(url=url)
        r.raise_for_status()
        return r.json()

    def UploadUserBanner(
        self,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> schemas.UploadImageResponse:
        """Upload new user banner.

        Returns:
            schemas.UploadImageResponse
        """

        url = "/".join([self.url, "api/{version}/account/banner".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteUserBanner(
        self,
    ) -> schemas.SuccessResponse:
        """Delete the user banner.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/banner".format(version=self.version)])
        r = self.client.delete(url=url)
        r.raise_for_status()
        return r.json()

    def UploadCommunityIcon(
        self,
        id: schemas.CommunityId,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> schemas.UploadImageResponse:
        """Upload new community icon.

        Params:
            id: ...

        Returns:
            schemas.UploadImageResponse
        """

        url = "/".join([self.url, "api/{version}/community/icon".format(version=self.version)])
        params: dict[str, Any] | None = {
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, params=params, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteCommunityIcon(
        self,
        **kwargs: Unpack[schemas.CommunityIdQuery],
    ) -> schemas.SuccessResponse:
        """Delete the community icon.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/community/icon".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def UploadCommunityBanner(
        self,
        id: schemas.CommunityId,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> schemas.UploadImageResponse:
        """Upload new community banner.

        Params:
            id: ...

        Returns:
            schemas.UploadImageResponse
        """

        url = "/".join([self.url, "api/{version}/community/banner".format(version=self.version)])
        params: dict[str, Any] | None = {
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, params=params, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteCommunityBanner(
        self,
        **kwargs: Unpack[schemas.CommunityIdQuery],
    ) -> schemas.SuccessResponse:
        """Delete the community banner.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/community/banner".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def UploadSiteIcon(
        self,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> schemas.UploadImageResponse:
        """Upload new site icon.

        Returns:
            schemas.UploadImageResponse
        """

        url = "/".join([self.url, "api/{version}/site/icon".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteSiteIcon(
        self,
    ) -> schemas.SuccessResponse:
        """Delete the site icon.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/site/icon".format(version=self.version)])
        r = self.client.delete(url=url)
        r.raise_for_status()
        return r.json()

    def UploadSiteBanner(
        self,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> schemas.UploadImageResponse:
        """Upload new site banner.

        Returns:
            schemas.UploadImageResponse
        """

        url = "/".join([self.url, "api/{version}/site/banner".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteSiteBanner(
        self,
    ) -> schemas.SuccessResponse:
        """Delete the site banner.

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/site/banner".format(version=self.version)])
        r = self.client.delete(url=url)
        r.raise_for_status()
        return r.json()

    def ImageHealth(
        self,
    ) -> schemas.SuccessResponse:
        """Health check for image functionality

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/image/health".format(version=self.version)])
        r = self.client.get(url=url)
        r.raise_for_status()
        return r.json()

    def MarkDonationDialogShown(
        self,
    ) -> schemas.SuccessResponse:
        """..."""

        url = "/".join([self.url, "api/{version}/account/donation_dialog_shown".format(version=self.version)])
        r = self.client.post(url=url)
        r.raise_for_status()
        return r.json()

    def CreateMultiCommunity(
        self,
        **kwargs: Unpack[schemas.CreateMultiCommunity],
    ) -> schemas.MultiCommunityResponse:
        """..."""

        url = "/".join([self.url, "api/{version}/multi_community".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def EditMultiCommunity(
        self,
        **kwargs: Unpack[schemas.EditMultiCommunity],
    ) -> schemas.MultiCommunityResponse:
        """..."""

        url = "/".join([self.url, "api/{version}/multi_community".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def GetMultiCommunity(
        self,
        name: str | None = None,
        id: schemas.MultiCommunityId | None = None,
    ) -> schemas.GetMultiCommunityResponse:
        """..."""

        url = "/".join([self.url, "api/{version}/multi_community".format(version=self.version)])
        params: dict[str, Any] | None = {
            "name": name,
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def CreateMultiCommunityEntry(
        self,
        **kwargs: Unpack[schemas.CreateOrDeleteMultiCommunityEntry],
    ) -> schemas.CommunityResponse:
        """..."""

        url = "/".join([self.url, "api/{version}/multi_community/entry".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def DeleteMultiCommunityEntry(
        self,
        **kwargs: Unpack[schemas.CreateOrDeleteMultiCommunityEntry],
    ) -> schemas.SuccessResponse:
        """..."""

        url = "/".join([self.url, "api/{version}/multi_community/entry".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListMultiCommunities(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        search_title_only: bool | None = None,
        search_term: str | None = None,
        time_range_seconds: int | None = None,
        creator_id: schemas.PersonId | None = None,
        sort: schemas.MultiCommunitySortType | schemas.MultiCommunitySortType_Opts | None = None,
        type_: schemas.MultiCommunityListingType | schemas.MultiCommunityListingType_Opts | None = None,
    ) -> schemas.PagedResponse_MultiCommunityView_:
        """..."""

        url = "/".join([self.url, "api/{version}/multi_community/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "search_title_only": search_title_only,
            "search_term": search_term,
            "time_range_seconds": time_range_seconds,
            "creator_id": creator_id,
            "sort": sort,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def FollowMultiCommunity(
        self,
        **kwargs: Unpack[schemas.FollowMultiCommunity],
    ) -> schemas.MultiCommunityResponse:
        """..."""

        url = "/".join([self.url, "api/{version}/multi_community/follow".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def EditCommunityNotifications(
        self,
        **kwargs: Unpack[schemas.EditCommunityNotifications],
    ) -> schemas.SuccessResponse:
        """Change notification settings for a community

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/community/notifications".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def EditPostNotifications(
        self,
        **kwargs: Unpack[schemas.EditPostNotifications],
    ) -> schemas.SuccessResponse:
        """Change notification settings for a post

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/post/notifications".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def CreateRegistrationInvitation(
        self,
        **kwargs: Unpack[schemas.CreateInvitation],
    ) -> schemas.CreateInvitationResponse:
        """Create a new registration invitation

        Returns:
            schemas.CreateInvitationResponse
        """

        url = "/".join([self.url, "api/{version}/account/invite".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def RevokeRegistrationInvitation(
        self,
        **kwargs: Unpack[schemas.RevokeInvitation],
    ) -> schemas.SuccessResponse:
        """Revoke a previously created registration invitation

        Returns:
            schemas.SuccessResponse
        """

        url = "/".join([self.url, "api/{version}/account/invite".format(version=self.version)])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return r.json()

    def ListRegistrationInvitations(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> schemas.PagedResponse_LocalUserInvite_:
        """Revoke a previously created registration invitation

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            schemas.PagedResponse_LocalUserInvite_
        """

        url = "/".join([self.url, "api/{version}/account/invite/list".format(version=self.version)])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return r.json()

    def Nodeinfo(
        self,
    ) -> schemas.NodeInfo:
        """Metadata for the instance

        Returns:
            schemas.NodeInfo
        """

        url = "/".join([self.url, "nodeinfo/2.1"])
        r = self.client.get(url=url)
        r.raise_for_status()
        return r.json()
