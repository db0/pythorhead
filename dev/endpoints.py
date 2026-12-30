from __future__ import annotations

from collections.abc import MutableMapping
from typing import Any, Generic, Protocol, TypeVar

import components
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
    ) -> components.GetSiteResponse:
        """Gets the site, and your user data.

        Returns:
            components.GetSiteResponse
        """

        url = "/".join([self.url, f"api/{self.version}/site"])
        r = self.client.get(url=url)
        r.raise_for_status()
        return components.GetSiteResponse(r.json())

    def CreateSite(
        self,
        **kwargs: Unpack[schemas.CreateSite],
    ) -> components.SiteResponse:
        """Create your site.

        Returns:
            components.SiteResponse
        """

        url = "/".join([self.url, f"api/{self.version}/site"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SiteResponse(r.json())

    def EditSite(
        self,
        **kwargs: Unpack[schemas.EditSite],
    ) -> components.SiteResponse:
        """Edit your site.

        Returns:
            components.SiteResponse
        """

        url = "/".join([self.url, f"api/{self.version}/site"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.SiteResponse(r.json())

    def GenerateTotpSecret(
        self,
    ) -> components.GenerateTotpSecretResponse:
        """Generate a TOTP / two-factor secret.

         Generate a TOTP / two-factor
        secret. Afterwards you need to call `/account/auth/totp/edit` with a
        valid token to enable it.

        Returns:
            components.GenerateTotpSecretResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/totp/generate"])
        r = self.client.post(url=url)
        r.raise_for_status()
        return components.GenerateTotpSecretResponse(r.json())

    def GetMyUser(
        self,
    ) -> components.MyUserInfo:
        """Get data of current user.

        Returns:
            components.MyUserInfo
        """

        url = "/".join([self.url, f"api/{self.version}/account"])
        r = self.client.get(url=url)
        r.raise_for_status()
        return components.MyUserInfo(r.json())

    def DeleteAccount(
        self,
        **kwargs: Unpack[schemas.DeleteAccount],
    ) -> components.SuccessResponse:
        """Delete your account.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ExportUserSettings(
        self,
    ) -> str:
        """Export a backup of your user settings.

         Export a backup of your user
        settings, including your saved content, followed communities, and
        blocks.

        Returns:
            str
        """

        url = "/".join([self.url, f"api/{self.version}/account/settings/export"])
        r = self.client.get(url=url)
        r.raise_for_status()
        # Compound views cannot resolve inner components, return raw response data
        return r.json()

    def ImportUserSettings(
        self,
        **kwargs: Unpack[schemas.UserSettingsBackup],
    ) -> components.SuccessResponse:
        """Import a backup of your user settings.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/settings/import"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ListLogins(
        self,
    ) -> components.ListLoginsResponse:
        """List login tokens for your user

        Returns:
            components.ListLoginsResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/login/list"])
        r = self.client.get(url=url)
        r.raise_for_status()
        return components.ListLoginsResponse(r.json())

    def ValidateAuth(
        self,
    ) -> components.SuccessResponse:
        """Returns an error message if your auth token is invalid

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/validate_auth"])
        r = self.client.get(url=url)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ListMedia(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> components.PagedResponse_LocalImageView_:
        """List all the media for your account.

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            components.PagedResponse_LocalImageView_
        """

        url = "/".join([self.url, f"api/{self.version}/account/media/list"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_LocalImageView_(r.json())

    def DeleteMedia(
        self,
        **kwargs: Unpack[schemas.DeleteImageParamsI],
    ) -> components.SuccessResponse:
        """Delete media for your account.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/media"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def AdminDeleteMedia(
        self,
        **kwargs: Unpack[schemas.DeleteImageParamsI],
    ) -> components.SuccessResponse:
        """Delete any media.

        (Admin only)

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/image"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def UploadImage(
        self,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> components.UploadImageResponse:
        """Upload an image to the server.

        Returns:
            components.UploadImageResponse
        """

        url = "/".join([self.url, f"api/{self.version}/image"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.UploadImageResponse(r.json())

    def AdminListMedia(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> components.PagedResponse_LocalImageView_:
        """List all the media known to your instance.

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            components.PagedResponse_LocalImageView_
        """

        url = "/".join([self.url, f"api/{self.version}/image/list"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_LocalImageView_(r.json())

    def EditTotp(
        self,
        **kwargs: Unpack[schemas.EditTotp],
    ) -> components.EditTotpResponse:
        """Enable / Disable TOTP / two-factor authentication.

         To enable, you
        need to first call `/account/auth/totp/generate` and then pass a valid
        token to this.  Disabling is only possible if 2FA was previously
        enabled. Again it is necessary to pass a valid token.

        Returns:
            components.EditTotpResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/totp/edit"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.EditTotpResponse(r.json())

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
    ) -> components.PagedResponse_ModlogView_:
        """Get the modlog.

        Params:
            limit: ...
            page_cursor: ...
            bulk_action_parent_id: Return only child entries triggered by this parent modlog action.
            show_bulk: When `true` show all. When `false` or `None`, hide bulk actions
                (default).
            comment_id: Filter by comment.
            post_id: Filter by post. Will include comments of that post.
            other_person_id: Filter by the other / modded person.
            listing_type: Filter by listing type. When not using All, it will remove the non-
                community modlog entries, such as site bans, instance blocks, adding
                an admin, etc.
            type_: Filter by the modlog action type.
            community_id: Filter by the community.
            mod_person_id: Filter by the moderator.

        Returns:
            components.PagedResponse_ModlogView_
        """

        url = "/".join([self.url, f"api/{self.version}/modlog"])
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
        return components.PagedResponse_ModlogView_(r.json())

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
    ) -> components.SearchResponse:
        """Search lemmy.

        If `search_term` is a url it also attempts to fetch it,
        just like `resolve_object`.

        Params:
            search_term: The search query. Can be a plain text, or an object ID which will be
                resolved (eg `https://lemmy.world/comment/1` or
                `!fediverse@lemmy.ml`).
            limit: ...
            page_cursor: ...
            show_nsfw: If true, then show the nsfw posts (even if your user setting is to
                hide them)
            post_url_only: ...
            title_only: ...
            listing_type: ...
            time_range_seconds: Filter to within a given time range, in seconds. IE 60 would give
                results for the past minute.
            type_: ...
            creator_username: ...
            creator_id: ...
            community_name: ...
            community_id: ...

        Returns:
            components.SearchResponse
        """

        url = "/".join([self.url, f"api/{self.version}/search"])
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
        return components.SearchResponse(r.json())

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

        url = "/".join([self.url, f"api/{self.version}/resolve_object"])
        params: dict[str, Any] | None = {
            "q": q,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        # Compound views cannot resolve inner components, return raw response data
        return r.json()

    def CreateCommunity(
        self,
        **kwargs: Unpack[schemas.CreateCommunity],
    ) -> components.CommunityResponse:
        """Create a new community.

        Returns:
            components.CommunityResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommunityResponse(r.json())

    def GetCommunity(
        self,
        name: str | None = None,
        id: schemas.CommunityId | None = None,
    ) -> components.GetCommunityResponse:
        """Get / fetch a community.

        Params:
            name: Example: star_trek , or star_trek@xyz.tld
            id: ...

        Returns:
            components.GetCommunityResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community"])
        params: dict[str, Any] | None = {
            "name": name,
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.GetCommunityResponse(r.json())

    def EditCommunity(
        self,
        **kwargs: Unpack[schemas.EditCommunity],
    ) -> components.CommunityResponse:
        """Edit a community.

        Returns:
            components.CommunityResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.CommunityResponse(r.json())

    def DeleteCommunity(
        self,
        **kwargs: Unpack[schemas.DeleteCommunity],
    ) -> components.CommunityResponse:
        """Delete a community.

        Returns:
            components.CommunityResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.CommunityResponse(r.json())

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
    ) -> components.PagedResponse_CommunityView_:
        """List communities, with various filters.

        Params:
            limit: ...
            page_cursor: ...
            search_title_only: ...
            search_term: ...
            multi_community_id: ...
            show_nsfw: ...
            time_range_seconds: Filter to within a given time range, in seconds. IE 60 would give
                results for the past minute.
            sort: ...
            type_: ...

        Returns:
            components.PagedResponse_CommunityView_
        """

        url = "/".join([self.url, f"api/{self.version}/community/list"])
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
        return components.PagedResponse_CommunityView_(r.json())

    def FollowCommunity(
        self,
        **kwargs: Unpack[schemas.FollowCommunity],
    ) -> components.CommunityResponse:
        """Follow / subscribe to a community.

        Returns:
            components.CommunityResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/follow"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommunityResponse(r.json())

    def GetUnreadCounts(
        self,
    ) -> components.UnreadCountsResponse:
        """Returns the amount of unread items of various types.

        For normal users
        this means * the number of unread notifications, mods and admins get
        additional unread counts for reports, registration applications and
        pending follows to private communities.

        Returns:
            components.UnreadCountsResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/unread_counts"])
        r = self.client.get(url=url)
        r.raise_for_status()
        return components.UnreadCountsResponse(r.json())

    def ListCommunityPendingFollows(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        all_communities: bool | None = None,
        unread_only: bool | None = None,
    ) -> components.PagedResponse_PendingFollowerView_:
        """Get a community's pending followers.

        Params:
            limit: ...
            page_cursor: ...
            all_communities: ...
            unread_only: Only shows the unapproved applications

        Returns:
            components.PagedResponse_PendingFollowerView_
        """

        url = "/".join([self.url, f"api/{self.version}/community/pending_follows/list"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "all_communities": all_communities,
            "unread_only": unread_only,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_PendingFollowerView_(r.json())

    def ApproveCommunityPendingFollow(
        self,
        **kwargs: Unpack[schemas.ApproveCommunityPendingFollower],
    ) -> components.SuccessResponse:
        """Approve a community pending follow request.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/pending_follows/approve"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def BlockCommunity(
        self,
        **kwargs: Unpack[schemas.BlockCommunity],
    ) -> components.CommunityResponse:
        """Block a community.

        Returns:
            components.CommunityResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/block/community"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommunityResponse(r.json())

    def RemoveCommunity(
        self,
        **kwargs: Unpack[schemas.RemoveCommunity],
    ) -> components.CommunityResponse:
        """A moderator remove for a community.

        Returns:
            components.CommunityResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/remove"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommunityResponse(r.json())

    def TransferCommunity(
        self,
        **kwargs: Unpack[schemas.TransferCommunity],
    ) -> components.GetCommunityResponse:
        """Transfer your community to an existing moderator.

        Returns:
            components.GetCommunityResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/transfer"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.GetCommunityResponse(r.json())

    def BanFromCommunity(
        self,
        **kwargs: Unpack[schemas.BanFromCommunity],
    ) -> components.PersonResponse:
        """Ban a user from a community.

        Returns:
            components.PersonResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/ban_user"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PersonResponse(r.json())

    def AddModToCommunity(
        self,
        **kwargs: Unpack[schemas.AddModToCommunity],
    ) -> components.AddModToCommunityResponse:
        """Add a moderator to your community.

        Returns:
            components.AddModToCommunityResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/mod"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.AddModToCommunityResponse(r.json())

    def GetRandomCommunity(
        self,
        show_nsfw: bool | None = None,
        type_: schemas.ListingType | schemas.ListingType_Opts | None = None,
    ) -> components.CommunityResponse:
        """Get a random community.

        Params:
            show_nsfw: ...
            type_: ...

        Returns:
            components.CommunityResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/random"])
        params: dict[str, Any] | None = {
            "show_nsfw": show_nsfw,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.CommunityResponse(r.json())

    def CreateCommunityReport(
        self,
        **kwargs: Unpack[schemas.CreateCommunityReport],
    ) -> components.CommunityReportResponse:
        """Create a report for a community.

        Returns:
            components.CommunityReportResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/report"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommunityReportResponse(r.json())

    def ResolveCommunityReport(
        self,
        **kwargs: Unpack[schemas.ResolveCommunityReport],
    ) -> components.CommunityReportResponse:
        """Resolve a report for a private message.

        Returns:
            components.CommunityReportResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/report/resolve"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.CommunityReportResponse(r.json())

    def CreatePost(
        self,
        **kwargs: Unpack[schemas.CreatePost],
    ) -> components.PostResponse:
        """Create a post.

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def GetPost(
        self,
        comment_id: schemas.CommentId | None = None,
        id: schemas.PostId | None = None,
    ) -> components.GetPostResponse:
        """Get / fetch a post.

        Params:
            comment_id: ...
            id: ...

        Returns:
            components.GetPostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post"])
        params: dict[str, Any] | None = {
            "comment_id": comment_id,
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.GetPostResponse(r.json())

    def EditPost(
        self,
        **kwargs: Unpack[schemas.EditPost],
    ) -> components.PostResponse:
        """Edit a post.

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def DeletePost(
        self,
        **kwargs: Unpack[schemas.DeletePost],
    ) -> components.PostResponse:
        """Delete a post.

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def ModEditPost(
        self,
        **kwargs: Unpack[schemas.ModEditPost],
    ) -> components.PostResponse:
        """Mods can change nsfw flag and tags for a post

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/mod_edit"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def WarnPost(
        self,
        **kwargs: Unpack[schemas.CreatePostWarning],
    ) -> components.PostResponse:
        """Creates a warning against a post and notifies the user.

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/warn"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def RemovePost(
        self,
        **kwargs: Unpack[schemas.RemovePost],
    ) -> components.PostResponse:
        """A moderator remove for a post.

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/remove"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def MarkPostAsRead(
        self,
        **kwargs: Unpack[schemas.MarkPostAsRead],
    ) -> components.PostResponse:
        """Mark a post as read.

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/mark_as_read"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def MarkManyPostsAsRead(
        self,
        **kwargs: Unpack[schemas.MarkManyPostsAsRead],
    ) -> components.SuccessResponse:
        """Mark multiple posts as read.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/mark_as_read/many"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def HidePost(
        self,
        **kwargs: Unpack[schemas.HidePost],
    ) -> components.PostResponse:
        """Hide a post from list views.

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/hide"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def LockPost(
        self,
        **kwargs: Unpack[schemas.LockPost],
    ) -> components.PostResponse:
        """A moderator can lock a post ( IE disable new comments ).

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/lock"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def FeaturePost(
        self,
        **kwargs: Unpack[schemas.FeaturePost],
    ) -> components.PostResponse:
        """A moderator can feature a community post ( IE stick it to the top of a
        community ).

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/feature"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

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
    ) -> components.PagedResponse_PostView_:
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
            hide_posts_with_media: If false, then show posts with media attached (even if your user
                setting is to hide them)
            show_nsfw: If true, then show the nsfw posts (even if your user setting is to
                hide them)
            show_read: If true, then show the read posts (even if your user setting is to
                hide them)
            show_hidden: ...
            multi_community_name: ...
            multi_community_id: ...
            creator_username: ...
            creator_id: ...
            community_name: ...
            community_id: ...
            time_range_seconds: Filter to within a given time range, in seconds. IE 60 would give
                results for the past minute. Use Zero to override the local_site and
                local_user time_range.
            sort: ...
            type_: ...

        Returns:
            components.PagedResponse_PostView_
        """

        url = "/".join([self.url, f"api/{self.version}/post/list"])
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
        return components.PagedResponse_PostView_(r.json())

    def LikePost(
        self,
        **kwargs: Unpack[schemas.CreatePostLike],
    ) -> components.PostResponse:
        """Like / vote on a post.

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/like"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def ListPostLikes(
        self,
        post_id: schemas.PostId,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> components.PagedResponse_VoteView_:
        """List a post's likes.

        Admin-only.

        Params:
            post_id: ...
            limit: ...
            page_cursor: ...

        Returns:
            components.PagedResponse_VoteView_
        """

        url = "/".join([self.url, f"api/{self.version}/post/like/list"])
        params: dict[str, Any] | None = {
            "post_id": post_id,
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_VoteView_(r.json())

    def SavePost(
        self,
        **kwargs: Unpack[schemas.SavePost],
    ) -> components.PostResponse:
        """Save a post.

        Returns:
            components.PostResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/save"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.PostResponse(r.json())

    def CreatePostReport(
        self,
        **kwargs: Unpack[schemas.CreatePostReport],
    ) -> components.PostReportResponse:
        """Report a post.

        Returns:
            components.PostReportResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/report"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PostReportResponse(r.json())

    def ResolvePostReport(
        self,
        **kwargs: Unpack[schemas.ResolvePostReport],
    ) -> components.PostReportResponse:
        """Resolve a post report.

        Only a mod can do this.

        Returns:
            components.PostReportResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/report/resolve"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.PostReportResponse(r.json())

    def GetSiteMetadata(
        self,
        url: str,
    ) -> components.GetSiteMetadataResponse:
        """Fetch metadata for any given site.

        Params:
            url: ...

        Returns:
            components.GetSiteMetadataResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/site_metadata"])
        params: dict[str, Any] | None = {
            "url": url,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.GetSiteMetadataResponse(r.json())

    def CreateComment(
        self,
        **kwargs: Unpack[schemas.CreateComment],
    ) -> components.CommentResponse:
        """Create a comment.

        Returns:
            components.CommentResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommentResponse(r.json())

    def EditComment(
        self,
        **kwargs: Unpack[schemas.EditComment],
    ) -> components.CommentResponse:
        """Edit a comment.

        Returns:
            components.CommentResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.CommentResponse(r.json())

    def DeleteComment(
        self,
        **kwargs: Unpack[schemas.DeleteComment],
    ) -> components.CommentResponse:
        """Delete a comment.

        Returns:
            components.CommentResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.CommentResponse(r.json())

    def GetComment(
        self,
        id: schemas.CommentId,
    ) -> components.CommentResponse:
        """Get / fetch comment.

        Params:
            id: ...

        Returns:
            components.CommentResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment"])
        params: dict[str, Any] | None = {
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.CommentResponse(r.json())

    def RemoveComment(
        self,
        **kwargs: Unpack[schemas.RemoveComment],
    ) -> components.CommentResponse:
        """A moderator remove for a comment.

        Returns:
            components.CommentResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment/remove"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommentResponse(r.json())

    def LockComment(
        self,
        **kwargs: Unpack[schemas.LockComment],
    ) -> components.CommentResponse:
        """A moderator can lock a comment (IE disable replies).

        Returns:
            components.CommentResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment/lock"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommentResponse(r.json())

    def LikeComment(
        self,
        **kwargs: Unpack[schemas.CreateCommentLike],
    ) -> components.CommentResponse:
        """..."""

        url = "/".join([self.url, f"api/{self.version}/comment/like"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommentResponse(r.json())

    def ListCommentLikes(
        self,
        comment_id: schemas.CommentId,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> components.PagedResponse_VoteView_:
        """List a comment's likes.

        Admin-only.

        Params:
            comment_id: ...
            limit: ...
            page_cursor: ...

        Returns:
            components.PagedResponse_VoteView_
        """

        url = "/".join([self.url, f"api/{self.version}/comment/like/list"])
        params: dict[str, Any] | None = {
            "comment_id": comment_id,
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_VoteView_(r.json())

    def SaveComment(
        self,
        **kwargs: Unpack[schemas.SaveComment],
    ) -> components.CommentResponse:
        """Save a comment.

        Returns:
            components.CommentResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment/save"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.CommentResponse(r.json())

    def DistinguishComment(
        self,
        **kwargs: Unpack[schemas.DistinguishComment],
    ) -> components.CommentResponse:
        """Distinguishes a comment (speak as moderator)

        Returns:
            components.CommentResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment/distinguish"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommentResponse(r.json())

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
    ) -> components.PagedResponse_CommentView_:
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
            time_range_seconds: Filter to within a given time range, in seconds. IE 60 would give
                results for the past minute.
            sort: ...
            type_: ...

        Returns:
            components.PagedResponse_CommentView_
        """

        url = "/".join([self.url, f"api/{self.version}/comment/list"])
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
        return components.PagedResponse_CommentView_(r.json())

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
    ) -> components.PagedResponse_CommentSlimView_:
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
            time_range_seconds: Filter to within a given time range, in seconds. IE 60 would give
                results for the past minute.
            sort: ...
            type_: ...

        Returns:
            components.PagedResponse_CommentSlimView_
        """

        url = "/".join([self.url, f"api/{self.version}/comment/list/slim"])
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
        return components.PagedResponse_CommentSlimView_(r.json())

    def WarnComment(
        self,
        **kwargs: Unpack[schemas.CreateCommentWarning],
    ) -> components.CommentResponse:
        """Creates a warning against a comment and notifies the user.

        Returns:
            components.CommentResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment/warn"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommentResponse(r.json())

    def CreateCommentReport(
        self,
        **kwargs: Unpack[schemas.CreateCommentReport],
    ) -> components.CommentReportResponse:
        """Report a comment.

        Returns:
            components.CommentReportResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment/report"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommentReportResponse(r.json())

    def ResolveCommentReport(
        self,
        **kwargs: Unpack[schemas.ResolveCommentReport],
    ) -> components.CommentReportResponse:
        """Resolve a comment report.

        Only a mod can do this.

        Returns:
            components.CommentReportResponse
        """

        url = "/".join([self.url, f"api/{self.version}/comment/report/resolve"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.CommentReportResponse(r.json())

    def CreatePrivateMessage(
        self,
        **kwargs: Unpack[schemas.CreatePrivateMessage],
    ) -> components.PrivateMessageResponse:
        """Create a private message.

        Returns:
            components.PrivateMessageResponse
        """

        url = "/".join([self.url, f"api/{self.version}/private_message"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PrivateMessageResponse(r.json())

    def EditPrivateMessage(
        self,
        **kwargs: Unpack[schemas.EditPrivateMessage],
    ) -> components.PrivateMessageResponse:
        """Edit a private message.

        Returns:
            components.PrivateMessageResponse
        """

        url = "/".join([self.url, f"api/{self.version}/private_message"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.PrivateMessageResponse(r.json())

    def DeletePrivateMessage(
        self,
        **kwargs: Unpack[schemas.DeletePrivateMessage],
    ) -> components.PrivateMessageResponse:
        """Delete a private message.

        Returns:
            components.PrivateMessageResponse
        """

        url = "/".join([self.url, f"api/{self.version}/private_message"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.PrivateMessageResponse(r.json())

    def CreatePrivateMessageReport(
        self,
        **kwargs: Unpack[schemas.CreatePrivateMessageReport],
    ) -> components.PrivateMessageReportResponse:
        """Create a report for a private message.

        Returns:
            components.PrivateMessageReportResponse
        """

        url = "/".join([self.url, f"api/{self.version}/private_message/report"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PrivateMessageReportResponse(r.json())

    def ResolvePrivateMessageReport(
        self,
        **kwargs: Unpack[schemas.ResolvePrivateMessageReport],
    ) -> components.PrivateMessageReportResponse:
        """Resolve a report for a private message.

        Returns:
            components.PrivateMessageReportResponse
        """

        url = "/".join([self.url, f"api/{self.version}/private_message/report/resolve"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.PrivateMessageReportResponse(r.json())

    def Register(
        self,
        **kwargs: Unpack[schemas.Register],
    ) -> components.LoginResponse:
        """Register a new user.

        Returns:
            components.LoginResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/register"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.LoginResponse(r.json())

    def Login(
        self,
        **kwargs: Unpack[schemas.Login],
    ) -> components.LoginResponse:
        """Log into lemmy.

        Returns:
            components.LoginResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/login"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.LoginResponse(r.json())

    def Logout(
        self,
    ) -> components.SuccessResponse:
        """Invalidate the currently used auth token.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/logout"])
        r = self.client.post(url=url)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def GetPersonDetails(
        self,
        username: str | None = None,
        person_id: schemas.PersonId | None = None,
    ) -> components.GetPersonDetailsResponse:
        """Get the details for a person.

        Params:
            username: Example: dessalines , or dessalines@xyz.tld
            person_id: ...

        Returns:
            components.GetPersonDetailsResponse
        """

        url = "/".join([self.url, f"api/{self.version}/person"])
        params: dict[str, Any] | None = {
            "username": username,
            "person_id": person_id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.GetPersonDetailsResponse(r.json())

    def ListPersonContent(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        community_name: str | None = None,
        community_id: schemas.CommunityId | None = None,
        username: str | None = None,
        person_id: schemas.PersonId | None = None,
        type_: schemas.PersonContentType | schemas.PersonContentType_Opts | None = None,
    ) -> components.PagedResponse_PostCommentCombinedView_:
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
            components.PagedResponse_PostCommentCombinedView_
        """

        url = "/".join([self.url, f"api/{self.version}/person/content"])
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
        return components.PagedResponse_PostCommentCombinedView_(r.json())

    def NotePerson(
        self,
        **kwargs: Unpack[schemas.NotePerson],
    ) -> components.SuccessResponse:
        """Make a note for a person.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/person/note"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ListPersons(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        community_id: schemas.CommunityId | None = None,
        search_title_only: bool | None = None,
        search_term: str | None = None,
        sort: schemas.PersonSortType | schemas.PersonSortType_Opts | None = None,
        type_: schemas.PersonListingType | schemas.PersonListingType_Opts | None = None,
    ) -> components.PagedResponse_PersonView_:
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
            components.PagedResponse_PersonView_
        """

        url = "/".join([self.url, f"api/{self.version}/person/list"])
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
        return components.PagedResponse_PersonView_(r.json())

    def BanPerson(
        self,
        **kwargs: Unpack[schemas.BanPerson],
    ) -> components.PersonResponse:
        """Ban a person from your site.

        Returns:
            components.PersonResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/ban"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PersonResponse(r.json())

    def AdminListUsers(
        self,
        limit: int | None = None,
        sort: schemas.LocalUserSortType | schemas.LocalUserSortType_Opts | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        banned_only: bool | None = None,
    ) -> components.PagedResponse_LocalUserView_:
        """Get a list of users.

        Params:
            limit: ...
            sort: ...
            page_cursor: ...
            banned_only: ...

        Returns:
            components.PagedResponse_LocalUserView_
        """

        url = "/".join([self.url, f"api/{self.version}/admin/users"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "sort": sort,
            "page_cursor": page_cursor,
            "banned_only": banned_only,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_LocalUserView_(r.json())

    def BlockPerson(
        self,
        **kwargs: Unpack[schemas.BlockPerson],
    ) -> components.PersonResponse:
        """Block a person.

        Returns:
            components.PersonResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/block/person"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.PersonResponse(r.json())

    def GetCaptcha(
        self,
    ) -> components.GetCaptchaResponse:
        """Fetch a Captcha.

        Returns:
            components.GetCaptchaResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/get_captcha"])
        r = self.client.get(url=url)
        r.raise_for_status()
        return components.GetCaptchaResponse(r.json())

    def ResetPassword(
        self,
        **kwargs: Unpack[schemas.ResetPassword],
    ) -> components.SuccessResponse:
        """Reset your password.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/password/reset"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ChangePasswordAfterReset(
        self,
        **kwargs: Unpack[schemas.ChangePasswordAfterReset],
    ) -> components.SuccessResponse:
        """Change your password from an email / token based reset.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/password/change_after_reset"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def MarkAllNotificationsAsRead(
        self,
    ) -> components.SuccessResponse:
        """Mark all notifications as read.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/notification/mark_as_read/all"])
        r = self.client.post(url=url)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def MarkNotificationAsRead(
        self,
        **kwargs: Unpack[schemas.MarkNotificationAsRead],
    ) -> components.SuccessResponse:
        """Mark a notification as read.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/notification/mark_as_read"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def SaveUserSettings(
        self,
        **kwargs: Unpack[schemas.SaveUserSettings],
    ) -> components.SuccessResponse:
        """Save your user settings.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/settings/save"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ChangePassword(
        self,
        **kwargs: Unpack[schemas.ChangePassword],
    ) -> components.LoginResponse:
        """Change your user password.

        Returns:
            components.LoginResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/password/change"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.LoginResponse(r.json())

    def ChangeEmail(
        self,
        **kwargs: Unpack[schemas.ChangeEmail],
    ) -> components.SuccessResponse:
        """Change your account email.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/email/change"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ListNotifications(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        creator_id: schemas.PersonId | None = None,
        unread_only: bool | None = None,
        type_: schemas.NotificationTypeFilter | schemas.NotificationTypeFilter_Opts | None = None,
    ) -> components.PagedResponse_NotificationView_:
        """Get your inbox (replies, comment mentions, post mentions, and
        messages)

        Params:
            limit: ...
            page_cursor: ...
            creator_id: ...
            unread_only: ...
            type_: ...

        Returns:
            components.PagedResponse_NotificationView_
        """

        url = "/".join([self.url, f"api/{self.version}/account/notification/list"])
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
        return components.PagedResponse_NotificationView_(r.json())

    def VerifyEmail(
        self,
        **kwargs: Unpack[schemas.VerifyEmail],
    ) -> components.SuccessResponse:
        """Verify your email

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/email/verify"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ResendVerificationEmail(
        self,
        **kwargs: Unpack[schemas.ResendVerificationEmail],
    ) -> components.SuccessResponse:
        """Resend a verification email.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/auth/email/resend_verification"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ListPersonSaved(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        search_term: str | None = None,
        type_: schemas.PersonContentType | schemas.PersonContentType_Opts | None = None,
    ) -> components.PagedResponse_PostCommentCombinedView_:
        """List your saved content.

        Params:
            limit: ...
            page_cursor: ...
            search_term: ...
            type_: ...

        Returns:
            components.PagedResponse_PostCommentCombinedView_
        """

        url = "/".join([self.url, f"api/{self.version}/account/saved"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "search_term": search_term,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_PostCommentCombinedView_(r.json())

    def ListPersonRead(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> components.PagedResponse_PostView_:
        """List your read content.

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            components.PagedResponse_PostView_
        """

        url = "/".join([self.url, f"api/{self.version}/account/read"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_PostView_(r.json())

    def ListPersonHidden(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> components.PagedResponse_PostView_:
        """List your hidden content.

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            components.PagedResponse_PostView_
        """

        url = "/".join([self.url, f"api/{self.version}/account/hidden"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_PostView_(r.json())

    def ListPersonLiked(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        like_type: schemas.LikeType | schemas.LikeType_Opts | None = None,
        type_: schemas.PersonContentType | schemas.PersonContentType_Opts | None = None,
    ) -> components.PagedResponse_PostCommentCombinedView_:
        """List your liked content.

        Params:
            limit: ...
            page_cursor: ...
            like_type: ...
            type_: ...

        Returns:
            components.PagedResponse_PostCommentCombinedView_
        """

        url = "/".join([self.url, f"api/{self.version}/account/liked"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "like_type": like_type,
            "type_": type_,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_PostCommentCombinedView_(r.json())

    def AddAdmin(
        self,
        **kwargs: Unpack[schemas.AddAdmin],
    ) -> components.AddAdminResponse:
        """Add an admin to your site.

        Returns:
            components.AddAdminResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/add"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.AddAdminResponse(r.json())

    def ListRegistrationApplications(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        unread_only: bool | None = None,
    ) -> components.PagedResponse_RegistrationApplicationView_:
        """List the registration applications.

        Params:
            limit: ...
            page_cursor: ...
            unread_only: Only shows the unread applications (IE those without an admin actor)

        Returns:
            components.PagedResponse_RegistrationApplicationView_
        """

        url = "/".join([self.url, f"api/{self.version}/admin/registration_application/list"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
            "unread_only": unread_only,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_RegistrationApplicationView_(r.json())

    def ApproveRegistrationApplication(
        self,
        **kwargs: Unpack[schemas.ApproveRegistrationApplication],
    ) -> components.RegistrationApplicationResponse:
        """Approve a registration application

        Returns:
            components.RegistrationApplicationResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/registration_application/approve"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.RegistrationApplicationResponse(r.json())

    def GetRegistrationApplication(
        self,
        person_id: schemas.PersonId,
    ) -> components.RegistrationApplicationResponse:
        """Get the application a user submitted when they first registered their
        account

        Params:
            person_id: ...

        Returns:
            components.RegistrationApplicationResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/registration_application"])
        params: dict[str, Any] | None = {
            "person_id": person_id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.RegistrationApplicationResponse(r.json())

    def PurgePerson(
        self,
        **kwargs: Unpack[schemas.PurgePerson],
    ) -> components.SuccessResponse:
        """Purge / Delete a person from the database.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/purge/person"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def PurgeCommunity(
        self,
        **kwargs: Unpack[schemas.PurgeCommunity],
    ) -> components.SuccessResponse:
        """Purge / Delete a community from the database.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/purge/community"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def PurgePost(
        self,
        **kwargs: Unpack[schemas.PurgePost],
    ) -> components.SuccessResponse:
        """Purge / Delete a post from the database.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/purge/post"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def PurgeComment(
        self,
        **kwargs: Unpack[schemas.PurgeComment],
    ) -> components.SuccessResponse:
        """Purge / Delete a comment from the database.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/purge/comment"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def CreateCustomEmoji(
        self,
        **kwargs: Unpack[schemas.CreateCustomEmoji],
    ) -> components.CustomEmojiResponse:
        """Create a new custom emoji.

        Returns:
            components.CustomEmojiResponse
        """

        url = "/".join([self.url, f"api/{self.version}/custom_emoji"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CustomEmojiResponse(r.json())

    def EditCustomEmoji(
        self,
        **kwargs: Unpack[schemas.EditCustomEmoji],
    ) -> components.CustomEmojiResponse:
        """Edit an existing custom emoji.

        Returns:
            components.CustomEmojiResponse
        """

        url = "/".join([self.url, f"api/{self.version}/custom_emoji"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.CustomEmojiResponse(r.json())

    def DeleteCustomEmoji(
        self,
        **kwargs: Unpack[schemas.DeleteCustomEmoji],
    ) -> components.SuccessResponse:
        """Delete a custom emoji.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/custom_emoji"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ListCustomEmojis(
        self,
        category: str | None = None,
    ) -> components.ListCustomEmojisResponse:
        """List custom emojis

        Params:
            category: ...

        Returns:
            components.ListCustomEmojisResponse
        """

        url = "/".join([self.url, f"api/{self.version}/custom_emoji/list"])
        params: dict[str, Any] | None = {
            "category": category,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.ListCustomEmojisResponse(r.json())

    def CreateTagline(
        self,
        **kwargs: Unpack[schemas.CreateTagline],
    ) -> components.TaglineResponse:
        """Create a new tagline

        Returns:
            components.TaglineResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/tagline"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.TaglineResponse(r.json())

    def EditTagline(
        self,
        **kwargs: Unpack[schemas.EditTagline],
    ) -> components.TaglineResponse:
        """Edit an existing tagline

        Returns:
            components.TaglineResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/tagline"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.TaglineResponse(r.json())

    def DeleteTagline(
        self,
        **kwargs: Unpack[schemas.DeleteTagline],
    ) -> components.SuccessResponse:
        """Delete a tagline

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/tagline"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ListTaglines(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> components.PagedResponse_Tagline_:
        """List taglines.

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            components.PagedResponse_Tagline_
        """

        url = "/".join([self.url, f"api/{self.version}/admin/tagline/list"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_Tagline_(r.json())

    def CreateCommunityTag(
        self,
        **kwargs: Unpack[schemas.CreateCommunityTag],
    ) -> components.CommunityTag:
        """Create a community post tag.

        Returns:
            components.CommunityTag
        """

        url = "/".join([self.url, f"api/{self.version}/community/tag"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommunityTag(r.json())

    def EditCommunityTag(
        self,
        **kwargs: Unpack[schemas.EditCommunityTag],
    ) -> components.CommunityTag:
        """Edit a community post tag.

        Returns:
            components.CommunityTag
        """

        url = "/".join([self.url, f"api/{self.version}/community/tag"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.CommunityTag(r.json())

    def DeleteCommunityTag(
        self,
        **kwargs: Unpack[schemas.DeleteCommunityTag],
    ) -> components.CommunityTag:
        """Delete a post tag in a community.

        Returns:
            components.CommunityTag
        """

        url = "/".join([self.url, f"api/{self.version}/community/tag"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.CommunityTag(r.json())

    def CreateOAuthProvider(
        self,
        **kwargs: Unpack[schemas.CreateOAuthProvider],
    ) -> components.AdminOAuthProvider:
        """Create a new oauth provider method

        Returns:
            components.AdminOAuthProvider
        """

        url = "/".join([self.url, f"api/{self.version}/oauth_provider"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.AdminOAuthProvider(r.json())

    def EditOAuthProvider(
        self,
        **kwargs: Unpack[schemas.EditOAuthProvider],
    ) -> components.AdminOAuthProvider:
        """Edit an existing oauth provider method

        Returns:
            components.AdminOAuthProvider
        """

        url = "/".join([self.url, f"api/{self.version}/oauth_provider"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.AdminOAuthProvider(r.json())

    def DeleteOAuthProvider(
        self,
        **kwargs: Unpack[schemas.DeleteOAuthProvider],
    ) -> components.SuccessResponse:
        """Delete an oauth provider method

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/oauth_provider"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def AuthenticateWithOAuth(
        self,
        **kwargs: Unpack[schemas.AuthenticateWithOauth],
    ) -> components.LoginResponse:
        """Authenticate with OAuth

        Returns:
            components.LoginResponse
        """

        url = "/".join([self.url, f"api/{self.version}/oauth/authenticate"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.LoginResponse(r.json())

    def GetFederatedInstances(
        self,
        kind: schemas.GetFederatedInstancesKind | schemas.GetFederatedInstancesKind_Opts,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
        domain_filter: str | None = None,
    ) -> components.PagedResponse_FederatedInstanceView_:
        """Fetch federated instances.

        Params:
            kind: ...
            limit: ...
            page_cursor: ...
            domain_filter: ...

        Returns:
            components.PagedResponse_FederatedInstanceView_
        """

        url = "/".join([self.url, f"api/{self.version}/federated_instances"])
        params: dict[str, Any] | None = {
            "kind": kind,
            "limit": limit,
            "page_cursor": page_cursor,
            "domain_filter": domain_filter,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_FederatedInstanceView_(r.json())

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
    ) -> components.PagedResponse_ReportCombinedView_:
        """List user reports.

        Params:
            my_reports_only: If true, view all your created reports. Works for non-admins/mods
                also.
            show_community_rule_violations: Only for admins: also show reports with
                `violates_instance_rules=false`
            limit: ...
            page_cursor: ...
            sort: If this is None, then the default sort is Old / First In First Out if
                viewing unresolved reports, but new if viewing all reports. Setting
                this overrides the default.
            community_id: if no community is given, it returns reports for all communities
                moderated by the auth user
            post_id: Filter by the post id. Can return either comment or post reports.
            type_: Filter the type of report.
            unresolved_only: Only shows the unresolved reports

        Returns:
            components.PagedResponse_ReportCombinedView_
        """

        url = "/".join([self.url, f"api/{self.version}/report/list"])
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
        return components.PagedResponse_ReportCombinedView_(r.json())

    def UserBlockInstanceCommunities(
        self,
        **kwargs: Unpack[schemas.UserBlockInstanceCommunitiesParams],
    ) -> components.SuccessResponse:
        """Block an instance's communities as a user.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/block/instance/communities"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def UserBlockInstancePersons(
        self,
        **kwargs: Unpack[schemas.UserBlockInstancePersonsParams],
    ) -> components.SuccessResponse:
        """Block an instance's persons as a user.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/block/instance/persons"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def AdminBlockInstance(
        self,
        **kwargs: Unpack[schemas.AdminBlockInstanceParams],
    ) -> components.SuccessResponse:
        """Globally block an instance as admin.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/instance/block"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def AdminAllowInstance(
        self,
        **kwargs: Unpack[schemas.AdminAllowInstanceParams],
    ) -> components.SuccessResponse:
        """Globally allow an instance as admin.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/admin/instance/allow"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def UploadUserAvatar(
        self,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> components.UploadImageResponse:
        """Upload new user avatar.

        Returns:
            components.UploadImageResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/avatar"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.UploadImageResponse(r.json())

    def DeleteUserAvatar(
        self,
    ) -> components.SuccessResponse:
        """Delete the user avatar.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/avatar"])
        r = self.client.delete(url=url)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def UploadUserBanner(
        self,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> components.UploadImageResponse:
        """Upload new user banner.

        Returns:
            components.UploadImageResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/banner"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.UploadImageResponse(r.json())

    def DeleteUserBanner(
        self,
    ) -> components.SuccessResponse:
        """Delete the user banner.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/banner"])
        r = self.client.delete(url=url)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def UploadCommunityIcon(
        self,
        id: schemas.CommunityId,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> components.UploadImageResponse:
        """Upload new community icon.

        Params:
            id: ...

        Returns:
            components.UploadImageResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/icon"])
        params: dict[str, Any] | None = {
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, params=params, json=data)
        r.raise_for_status()
        return components.UploadImageResponse(r.json())

    def DeleteCommunityIcon(
        self,
        **kwargs: Unpack[schemas.CommunityIdQuery],
    ) -> components.SuccessResponse:
        """Delete the community icon.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/icon"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def UploadCommunityBanner(
        self,
        id: schemas.CommunityId,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> components.UploadImageResponse:
        """Upload new community banner.

        Params:
            id: ...

        Returns:
            components.UploadImageResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/banner"])
        params: dict[str, Any] | None = {
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, params=params, json=data)
        r.raise_for_status()
        return components.UploadImageResponse(r.json())

    def DeleteCommunityBanner(
        self,
        **kwargs: Unpack[schemas.CommunityIdQuery],
    ) -> components.SuccessResponse:
        """Delete the community banner.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/banner"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def UploadSiteIcon(
        self,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> components.UploadImageResponse:
        """Upload new site icon.

        Returns:
            components.UploadImageResponse
        """

        url = "/".join([self.url, f"api/{self.version}/site/icon"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.UploadImageResponse(r.json())

    def DeleteSiteIcon(
        self,
    ) -> components.SuccessResponse:
        """Delete the site icon.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/site/icon"])
        r = self.client.delete(url=url)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def UploadSiteBanner(
        self,
        **kwargs: Unpack[schemas.PostImageRequest],
    ) -> components.UploadImageResponse:
        """Upload new site banner.

        Returns:
            components.UploadImageResponse
        """

        url = "/".join([self.url, f"api/{self.version}/site/banner"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.UploadImageResponse(r.json())

    def DeleteSiteBanner(
        self,
    ) -> components.SuccessResponse:
        """Delete the site banner.

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/site/banner"])
        r = self.client.delete(url=url)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ImageHealth(
        self,
    ) -> components.SuccessResponse:
        """Health check for image functionality

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/image/health"])
        r = self.client.get(url=url)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def MarkDonationDialogShown(
        self,
    ) -> components.SuccessResponse:
        """..."""

        url = "/".join([self.url, f"api/{self.version}/account/donation_dialog_shown"])
        r = self.client.post(url=url)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def CreateMultiCommunity(
        self,
        **kwargs: Unpack[schemas.CreateMultiCommunity],
    ) -> components.MultiCommunityResponse:
        """..."""

        url = "/".join([self.url, f"api/{self.version}/multi_community"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.MultiCommunityResponse(r.json())

    def EditMultiCommunity(
        self,
        **kwargs: Unpack[schemas.EditMultiCommunity],
    ) -> components.MultiCommunityResponse:
        """..."""

        url = "/".join([self.url, f"api/{self.version}/multi_community"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.MultiCommunityResponse(r.json())

    def GetMultiCommunity(
        self,
        name: str | None = None,
        id: schemas.MultiCommunityId | None = None,
    ) -> components.GetMultiCommunityResponse:
        """..."""

        url = "/".join([self.url, f"api/{self.version}/multi_community"])
        params: dict[str, Any] | None = {
            "name": name,
            "id": id,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.GetMultiCommunityResponse(r.json())

    def CreateMultiCommunityEntry(
        self,
        **kwargs: Unpack[schemas.CreateOrDeleteMultiCommunityEntry],
    ) -> components.CommunityResponse:
        """..."""

        url = "/".join([self.url, f"api/{self.version}/multi_community/entry"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CommunityResponse(r.json())

    def DeleteMultiCommunityEntry(
        self,
        **kwargs: Unpack[schemas.CreateOrDeleteMultiCommunityEntry],
    ) -> components.SuccessResponse:
        """..."""

        url = "/".join([self.url, f"api/{self.version}/multi_community/entry"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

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
    ) -> components.PagedResponse_MultiCommunityView_:
        """..."""

        url = "/".join([self.url, f"api/{self.version}/multi_community/list"])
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
        return components.PagedResponse_MultiCommunityView_(r.json())

    def FollowMultiCommunity(
        self,
        **kwargs: Unpack[schemas.FollowMultiCommunity],
    ) -> components.MultiCommunityResponse:
        """..."""

        url = "/".join([self.url, f"api/{self.version}/multi_community/follow"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.MultiCommunityResponse(r.json())

    def EditCommunityNotifications(
        self,
        **kwargs: Unpack[schemas.EditCommunityNotifications],
    ) -> components.SuccessResponse:
        """Change notification settings for a community

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/community/notifications"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def EditPostNotifications(
        self,
        **kwargs: Unpack[schemas.EditPostNotifications],
    ) -> components.SuccessResponse:
        """Change notification settings for a post

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/post/notifications"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.put(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def CreateRegistrationInvitation(
        self,
        **kwargs: Unpack[schemas.CreateInvitation],
    ) -> components.CreateInvitationResponse:
        """Create a new registration invitation

        Returns:
            components.CreateInvitationResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/invite"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.post(url=url, json=data)
        r.raise_for_status()
        return components.CreateInvitationResponse(r.json())

    def RevokeRegistrationInvitation(
        self,
        **kwargs: Unpack[schemas.RevokeInvitation],
    ) -> components.SuccessResponse:
        """Revoke a previously created registration invitation

        Returns:
            components.SuccessResponse
        """

        url = "/".join([self.url, f"api/{self.version}/account/invite"])
        data = {k: v for k, v in kwargs.items() if v is not None}
        r = self.client.delete(url=url, json=data)
        r.raise_for_status()
        return components.SuccessResponse(r.json())

    def ListRegistrationInvitations(
        self,
        limit: int | None = None,
        page_cursor: schemas.PaginationCursor | None = None,
    ) -> components.PagedResponse_LocalUserInvite_:
        """Revoke a previously created registration invitation

        Params:
            limit: ...
            page_cursor: ...

        Returns:
            components.PagedResponse_LocalUserInvite_
        """

        url = "/".join([self.url, f"api/{self.version}/account/invite/list"])
        params: dict[str, Any] | None = {
            "limit": limit,
            "page_cursor": page_cursor,
        }
        params = {k: v for k, v in params.items() if v is not None}
        r = self.client.get(url=url, params=params)
        r.raise_for_status()
        return components.PagedResponse_LocalUserInvite_(r.json())

    def Nodeinfo(
        self,
    ) -> components.NodeInfo:
        """Metadata for the instance

        Returns:
            components.NodeInfo
        """

        url = "/".join([self.url, "nodeinfo/2.1"])
        r = self.client.get(url=url)
        r.raise_for_status()
        return components.NodeInfo(r.json())
