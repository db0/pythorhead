from __future__ import annotations

from enum import Enum
from typing import Any, TypeAlias, TypedDict

from typing_extensions import NotRequired

SiteId: TypeAlias = int
DbUrl: TypeAlias = str
InstanceId: TypeAlias = int
LocalSiteId: TypeAlias = int
MultiCommunityId: TypeAlias = int
PersonId: TypeAlias = int
LanguageId: TypeAlias = int
TaglineId: TypeAlias = int
OAuthProviderId: TypeAlias = int
SensitiveString: TypeAlias = str
LocalUserId: TypeAlias = int
CommunityId: TypeAlias = int
PostId: TypeAlias = int
PaginationCursor: TypeAlias = str
ModlogId: TypeAlias = int
CommentId: TypeAlias = int
CommunityTagId: TypeAlias = int
CommunityTagsView: TypeAlias = list["CommunityTag"]
ResolveObjectView: TypeAlias = "PostView | CommentView | PersonView | CommunityView | MultiCommunityView"
CommunityReportId: TypeAlias = int
PostReportId: TypeAlias = int
CommentReportId: TypeAlias = int
PrivateMessageId: TypeAlias = int
PrivateMessageReportId: TypeAlias = int
PostCommentCombinedView: TypeAlias = "PostView | CommentView"
NotificationId: TypeAlias = int
NotificationData: TypeAlias = "CommentView | PostView | PrivateMessageView | ModlogView"
RegistrationApplicationId: TypeAlias = int
CustomEmojiId: TypeAlias = int
ActivityId: TypeAlias = int
ReportCombinedView: TypeAlias = "PostReportView | CommentReportView | PrivateMessageReportView | CommunityReportView"
InvitationId: TypeAlias = int


class ListingType(str, Enum):
    all = 'all'
    local = 'local'
    subscribed = 'subscribed'
    moderator_view = 'moderator_view'
    suggested = 'suggested'


class RegistrationMode(str, Enum):
    closed = 'closed'
    require_application = 'require_application'
    require_invitation = 'require_invitation'
    open = 'open'


class PostListingMode(str, Enum):
    list = 'list'
    card = 'card'
    small_card = 'small_card'


class PostSortType(str, Enum):
    active = 'active'
    hot = 'hot'
    new = 'new'
    old = 'old'
    top = 'top'
    most_comments = 'most_comments'
    new_comments = 'new_comments'
    controversial = 'controversial'
    scaled = 'scaled'


class CommentSortType(str, Enum):
    hot = 'hot'
    top = 'top'
    new = 'new'
    old = 'old'
    controversial = 'controversial'


class VoteSettings(str, Enum):
    all = 'all'
    local = 'local'
    subscribed = 'subscribed'
    disable = 'disable'


class ImageMode(str, Enum):
    none = 'none'
    store_link_previews = 'store_link_previews'
    proxy_all_images = 'proxy_all_images'


class CommunityFollowerState(str, Enum):
    accepted = 'accepted'
    pending = 'pending'
    approval_required = 'approval_required'
    denied = 'denied'


class CommunityNotificationsMode(str, Enum):
    all_posts_and_comments = 'all_posts_and_comments'
    all_posts = 'all_posts'
    replies_and_mentions = 'replies_and_mentions'
    mute = 'mute'


class VoteShow(str, Enum):
    show = 'show'
    show_for_others = 'show_for_others'
    hide = 'hide'


class LowBandwidthMode(str, Enum):
    auto = 'auto'
    never = 'never'
    always = 'always'


class CommunityVisibility(str, Enum):
    public = 'public'
    unlisted = 'unlisted'
    local_only_public = 'local_only_public'
    local_only_private = 'local_only_private'
    private = 'private'


class ModlogKind(str, Enum):
    admin_add = 'admin_add'
    admin_ban = 'admin_ban'
    admin_allow_instance = 'admin_allow_instance'
    admin_block_instance = 'admin_block_instance'
    admin_purge_comment = 'admin_purge_comment'
    admin_purge_community = 'admin_purge_community'
    admin_purge_person = 'admin_purge_person'
    admin_purge_post = 'admin_purge_post'
    mod_add_to_community = 'mod_add_to_community'
    mod_ban_from_community = 'mod_ban_from_community'
    admin_feature_post_site = 'admin_feature_post_site'
    mod_feature_post_community = 'mod_feature_post_community'
    mod_change_community_visibility = 'mod_change_community_visibility'
    mod_lock_post = 'mod_lock_post'
    mod_remove_comment = 'mod_remove_comment'
    admin_remove_community = 'admin_remove_community'
    mod_remove_post = 'mod_remove_post'
    mod_transfer_community = 'mod_transfer_community'
    mod_lock_comment = 'mod_lock_comment'
    mod_warn_comment = 'mod_warn_comment'
    mod_warn_post = 'mod_warn_post'


class ModlogKindFilter(str, Enum):
    all = 'all'
    admin_add = 'admin_add'
    admin_ban = 'admin_ban'
    admin_allow_instance = 'admin_allow_instance'
    admin_block_instance = 'admin_block_instance'
    admin_purge_comment = 'admin_purge_comment'
    admin_purge_community = 'admin_purge_community'
    admin_purge_person = 'admin_purge_person'
    admin_purge_post = 'admin_purge_post'
    mod_add_to_community = 'mod_add_to_community'
    mod_ban_from_community = 'mod_ban_from_community'
    admin_feature_post_site = 'admin_feature_post_site'
    mod_feature_post_community = 'mod_feature_post_community'
    mod_change_community_visibility = 'mod_change_community_visibility'
    mod_lock_post = 'mod_lock_post'
    mod_remove_comment = 'mod_remove_comment'
    admin_remove_community = 'admin_remove_community'
    mod_remove_post = 'mod_remove_post'
    mod_transfer_community = 'mod_transfer_community'
    mod_lock_comment = 'mod_lock_comment'
    mod_warn_comment = 'mod_warn_comment'
    mod_warn_post = 'mod_warn_post'


class PostNotificationsMode(str, Enum):
    all_comments = 'all_comments'
    replies_and_mentions = 'replies_and_mentions'
    mute = 'mute'


class TagColor(str, Enum):
    color01 = 'color01'
    color02 = 'color02'
    color03 = 'color03'
    color04 = 'color04'
    color05 = 'color05'
    color06 = 'color06'
    color07 = 'color07'
    color08 = 'color08'
    color09 = 'color09'
    color10 = 'color10'


class SearchType(str, Enum):
    all = 'all'
    comments = 'comments'
    posts = 'posts'
    communities = 'communities'
    users = 'users'
    multi_communities = 'multi_communities'


class CommunitySortType(str, Enum):
    active_six_months = 'active_six_months'
    active_monthly = 'active_monthly'
    active_weekly = 'active_weekly'
    active_daily = 'active_daily'
    hot = 'hot'
    new = 'new'
    old = 'old'
    name_asc = 'name_asc'
    name_desc = 'name_desc'
    comments = 'comments'
    posts = 'posts'
    subscribers = 'subscribers'
    subscribers_local = 'subscribers_local'


class PostFeatureType(str, Enum):
    local = 'local'
    community = 'community'


class PersonContentType(str, Enum):
    all = 'all'
    comments = 'comments'
    posts = 'posts'


class PersonListingType(str, Enum):
    all = 'all'
    local = 'local'


class PersonSortType(str, Enum):
    new = 'new'
    old = 'old'
    post_score = 'post_score'
    comment_score = 'comment_score'


class LocalUserSortType(str, Enum):
    new = 'new'
    old = 'old'


class NotificationType(str, Enum):
    mention = 'mention'
    reply = 'reply'
    subscribed = 'subscribed'
    private_message = 'private_message'
    mod_action = 'mod_action'


class NotificationTypeFilter(str, Enum):
    all = 'all'
    mention = 'mention'
    reply = 'reply'
    subscribed = 'subscribed'
    private_message = 'private_message'
    mod_action = 'mod_action'


class LikeType(str, Enum):
    all = 'all'
    liked_only = 'liked_only'
    disliked_only = 'disliked_only'


class GetFederatedInstancesKind(str, Enum):
    all = 'all'
    linked = 'linked'
    allowed = 'allowed'
    blocked = 'blocked'


class ReportType(str, Enum):
    all = 'all'
    posts = 'posts'
    comments = 'comments'
    private_messages = 'private_messages'
    communities = 'communities'


class ReportSortType(str, Enum):
    default = 'default'
    new = 'new'
    old = 'old'


class MultiCommunityListingType(str, Enum):
    all = 'all'
    local = 'local'
    subscribed = 'subscribed'


class MultiCommunitySortType(str, Enum):
    new = 'new'
    old = 'old'
    name_asc = 'name_asc'
    name_desc = 'name_desc'
    communities = 'communities'
    subscribers = 'subscribers'
    subscribers_local = 'subscribers_local'


# Special case for multipart/form bodies (not from api spec)
class PostImageRequest(TypedDict):
    image: bytes


class Site(TypedDict):
    content_warning: NotRequired[str]
    instance_id: InstanceId
    inbox_url: DbUrl
    last_refreshed_at: str
    ap_id: DbUrl
    summary: NotRequired[str]
    banner: NotRequired[DbUrl]
    icon: NotRequired[DbUrl]
    updated_at: NotRequired[str]
    published_at: str
    sidebar: NotRequired[str]
    name: str
    id: SiteId


class LocalSite(TypedDict):
    max_invites_per_user_allowed: int
    banned_users_percent: int
    user_retention_half_year_percent: int
    user_retention_month_percent: int
    total_communities: int
    total_users: int
    total_comments: int
    total_posts: int
    linked_instances: int
    image_upload_disabled: bool
    image_allow_video_uploads: bool
    image_max_upload_size: int
    image_max_banner_size: int
    image_max_avatar_size: int
    image_max_thumbnail_size: int
    image_upload_timeout_seconds: int
    image_proxy_bypass_domains: NotRequired[str]
    image_mode: ImageMode
    default_items_per_page: int
    suggested_multi_community_id: NotRequired[MultiCommunityId]
    email_notifications_disabled: bool
    users_active_half_year: int
    users_active_month: int
    users_active_week: int
    users_active_day: int
    local_communities: int
    local_comments: int
    local_posts: int
    local_users: int
    nsfw_content_disallowed: bool
    default_post_time_range_seconds: NotRequired[int]
    default_comment_downvotes: VoteSettings
    default_comment_upvotes: VoteSettings
    default_post_downvotes: VoteSettings
    default_post_upvotes: VoteSettings
    oauth_registration: bool
    default_comment_sort_type: CommentSortType
    default_post_sort_type: PostSortType
    default_post_listing_mode: PostListingMode
    federation_signed_fetch: bool
    reports_email_admins: bool
    registration_mode: RegistrationMode
    updated_at: NotRequired[str]
    published_at: str
    federation_enabled: bool
    slur_filter_regex: NotRequired[str]
    application_email_admins: bool
    legal_information: NotRequired[str]
    default_post_listing_type: ListingType
    default_theme: str
    private_instance: bool
    application_question: NotRequired[str]
    email_verification_required: bool
    community_creation_admin_only: bool
    site_setup: bool
    site_id: SiteId
    id: LocalSiteId


class LocalSiteRateLimit(TypedDict):
    resend_verification_email_interval_seconds: int
    resend_verification_email_max_requests: int
    import_user_settings_interval_seconds: int
    import_user_settings_max_requests: int
    updated_at: NotRequired[str]
    published_at: str
    search_interval_seconds: int
    search_max_requests: int
    comment_interval_seconds: int
    comment_max_requests: int
    image_interval_seconds: int
    image_max_requests: int
    register_interval_seconds: int
    register_max_requests: int
    post_interval_seconds: int
    post_max_requests: int
    message_interval_seconds: int
    message_max_requests: int
    local_site_id: LocalSiteId


class Instance(TypedDict):
    version: NotRequired[str]
    software: NotRequired[str]
    updated_at: NotRequired[str]
    published_at: str
    domain: str
    id: InstanceId


class SiteView(TypedDict):
    instance: Instance
    local_site_rate_limit: LocalSiteRateLimit
    local_site: LocalSite
    site: Site


class Person(TypedDict):
    comment_count: int
    post_count: int
    instance_id: InstanceId
    bot_account: bool
    matrix_user_id: NotRequired[str]
    deleted: bool
    banner: NotRequired[DbUrl]
    last_refreshed_at: str
    local: bool
    bio: NotRequired[str]
    ap_id: DbUrl
    updated_at: NotRequired[str]
    published_at: str
    avatar: NotRequired[DbUrl]
    display_name: NotRequired[str]
    name: str
    id: PersonId


class PersonActions(TypedDict):
    downvotes: NotRequired[int]
    upvotes: NotRequired[int]
    voted_at: NotRequired[str]
    note: NotRequired[str]
    noted_at: NotRequired[str]
    blocked_at: NotRequired[str]


class CommunityActions(TypedDict):
    notifications: NotRequired[CommunityNotificationsMode]
    follow_state: NotRequired[CommunityFollowerState]
    ban_expires_at: NotRequired[str]
    received_ban_at: NotRequired[str]
    became_moderator_at: NotRequired[str]
    blocked_at: NotRequired[str]
    followed_at: NotRequired[str]


class PersonView(TypedDict):
    community_actions: NotRequired[CommunityActions]
    ban_expires_at: NotRequired[str]
    banned: bool
    person_actions: NotRequired[PersonActions]
    is_admin: bool
    person: Person


class Language(TypedDict):
    usage_in_local_comments_percent: int
    usage_in_local_posts_percent: int
    name: str
    code: str
    id: LanguageId


class Tagline(TypedDict):
    updated_at: NotRequired[str]
    published_at: str
    content: str
    id: TaglineId


class PublicOAuthProvider(TypedDict):
    use_pkce: bool
    scopes: str
    client_id: str
    authorization_endpoint: str
    display_name: str
    id: OAuthProviderId


class AdminOAuthProvider(TypedDict):
    username_claim: NotRequired[str]
    use_pkce: bool
    updated_at: NotRequired[str]
    published_at: str
    enabled: bool
    account_linking_enabled: bool
    auto_verify_email: bool
    scopes: str
    client_id: str
    id_claim: str
    userinfo_endpoint: str
    token_endpoint: str
    authorization_endpoint: str
    issuer: str
    display_name: str
    id: OAuthProviderId


class LocalSiteUrlBlocklist(TypedDict):
    updated_at: NotRequired[str]
    published_at: str
    url: str
    id: int


class PluginMetadata(TypedDict):
    description: NotRequired[str]
    url: NotRequired[str]
    name: str


class GetSiteResponse(TypedDict):
    captcha_enabled: bool
    last_application_duration_seconds: NotRequired[int]
    active_plugins: list["PluginMetadata"]
    blocked_urls: list["LocalSiteUrlBlocklist"]
    admin_oauth_providers: list["AdminOAuthProvider"]
    oauth_providers: list["PublicOAuthProvider"]
    tagline: NotRequired[Tagline]
    discussion_languages: list["LanguageId"]
    all_languages: list["Language"]
    version: str
    admins: list["PersonView"]
    site_view: SiteView


class SiteResponse(TypedDict):
    site_view: SiteView


class CreateSite(TypedDict):
    max_invites_per_user_allowed: NotRequired[int]
    image_upload_disabled: NotRequired[bool]
    image_allow_video_uploads: NotRequired[bool]
    image_max_upload_size: NotRequired[int]
    image_max_banner_size: NotRequired[int]
    image_max_avatar_size: NotRequired[int]
    image_max_thumbnail_size: NotRequired[int]
    image_upload_timeout_seconds: NotRequired[int]
    image_proxy_bypass_domains: NotRequired[str]
    image_mode: NotRequired[ImageMode]
    suggested_multi_community_id: NotRequired[MultiCommunityId]
    email_notifications_disabled: NotRequired[bool]
    nsfw_content_disallowed: NotRequired[bool]
    default_comment_downvotes: NotRequired[VoteSettings]
    default_comment_upvotes: NotRequired[VoteSettings]
    default_post_downvotes: NotRequired[VoteSettings]
    default_post_upvotes: NotRequired[VoteSettings]
    federation_signed_fetch: NotRequired[bool]
    reports_email_admins: NotRequired[bool]
    content_warning: NotRequired[str]
    oauth_registration: NotRequired[bool]
    registration_mode: NotRequired[RegistrationMode]
    federation_enabled: NotRequired[bool]
    rate_limit_resend_verification_email_interval_seconds: NotRequired[int]
    rate_limit_resend_verification_email_max_requests: NotRequired[int]
    rate_limit_import_user_settings_interval_seconds: NotRequired[int]
    rate_limit_import_user_settings_max_requests: NotRequired[int]
    rate_limit_search_interval_seconds: NotRequired[int]
    rate_limit_search_max_requests: NotRequired[int]
    rate_limit_comment_interval_seconds: NotRequired[int]
    rate_limit_comment_max_requests: NotRequired[int]
    rate_limit_image_interval_seconds: NotRequired[int]
    rate_limit_image_max_requests: NotRequired[int]
    rate_limit_register_interval_seconds: NotRequired[int]
    rate_limit_register_max_requests: NotRequired[int]
    rate_limit_post_interval_seconds: NotRequired[int]
    rate_limit_post_max_requests: NotRequired[int]
    rate_limit_message_interval_seconds: NotRequired[int]
    rate_limit_message_max_requests: NotRequired[int]
    slur_filter_regex: NotRequired[str]
    discussion_languages: NotRequired[list["LanguageId"]]
    application_email_admins: NotRequired[bool]
    legal_information: NotRequired[str]
    default_comment_sort_type: NotRequired[CommentSortType]
    default_items_per_page: NotRequired[int]
    default_post_time_range_seconds: NotRequired[int]
    default_post_sort_type: NotRequired[PostSortType]
    default_post_listing_mode: NotRequired[PostListingMode]
    default_post_listing_type: NotRequired[ListingType]
    default_theme: NotRequired[str]
    private_instance: NotRequired[bool]
    application_question: NotRequired[str]
    email_verification_required: NotRequired[bool]
    community_creation_admin_only: NotRequired[bool]
    summary: NotRequired[str]
    sidebar: NotRequired[str]
    name: str


class EditSite(TypedDict):
    max_invites_per_user_allowed: NotRequired[int]
    image_upload_disabled: NotRequired[bool]
    image_allow_video_uploads: NotRequired[bool]
    image_max_upload_size: NotRequired[int]
    image_max_banner_size: NotRequired[int]
    image_max_avatar_size: NotRequired[int]
    image_max_thumbnail_size: NotRequired[int]
    image_upload_timeout_seconds: NotRequired[int]
    image_proxy_bypass_domains: NotRequired[str]
    image_mode: NotRequired[ImageMode]
    suggested_multi_community_id: NotRequired[MultiCommunityId]
    email_notifications_disabled: NotRequired[bool]
    nsfw_content_disallowed: NotRequired[bool]
    default_comment_downvotes: NotRequired[VoteSettings]
    default_comment_upvotes: NotRequired[VoteSettings]
    default_post_downvotes: NotRequired[VoteSettings]
    default_post_upvotes: NotRequired[VoteSettings]
    oauth_registration: NotRequired[bool]
    content_warning: NotRequired[str]
    reports_email_admins: NotRequired[bool]
    registration_mode: NotRequired[RegistrationMode]
    blocked_urls: NotRequired[list[str]]
    federation_enabled: NotRequired[bool]
    rate_limit_resend_verification_email_interval_seconds: NotRequired[int]
    rate_limit_resend_verification_email_max_requests: NotRequired[int]
    rate_limit_import_user_settings_interval_seconds: NotRequired[int]
    rate_limit_import_user_settings_max_requests: NotRequired[int]
    rate_limit_search_interval_seconds: NotRequired[int]
    rate_limit_search_max_requests: NotRequired[int]
    rate_limit_comment_interval_seconds: NotRequired[int]
    rate_limit_comment_max_requests: NotRequired[int]
    rate_limit_image_interval_seconds: NotRequired[int]
    rate_limit_image_max_requests: NotRequired[int]
    rate_limit_register_interval_seconds: NotRequired[int]
    rate_limit_register_max_requests: NotRequired[int]
    rate_limit_post_interval_seconds: NotRequired[int]
    rate_limit_post_max_requests: NotRequired[int]
    rate_limit_message_interval_seconds: NotRequired[int]
    rate_limit_message_max_requests: NotRequired[int]
    slur_filter_regex: NotRequired[str]
    discussion_languages: NotRequired[list["LanguageId"]]
    federation_signed_fetch: NotRequired[bool]
    application_email_admins: NotRequired[bool]
    legal_information: NotRequired[str]
    default_comment_sort_type: NotRequired[CommentSortType]
    default_items_per_page: NotRequired[int]
    default_post_time_range_seconds: NotRequired[int]
    default_post_sort_type: NotRequired[PostSortType]
    default_post_listing_mode: NotRequired[PostListingMode]
    default_post_listing_type: NotRequired[ListingType]
    default_theme: NotRequired[str]
    private_instance: NotRequired[bool]
    application_question: NotRequired[str]
    email_verification_required: NotRequired[bool]
    community_creation_admin_only: NotRequired[bool]
    summary: NotRequired[str]
    sidebar: NotRequired[str]
    name: NotRequired[str]


class GenerateTotpSecretResponse(TypedDict):
    totp_secret_url: SensitiveString


class LocalUser(TypedDict):
    low_bandwidth_mode: LowBandwidthMode
    show_media: bool
    invited_by_local_user_id: NotRequired[LocalUserId]
    default_items_per_page: int
    show_person_votes: bool
    show_upvote_percentage: bool
    show_downvotes: VoteShow
    show_upvotes: bool
    show_score: bool
    default_post_time_range_seconds: NotRequired[int]
    hide_posts_with_media: bool
    auto_mark_fetched_posts_as_read: bool
    default_comment_sort_type: CommentSortType
    private_messages_enabled: bool
    last_donation_notification_at: str
    collapse_bot_comments: bool
    animated_images_enabled: bool
    totp_2fa_enabled: bool
    post_listing_mode: PostListingMode
    admin: bool
    infinite_scroll_enabled: bool
    blur_nsfw: bool
    open_links_in_new_tab: bool
    accepted_application: bool
    email_verified: bool
    show_read_posts: bool
    show_bot_accounts: bool
    send_notifications_to_email: bool
    show_avatars: bool
    interface_language: str
    default_listing_type: ListingType
    default_post_sort_type: PostSortType
    theme: str
    show_nsfw: bool
    email: NotRequired[SensitiveString]
    person_id: PersonId
    id: LocalUserId


class LocalUserView(TypedDict):
    ban_expires_at: NotRequired[str]
    banned: bool
    person: Person
    local_user: LocalUser


class Community(TypedDict):
    comment_downvotes: VoteSettings
    comment_upvotes: VoteSettings
    post_downvotes: VoteSettings
    post_upvotes: VoteSettings
    local_removed: bool
    unresolved_report_count: int
    report_count: int
    subscribers_local: int
    users_active_half_year: int
    users_active_month: int
    users_active_week: int
    users_active_day: int
    comments: int
    posts: int
    subscribers: int
    summary: NotRequired[str]
    visibility: CommunityVisibility
    instance_id: InstanceId
    posting_restricted_to_mods: bool
    banner: NotRequired[DbUrl]
    icon: NotRequired[DbUrl]
    last_refreshed_at: str
    local: bool
    ap_id: DbUrl
    nsfw: bool
    deleted: bool
    updated_at: NotRequired[str]
    published_at: str
    removed: bool
    sidebar: NotRequired[str]
    title: NotRequired[str]
    name: str
    id: CommunityId


class CommunityFollowerView(TypedDict):
    follower: Person
    community: Community


class CommunityModeratorView(TypedDict):
    moderator: Person
    community: Community


class MultiCommunity(TypedDict):
    sidebar: NotRequired[str]
    communities: int
    subscribers_local: int
    subscribers: int
    updated_at: NotRequired[str]
    published_at: str
    last_refreshed_at: str
    ap_id: DbUrl
    deleted: bool
    local: bool
    summary: NotRequired[str]
    title: NotRequired[str]
    name: str
    instance_id: InstanceId
    creator_id: PersonId
    id: MultiCommunityId


class MultiCommunityView(TypedDict):
    owner: Person
    follow_state: NotRequired[CommunityFollowerState]
    multi: MultiCommunity


class MyUserInfo(TypedDict):
    my_feed_token: SensitiveString
    discussion_languages: list["LanguageId"]
    keyword_blocks: list[str]
    person_blocks: list["Person"]
    instance_persons_blocks: list["Instance"]
    instance_communities_blocks: list["Instance"]
    community_blocks: list["Community"]
    multi_community_follows: list["MultiCommunityView"]
    moderates: list["CommunityModeratorView"]
    follows: list["CommunityFollowerView"]
    local_user_view: LocalUserView


class SuccessResponse(TypedDict):
    success: bool


class UserSettingsBackup(TypedDict):
    discussion_languages: list[str]
    blocking_keywords: list[str]
    blocked_instances_persons: list[str]
    blocked_instances_communities: list[str]
    blocked_users: list[str]
    blocked_communities: list[str]
    saved_comments: list[str]
    saved_posts: list[str]
    followed_communities: list[str]
    settings: NotRequired[LocalUser]
    bot_account: NotRequired[bool]
    matrix_id: NotRequired[str]
    banner: NotRequired[str]
    avatar: NotRequired[str]
    bio: NotRequired[str]
    display_name: NotRequired[str]


class LoginToken(TypedDict):
    user_agent: NotRequired[str]
    ip: NotRequired[str]
    published_at: str
    user_id: LocalUserId


class ListLoginsResponse(TypedDict):
    logins: list["LoginToken"]


class LocalImage(TypedDict):
    thumbnail_for_post_id: NotRequired[PostId]
    person_id: NotRequired[PersonId]
    published_at: str
    pictrs_alias: str


class Post(TypedDict):
    embed_video_height: NotRequired[int]
    embed_video_width: NotRequired[int]
    federation_pending: bool
    unresolved_report_count: int
    report_count: int
    downvotes: int
    upvotes: int
    score: int
    comments: int
    newest_comment_time_at: NotRequired[str]
    scheduled_publish_time_at: NotRequired[str]
    alt_text: NotRequired[str]
    url_content_type: NotRequired[str]
    featured_local: bool
    featured_community: bool
    language_id: LanguageId
    embed_video_url: NotRequired[DbUrl]
    local: bool
    ap_id: DbUrl
    thumbnail_url: NotRequired[DbUrl]
    embed_description: NotRequired[str]
    embed_title: NotRequired[str]
    nsfw: bool
    deleted: bool
    updated_at: NotRequired[str]
    published_at: str
    locked: bool
    removed: bool
    community_id: CommunityId
    creator_id: PersonId
    body: NotRequired[str]
    url: NotRequired[DbUrl]
    name: str
    id: PostId


class LocalImageView(TypedDict):
    post: NotRequired[Post]
    person: Person
    local_image: LocalImage


class PagedResponse_LocalImageView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["LocalImageView"]


class ListMediaI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]


class DeleteImageParamsI(TypedDict):
    filename: str


class EditTotpResponse(TypedDict):
    enabled: bool


class EditTotp(TypedDict):
    enabled: bool
    totp_token: str
    old_password: SensitiveString


class Modlog(TypedDict):
    child_count: int
    bulk_action_parent_id: NotRequired[ModlogId]
    published_at: str
    expires_at: NotRequired[str]
    reason: NotRequired[str]
    is_revert: bool
    kind: ModlogKind
    id: ModlogId


class Comment(TypedDict):
    locked: bool
    federation_pending: bool
    unresolved_report_count: int
    report_count: int
    child_count: int
    downvotes: int
    upvotes: int
    score: int
    language_id: LanguageId
    distinguished: bool
    path: str
    local: bool
    ap_id: DbUrl
    deleted: bool
    updated_at: NotRequired[str]
    published_at: str
    removed: bool
    content: str
    post_id: PostId
    creator_id: PersonId
    id: CommentId


class ModlogView(TypedDict):
    target_comment: NotRequired[Comment]
    target_post: NotRequired[Post]
    target_community: NotRequired[Community]
    target_instance: NotRequired[Instance]
    target_person: NotRequired[Person]
    moderator: NotRequired[Person]
    modlog: Modlog


class PagedResponse_ModlogView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["ModlogView"]


class GetModlogI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    bulk_action_parent_id: NotRequired[ModlogId]
    show_bulk: NotRequired[bool]
    comment_id: NotRequired[CommentId]
    post_id: NotRequired[PostId]
    other_person_id: NotRequired[PersonId]
    listing_type: NotRequired[ListingType]
    type_: NotRequired[ModlogKindFilter]
    community_id: NotRequired[CommunityId]
    mod_person_id: NotRequired[PersonId]


class ImageDetails(TypedDict):
    blurhash: NotRequired[str]
    content_type: str
    height: int
    width: int
    link: DbUrl


class PostActions(TypedDict):
    notifications: NotRequired[PostNotificationsMode]
    vote_is_upvote: NotRequired[bool]
    read_comments_amount: NotRequired[int]
    hidden_at: NotRequired[str]
    voted_at: NotRequired[str]
    saved_at: NotRequired[str]
    read_comments_at: NotRequired[str]
    read_at: NotRequired[str]


class CommunityTag(TypedDict):
    color: TagColor
    deleted: bool
    updated_at: NotRequired[str]
    published_at: str
    community_id: CommunityId
    summary: NotRequired[str]
    display_name: NotRequired[str]
    name: str
    ap_id: DbUrl
    id: CommunityTagId


class PostView(TypedDict):
    creator_community_ban_expires_at: NotRequired[str]
    creator_banned_from_community: bool
    creator_is_moderator: bool
    creator_ban_expires_at: NotRequired[str]
    creator_banned: bool
    can_mod: bool
    tags: CommunityTagsView
    creator_is_admin: bool
    post_actions: NotRequired[PostActions]
    person_actions: NotRequired[PersonActions]
    community_actions: NotRequired[CommunityActions]
    image_details: NotRequired[ImageDetails]
    community: Community
    creator: Person
    post: Post


class CommentActions(TypedDict):
    vote_is_upvote: NotRequired[bool]
    saved_at: NotRequired[str]
    voted_at: NotRequired[str]


class CommentView(TypedDict):
    creator_community_ban_expires_at: NotRequired[str]
    creator_banned_from_community: bool
    creator_is_moderator: bool
    creator_ban_expires_at: NotRequired[str]
    creator_banned: bool
    can_mod: bool
    tags: CommunityTagsView
    creator_is_admin: bool
    person_actions: NotRequired[PersonActions]
    comment_actions: NotRequired[CommentActions]
    community_actions: NotRequired[CommunityActions]
    community: Community
    post: Post
    creator: Person
    comment: Comment


class CommunityView(TypedDict):
    tags: CommunityTagsView
    can_mod: bool
    community_actions: NotRequired[CommunityActions]
    community: Community


class SearchResponse(TypedDict):
    next_page: NotRequired[PaginationCursor]
    prev_page: NotRequired[PaginationCursor]
    multi_communities: list["MultiCommunityView"]
    persons: list["PersonView"]
    communities: list["CommunityView"]
    posts: list["PostView"]
    comments: list["CommentView"]
    resolve: NotRequired[ResolveObjectView]


class SearchI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    show_nsfw: NotRequired[bool]
    post_url_only: NotRequired[bool]
    title_only: NotRequired[bool]
    listing_type: NotRequired[ListingType]
    time_range_seconds: NotRequired[int]
    type_: NotRequired[SearchType]
    creator_username: NotRequired[str]
    creator_id: NotRequired[PersonId]
    community_name: NotRequired[str]
    community_id: NotRequired[CommunityId]
    search_term: str


class ResolveObjectI(TypedDict):
    q: str


class CommunityResponse(TypedDict):
    discussion_languages: list["LanguageId"]
    community_view: CommunityView


class CreateCommunity(TypedDict):
    comment_downvotes: NotRequired[VoteSettings]
    comment_upvotes: NotRequired[VoteSettings]
    post_downvotes: NotRequired[VoteSettings]
    post_upvotes: NotRequired[VoteSettings]
    visibility: NotRequired[CommunityVisibility]
    discussion_languages: NotRequired[list["LanguageId"]]
    posting_restricted_to_mods: NotRequired[bool]
    nsfw: NotRequired[bool]
    summary: NotRequired[str]
    sidebar: NotRequired[str]
    title: NotRequired[str]
    name: str


class GetCommunityResponse(TypedDict):
    discussion_languages: list["LanguageId"]
    moderators: list["CommunityModeratorView"]
    site: NotRequired[Site]
    community_view: CommunityView


class GetCommunityI(TypedDict):
    name: NotRequired[str]
    id: NotRequired[CommunityId]


class EditCommunity(TypedDict):
    comment_downvotes: NotRequired[VoteSettings]
    comment_upvotes: NotRequired[VoteSettings]
    post_downvotes: NotRequired[VoteSettings]
    post_upvotes: NotRequired[VoteSettings]
    visibility: NotRequired[CommunityVisibility]
    discussion_languages: NotRequired[list["LanguageId"]]
    posting_restricted_to_mods: NotRequired[bool]
    nsfw: NotRequired[bool]
    summary: NotRequired[str]
    sidebar: NotRequired[str]
    title: NotRequired[str]
    community_id: CommunityId


class PagedResponse_CommunityView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["CommunityView"]


class ListCommunitiesI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    search_title_only: NotRequired[bool]
    search_term: NotRequired[str]
    multi_community_id: NotRequired[MultiCommunityId]
    show_nsfw: NotRequired[bool]
    time_range_seconds: NotRequired[int]
    sort: NotRequired[CommunitySortType]
    type_: NotRequired[ListingType]


class FollowCommunity(TypedDict):
    follow: bool
    community_id: CommunityId


class UnreadCountsResponse(TypedDict):
    registration_application_count: NotRequired[int]
    pending_follow_count: NotRequired[int]
    report_count: NotRequired[int]
    notification_count: int


class PendingFollowerView(TypedDict):
    follow_state: NotRequired[CommunityFollowerState]
    is_new_instance: bool
    community: Community
    person: Person


class PagedResponse_PendingFollowerView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["PendingFollowerView"]


class ListCommunityPendingFollowsI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    all_communities: NotRequired[bool]
    unread_only: NotRequired[bool]


class ApproveCommunityPendingFollower(TypedDict):
    approve: bool
    follower_id: PersonId
    community_id: CommunityId


class BlockCommunity(TypedDict):
    block: bool
    community_id: CommunityId


class DeleteCommunity(TypedDict):
    deleted: bool
    community_id: CommunityId


class RemoveCommunity(TypedDict):
    reason: str
    removed: bool
    community_id: CommunityId


class TransferCommunity(TypedDict):
    person_id: PersonId
    community_id: CommunityId


class PersonResponse(TypedDict):
    person_view: PersonView


class BanFromCommunity(TypedDict):
    expires_at: NotRequired[int]
    reason: str
    remove_or_restore_data: NotRequired[bool]
    ban: bool
    person_id: PersonId
    community_id: CommunityId


class AddModToCommunityResponse(TypedDict):
    moderators: list["CommunityModeratorView"]


class AddModToCommunity(TypedDict):
    added: bool
    person_id: PersonId
    community_id: CommunityId


class GetRandomCommunityI(TypedDict):
    show_nsfw: NotRequired[bool]
    type_: NotRequired[ListingType]


class CommunityReport(TypedDict):
    conclusion: NotRequired[str]
    updated_at: NotRequired[str]
    published_at: str
    resolver_id: NotRequired[PersonId]
    resolved: bool
    reason: str
    original_community_banner: NotRequired[str]
    original_community_icon: NotRequired[str]
    original_community_sidebar: NotRequired[str]
    original_community_summary: NotRequired[str]
    original_community_title: NotRequired[str]
    original_community_name: str
    community_id: CommunityId
    creator_id: PersonId
    id: CommunityReportId


class CommunityReportView(TypedDict):
    creator_community_ban_expires_at: NotRequired[str]
    creator_banned_from_community: bool
    creator_ban_expires_at: NotRequired[str]
    creator_banned: bool
    creator_is_moderator: bool
    creator_is_admin: bool
    resolver: NotRequired[Person]
    creator: Person
    community: Community
    community_report: CommunityReport


class CommunityReportResponse(TypedDict):
    community_report_view: CommunityReportView


class CreateCommunityReport(TypedDict):
    reason: str
    community_id: CommunityId


class ResolveCommunityReport(TypedDict):
    conclusion: NotRequired[str]
    resolved: bool
    report_id: CommunityReportId


class PostResponse(TypedDict):
    post_view: PostView


class CreatePost(TypedDict):
    scheduled_publish_time_at: NotRequired[int]
    tags: NotRequired[list["CommunityTagId"]]
    custom_thumbnail: NotRequired[str]
    language_id: NotRequired[LanguageId]
    nsfw: NotRequired[bool]
    honeypot: NotRequired[str]
    alt_text: NotRequired[str]
    body: NotRequired[str]
    url: NotRequired[str]
    community_id: CommunityId
    name: str


class GetPostResponse(TypedDict):
    moderators: list["CommunityModeratorView"]
    cross_posts: list["PostView"]
    community_view: CommunityView
    post_view: PostView


class GetPostI(TypedDict):
    comment_id: NotRequired[CommentId]
    id: NotRequired[PostId]


class EditPost(TypedDict):
    tags: NotRequired[list["CommunityTagId"]]
    scheduled_publish_time_at: NotRequired[int]
    custom_thumbnail: NotRequired[str]
    language_id: NotRequired[LanguageId]
    nsfw: NotRequired[bool]
    alt_text: NotRequired[str]
    body: NotRequired[str]
    url: NotRequired[str]
    name: NotRequired[str]
    post_id: PostId


class ModEditPost(TypedDict):
    tags: NotRequired[list["CommunityTagId"]]
    nsfw: NotRequired[bool]
    post_id: PostId


class CreatePostWarning(TypedDict):
    reason: str
    post_id: PostId


class DeletePost(TypedDict):
    deleted: bool
    post_id: PostId


class RemovePost(TypedDict):
    remove_children: NotRequired[bool]
    reason: str
    removed: bool
    post_id: PostId


class MarkPostAsRead(TypedDict):
    read: bool
    post_id: PostId


class MarkManyPostsAsRead(TypedDict):
    read: bool
    post_ids: list["PostId"]


class HidePost(TypedDict):
    hide: bool
    post_id: PostId


class LockPost(TypedDict):
    reason: str
    locked: bool
    post_id: PostId


class FeaturePost(TypedDict):
    feature_type: PostFeatureType
    featured: bool
    post_id: PostId


class PagedResponse_PostView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["PostView"]


class GetPostsI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    tag_id: NotRequired[CommunityTagId]
    search_url_only: NotRequired[bool]
    search_title_only: NotRequired[bool]
    search_term: NotRequired[str]
    no_comments_only: NotRequired[bool]
    mark_as_read: NotRequired[bool]
    hide_posts_with_media: NotRequired[bool]
    show_nsfw: NotRequired[bool]
    show_read: NotRequired[bool]
    show_hidden: NotRequired[bool]
    multi_community_name: NotRequired[str]
    multi_community_id: NotRequired[MultiCommunityId]
    creator_username: NotRequired[str]
    creator_id: NotRequired[PersonId]
    community_name: NotRequired[str]
    community_id: NotRequired[CommunityId]
    time_range_seconds: NotRequired[int]
    sort: NotRequired[PostSortType]
    type_: NotRequired[ListingType]


class CreatePostLike(TypedDict):
    is_upvote: NotRequired[bool]
    post_id: PostId


class VoteView(TypedDict):
    is_upvote: bool
    creator_banned_from_community: bool
    creator_banned: bool
    creator: Person


class PagedResponse_VoteView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["VoteView"]


class ListPostLikesI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    post_id: PostId


class SavePost(TypedDict):
    save: bool
    post_id: PostId


class PostReport(TypedDict):
    conclusion: NotRequired[str]
    violates_instance_rules: bool
    updated_at: NotRequired[str]
    published_at: str
    resolver_id: NotRequired[PersonId]
    resolved: bool
    reason: str
    original_post_body: NotRequired[str]
    original_post_url: NotRequired[DbUrl]
    original_post_name: str
    post_id: PostId
    creator_id: PersonId
    id: PostReportId


class PostReportView(TypedDict):
    tags: CommunityTagsView
    creator_community_ban_expires_at: NotRequired[str]
    creator_banned_from_community: bool
    creator_ban_expires_at: NotRequired[str]
    creator_banned: bool
    creator_is_moderator: bool
    creator_is_admin: bool
    resolver: NotRequired[Person]
    person_actions: NotRequired[PersonActions]
    post_actions: NotRequired[PostActions]
    community_actions: NotRequired[CommunityActions]
    post_creator: Person
    creator: Person
    community: Community
    post: Post
    post_report: PostReport


class PostReportResponse(TypedDict):
    post_report_view: PostReportView


class CreatePostReport(TypedDict):
    violates_instance_rules: NotRequired[bool]
    reason: str
    post_id: PostId


class ResolvePostReport(TypedDict):
    conclusion: NotRequired[str]
    resolved: bool
    report_id: PostReportId


class LinkMetadata(TypedDict):
    video_height: NotRequired[int]
    video_width: NotRequired[int]
    embed_video_url: NotRequired[DbUrl]
    image_height: NotRequired[int]
    image_width: NotRequired[int]
    image: NotRequired[DbUrl]
    description: NotRequired[str]
    title: NotRequired[str]
    content_type: NotRequired[str]


class GetSiteMetadataResponse(TypedDict):
    metadata: LinkMetadata


class GetSiteMetadataI(TypedDict):
    url: str


class CommentResponse(TypedDict):
    comment_view: CommentView


class CreateComment(TypedDict):
    language_id: NotRequired[LanguageId]
    parent_id: NotRequired[CommentId]
    post_id: PostId
    content: str


class EditComment(TypedDict):
    language_id: NotRequired[LanguageId]
    content: NotRequired[str]
    comment_id: CommentId


class DeleteComment(TypedDict):
    deleted: bool
    comment_id: CommentId


class RemoveComment(TypedDict):
    remove_children: NotRequired[bool]
    reason: str
    removed: bool
    comment_id: CommentId


class LockComment(TypedDict):
    reason: str
    locked: bool
    comment_id: CommentId


class CreateCommentLike(TypedDict):
    is_upvote: NotRequired[bool]
    comment_id: CommentId


class ListCommentLikesI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    comment_id: CommentId


class SaveComment(TypedDict):
    save: bool
    comment_id: CommentId


class DistinguishComment(TypedDict):
    distinguished: bool
    comment_id: CommentId


class PagedResponse_CommentView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["CommentView"]


class GetCommentsI(TypedDict):
    search_term: NotRequired[str]
    parent_id: NotRequired[CommentId]
    post_id: NotRequired[PostId]
    creator_username: NotRequired[str]
    creator_id: NotRequired[PersonId]
    community_name: NotRequired[str]
    community_id: NotRequired[CommunityId]
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    max_depth: NotRequired[int]
    time_range_seconds: NotRequired[int]
    sort: NotRequired[CommentSortType]
    type_: NotRequired[ListingType]


class CommentSlimView(TypedDict):
    creator_banned_from_community: bool
    creator_is_moderator: bool
    creator_banned: bool
    can_mod: bool
    creator_is_admin: bool
    person_actions: NotRequired[PersonActions]
    comment_actions: NotRequired[CommentActions]
    creator: Person
    comment: Comment


class PagedResponse_CommentSlimView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["CommentSlimView"]


class GetCommentI(TypedDict):
    id: CommentId


class CreateCommentWarning(TypedDict):
    reason: str
    comment_id: CommentId


class CommentReport(TypedDict):
    conclusion: NotRequired[str]
    violates_instance_rules: bool
    updated_at: NotRequired[str]
    published_at: str
    resolver_id: NotRequired[PersonId]
    resolved: bool
    reason: str
    original_comment_text: str
    comment_id: CommentId
    creator_id: PersonId
    id: CommentReportId


class CommentReportView(TypedDict):
    tags: CommunityTagsView
    creator_community_ban_expires_at: NotRequired[str]
    creator_banned_from_community: bool
    creator_ban_expires_at: NotRequired[str]
    creator_banned: bool
    creator_is_moderator: bool
    creator_is_admin: bool
    community_actions: NotRequired[CommunityActions]
    person_actions: NotRequired[PersonActions]
    resolver: NotRequired[Person]
    comment_actions: NotRequired[CommentActions]
    comment_creator: Person
    creator: Person
    community: Community
    post: Post
    comment: Comment
    comment_report: CommentReport


class CommentReportResponse(TypedDict):
    comment_report_view: CommentReportView


class CreateCommentReport(TypedDict):
    violates_instance_rules: NotRequired[bool]
    reason: str
    comment_id: CommentId


class ResolveCommentReport(TypedDict):
    conclusion: NotRequired[str]
    resolved: bool
    report_id: CommentReportId


class PrivateMessage(TypedDict):
    deleted_by_recipient: bool
    removed: bool
    local: bool
    ap_id: DbUrl
    updated_at: NotRequired[str]
    published_at: str
    deleted: bool
    content: str
    recipient_id: PersonId
    creator_id: PersonId
    id: PrivateMessageId


class PrivateMessageView(TypedDict):
    recipient: Person
    creator: Person
    private_message: PrivateMessage


class PrivateMessageResponse(TypedDict):
    private_message_view: PrivateMessageView


class CreatePrivateMessage(TypedDict):
    recipient_id: PersonId
    content: str


class EditPrivateMessage(TypedDict):
    content: str
    private_message_id: PrivateMessageId


class DeletePrivateMessage(TypedDict):
    deleted: bool
    private_message_id: PrivateMessageId


class PrivateMessageReport(TypedDict):
    conclusion: NotRequired[str]
    updated_at: NotRequired[str]
    published_at: str
    resolver_id: NotRequired[PersonId]
    resolved: bool
    reason: str
    original_pm_text: str
    private_message_id: PrivateMessageId
    creator_id: PersonId
    id: PrivateMessageReportId


class PrivateMessageReportView(TypedDict):
    creator_ban_expires_at: NotRequired[str]
    creator_banned: bool
    creator_is_admin: bool
    resolver: NotRequired[Person]
    private_message_creator: Person
    creator: Person
    private_message: PrivateMessage
    private_message_report: PrivateMessageReport


class PrivateMessageReportResponse(TypedDict):
    private_message_report_view: PrivateMessageReportView


class CreatePrivateMessageReport(TypedDict):
    reason: str
    private_message_id: PrivateMessageId


class ResolvePrivateMessageReport(TypedDict):
    conclusion: NotRequired[str]
    resolved: bool
    report_id: PrivateMessageReportId


class LoginResponse(TypedDict):
    verify_email_sent: bool
    registration_created: bool
    jwt: NotRequired[SensitiveString]


class Register(TypedDict):
    token: NotRequired[str]
    stay_logged_in: NotRequired[bool]
    answer: NotRequired[str]
    honeypot: NotRequired[str]
    captcha_answer: NotRequired[str]
    captcha_uuid: NotRequired[str]
    email: NotRequired[SensitiveString]
    show_nsfw: NotRequired[bool]
    password_verify: SensitiveString
    password: SensitiveString
    username: str


class Login(TypedDict):
    stay_logged_in: NotRequired[bool]
    totp_2fa_token: NotRequired[str]
    password: SensitiveString
    username_or_email: SensitiveString


class GetPersonDetailsResponse(TypedDict):
    multi_communities_created: list["MultiCommunityView"]
    moderates: list["CommunityModeratorView"]
    site: NotRequired[Site]
    person_view: PersonView


class GetPersonDetailsI(TypedDict):
    username: NotRequired[str]
    person_id: NotRequired[PersonId]


class PagedResponse_PostCommentCombinedView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["PostCommentCombinedView"]


class ListPersonContentI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    community_name: NotRequired[str]
    community_id: NotRequired[CommunityId]
    username: NotRequired[str]
    person_id: NotRequired[PersonId]
    type_: NotRequired[PersonContentType]


class NotePerson(TypedDict):
    note: str
    person_id: PersonId


class PagedResponse_PersonView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["PersonView"]


class ListPersonsI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    community_id: NotRequired[CommunityId]
    search_title_only: NotRequired[bool]
    search_term: NotRequired[str]
    sort: NotRequired[PersonSortType]
    type_: NotRequired[PersonListingType]


class BanPerson(TypedDict):
    expires_at: NotRequired[int]
    reason: str
    remove_or_restore_data: NotRequired[bool]
    ban: bool
    person_id: PersonId


class PagedResponse_LocalUserView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["LocalUserView"]


class AdminListUsersI(TypedDict):
    limit: NotRequired[int]
    sort: NotRequired[LocalUserSortType]
    page_cursor: NotRequired[PaginationCursor]
    banned_only: NotRequired[bool]


class BlockPerson(TypedDict):
    block: bool
    person_id: PersonId


class CaptchaResponse(TypedDict):
    uuid: str
    wav: str
    png: str


class GetCaptchaResponse(TypedDict):
    ok: NotRequired[CaptchaResponse]


class DeleteAccount(TypedDict):
    delete_content: bool
    totp_2fa_token: NotRequired[str]
    password: SensitiveString


class ResetPassword(TypedDict):
    email: SensitiveString


class ChangePasswordAfterReset(TypedDict):
    password_verify: SensitiveString
    password: SensitiveString
    token: SensitiveString


class MarkNotificationAsRead(TypedDict):
    read: bool
    notification_id: NotificationId


class SaveUserSettings(TypedDict):
    show_person_votes: NotRequired[bool]
    hide_posts_with_media: NotRequired[bool]
    auto_mark_fetched_posts_as_read: NotRequired[bool]
    show_upvote_percentage: NotRequired[bool]
    show_downvotes: NotRequired[VoteShow]
    show_upvotes: NotRequired[bool]
    show_score: NotRequired[bool]
    collapse_bot_comments: NotRequired[bool]
    private_messages_enabled: NotRequired[bool]
    animated_images_enabled: NotRequired[bool]
    infinite_scroll_enabled: NotRequired[bool]
    open_links_in_new_tab: NotRequired[bool]
    blocking_keywords: NotRequired[list[str]]
    discussion_languages: NotRequired[list["LanguageId"]]
    show_read_posts: NotRequired[bool]
    show_bot_accounts: NotRequired[bool]
    bot_account: NotRequired[bool]
    send_notifications_to_email: NotRequired[bool]
    low_bandwidth_mode: NotRequired[LowBandwidthMode]
    show_media: NotRequired[bool]
    show_avatars: NotRequired[bool]
    matrix_user_id: NotRequired[str]
    bio: NotRequired[str]
    display_name: NotRequired[str]
    interface_language: NotRequired[str]
    default_comment_sort_type: NotRequired[CommentSortType]
    default_items_per_page: NotRequired[int]
    default_post_time_range_seconds: NotRequired[int]
    default_post_sort_type: NotRequired[PostSortType]
    post_listing_mode: NotRequired[PostListingMode]
    default_listing_type: NotRequired[ListingType]
    theme: NotRequired[str]
    blur_nsfw: NotRequired[bool]
    show_nsfw: NotRequired[bool]


class ChangePassword(TypedDict):
    stay_logged_in: NotRequired[bool]
    totp_2fa_token: NotRequired[str]
    new_password_verify: SensitiveString
    new_password: SensitiveString
    old_password: SensitiveString


class ChangeEmail(TypedDict):
    totp_2fa_token: NotRequired[str]
    email: SensitiveString
    old_password: SensitiveString


class Notification(TypedDict):
    creator_id: PersonId
    modlog_id: NotRequired[ModlogId]
    private_message_id: NotRequired[PrivateMessageId]
    post_id: NotRequired[PostId]
    kind: NotificationType
    published_at: str
    read: bool
    comment_id: NotRequired[CommentId]
    recipient_id: PersonId
    id: NotificationId


class NotificationView(TypedDict):
    data: NotificationData
    notification: Notification


class PagedResponse_NotificationView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["NotificationView"]


class ListNotificationsI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    creator_id: NotRequired[PersonId]
    unread_only: NotRequired[bool]
    type_: NotRequired[NotificationTypeFilter]


class VerifyEmail(TypedDict):
    token: str


class ResendVerificationEmail(TypedDict):
    email: SensitiveString


class ListPersonSavedI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    search_term: NotRequired[str]
    type_: NotRequired[PersonContentType]


class ListPersonReadI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]


class ListPersonHiddenI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]


class ListPersonLikedI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    like_type: NotRequired[LikeType]
    type_: NotRequired[PersonContentType]


class AddAdminResponse(TypedDict):
    admins: list["PersonView"]


class AddAdmin(TypedDict):
    added: bool
    person_id: PersonId


class RegistrationApplication(TypedDict):
    updated_at: NotRequired[str]
    published_at: str
    deny_reason: NotRequired[str]
    admin_id: NotRequired[PersonId]
    answer: str
    local_user_id: LocalUserId
    id: RegistrationApplicationId


class RegistrationApplicationView(TypedDict):
    admin: NotRequired[Person]
    creator: Person
    creator_local_user: LocalUser
    registration_application: RegistrationApplication


class PagedResponse_RegistrationApplicationView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["RegistrationApplicationView"]


class ListRegistrationApplicationsI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    unread_only: NotRequired[bool]


class RegistrationApplicationResponse(TypedDict):
    registration_application: RegistrationApplicationView


class ApproveRegistrationApplication(TypedDict):
    deny_reason: NotRequired[str]
    approve: bool
    id: RegistrationApplicationId


class GetRegistrationApplicationI(TypedDict):
    person_id: PersonId


class PurgePerson(TypedDict):
    reason: str
    person_id: PersonId


class PurgeCommunity(TypedDict):
    reason: str
    community_id: CommunityId


class PurgePost(TypedDict):
    reason: str
    post_id: PostId


class PurgeComment(TypedDict):
    reason: str
    comment_id: CommentId


class CustomEmoji(TypedDict):
    updated_at: NotRequired[str]
    published_at: str
    category: str
    alt_text: str
    image_url: DbUrl
    shortcode: str
    id: CustomEmojiId


class CustomEmojiKeyword(TypedDict):
    keyword: str
    custom_emoji_id: CustomEmojiId


class CustomEmojiView(TypedDict):
    keywords: list["CustomEmojiKeyword"]
    custom_emoji: CustomEmoji


class CustomEmojiResponse(TypedDict):
    custom_emoji: CustomEmojiView


class CreateCustomEmoji(TypedDict):
    keywords: list[str]
    alt_text: str
    image_url: DbUrl
    shortcode: str
    category: str


class EditCustomEmoji(TypedDict):
    keywords: NotRequired[list[str]]
    alt_text: NotRequired[str]
    image_url: NotRequired[DbUrl]
    shortcode: NotRequired[str]
    category: NotRequired[str]
    id: CustomEmojiId


class DeleteCustomEmoji(TypedDict):
    id: CustomEmojiId


class ListCustomEmojisResponse(TypedDict):
    custom_emojis: list["CustomEmojiView"]


class ListCustomEmojisI(TypedDict):
    category: NotRequired[str]


class TaglineResponse(TypedDict):
    tagline: Tagline


class CreateTagline(TypedDict):
    content: str


class EditTagline(TypedDict):
    content: str
    id: TaglineId


class DeleteTagline(TypedDict):
    id: TaglineId


class PagedResponse_Tagline_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["Tagline"]


class ListTaglinesI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]


class CreateCommunityTag(TypedDict):
    color: NotRequired[TagColor]
    summary: NotRequired[str]
    display_name: NotRequired[str]
    name: str
    community_id: CommunityId


class EditCommunityTag(TypedDict):
    color: NotRequired[TagColor]
    summary: NotRequired[str]
    display_name: NotRequired[str]
    tag_id: CommunityTagId


class DeleteCommunityTag(TypedDict):
    delete: bool
    tag_id: CommunityTagId


class CreateOAuthProvider(TypedDict):
    username_claim: NotRequired[str]
    enabled: NotRequired[bool]
    use_pkce: NotRequired[bool]
    account_linking_enabled: NotRequired[bool]
    auto_verify_email: NotRequired[bool]
    scopes: str
    client_secret: str
    client_id: str
    id_claim: str
    userinfo_endpoint: str
    token_endpoint: str
    authorization_endpoint: str
    issuer: str
    display_name: str


class EditOAuthProvider(TypedDict):
    username_claim: NotRequired[str]
    enabled: NotRequired[bool]
    use_pkce: NotRequired[bool]
    account_linking_enabled: NotRequired[bool]
    auto_verify_email: NotRequired[bool]
    scopes: NotRequired[str]
    client_secret: NotRequired[str]
    id_claim: NotRequired[str]
    userinfo_endpoint: NotRequired[str]
    token_endpoint: NotRequired[str]
    authorization_endpoint: NotRequired[str]
    display_name: NotRequired[str]
    id: OAuthProviderId


class DeleteOAuthProvider(TypedDict):
    id: OAuthProviderId


class AuthenticateWithOauth(TypedDict):
    stay_logged_in: NotRequired[bool]
    totp_2fa_token: NotRequired[str]
    pkce_code_verifier: NotRequired[str]
    answer: NotRequired[str]
    username: NotRequired[str]
    show_nsfw: NotRequired[bool]
    redirect_uri: str
    oauth_provider_id: OAuthProviderId
    code: str


class FederationQueueState(TypedDict):
    last_retry_at: NotRequired[str]
    fail_count: int
    last_successful_published_time_at: NotRequired[str]
    last_successful_id: NotRequired[ActivityId]
    instance_id: InstanceId


class FederationBlockList(TypedDict):
    expires_at: NotRequired[str]
    updated_at: NotRequired[str]
    published_at: str


class FederationAllowList(TypedDict):
    updated_at: NotRequired[str]
    published_at: str


class FederatedInstanceView(TypedDict):
    allowed: NotRequired[FederationAllowList]
    blocked: NotRequired[FederationBlockList]
    queue_state: NotRequired[FederationQueueState]
    site: NotRequired[Site]
    instance: Instance


class PagedResponse_FederatedInstanceView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["FederatedInstanceView"]


class GetFederatedInstancesI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    kind: GetFederatedInstancesKind
    domain_filter: NotRequired[str]


class PagedResponse_ReportCombinedView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["ReportCombinedView"]


class ListReportsI(TypedDict):
    my_reports_only: NotRequired[bool]
    show_community_rule_violations: NotRequired[bool]
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    sort: NotRequired[ReportSortType]
    community_id: NotRequired[CommunityId]
    post_id: NotRequired[PostId]
    type_: NotRequired[ReportType]
    unresolved_only: NotRequired[bool]


class UserBlockInstanceCommunitiesParams(TypedDict):
    block: bool
    instance_id: InstanceId


class UserBlockInstancePersonsParams(TypedDict):
    block: bool
    instance_id: InstanceId


class AdminBlockInstanceParams(TypedDict):
    expires_at: NotRequired[int]
    reason: str
    block: bool
    instance: str


class AdminAllowInstanceParams(TypedDict):
    reason: str
    allow: bool
    instance: str


class UploadImageResponse(TypedDict):
    filename: str
    image_url: str


class CommunityIdQueryI(TypedDict):
    id: CommunityId


class CommunityIdQuery(TypedDict):
    id: CommunityId


class MultiCommunityResponse(TypedDict):
    multi_community_view: MultiCommunityView


class CreateMultiCommunity(TypedDict):
    sidebar: NotRequired[str]
    summary: NotRequired[str]
    title: NotRequired[str]
    name: str


class EditMultiCommunity(TypedDict):
    deleted: NotRequired[bool]
    sidebar: NotRequired[str]
    summary: NotRequired[str]
    title: NotRequired[str]
    id: MultiCommunityId


class GetMultiCommunityResponse(TypedDict):
    communities: list["CommunityView"]
    multi_community_view: MultiCommunityView


class GetMultiCommunityI(TypedDict):
    name: NotRequired[str]
    id: NotRequired[MultiCommunityId]


class CreateOrDeleteMultiCommunityEntry(TypedDict):
    community_id: CommunityId
    id: MultiCommunityId


class PagedResponse_MultiCommunityView_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["MultiCommunityView"]


class ListMultiCommunitiesI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]
    search_title_only: NotRequired[bool]
    search_term: NotRequired[str]
    time_range_seconds: NotRequired[int]
    creator_id: NotRequired[PersonId]
    sort: NotRequired[MultiCommunitySortType]
    type_: NotRequired[MultiCommunityListingType]


class FollowMultiCommunity(TypedDict):
    follow: bool
    multi_community_id: MultiCommunityId


class EditCommunityNotifications(TypedDict):
    mode: CommunityNotificationsMode
    community_id: CommunityId


class EditPostNotifications(TypedDict):
    mode: PostNotificationsMode
    post_id: PostId


class LocalUserInvite(TypedDict):
    published_at: str
    expires_at: NotRequired[str]
    uses_count: int
    max_uses: NotRequired[int]
    token: str
    id: InvitationId


class CreateInvitationResponse(TypedDict):
    invite: LocalUserInvite


class CreateInvitation(TypedDict):
    expires_at: NotRequired[str]
    max_uses: NotRequired[int]


class RevokeInvitation(TypedDict):
    token: str


class PagedResponse_LocalUserInvite_(TypedDict):
    prev_page: NotRequired[PaginationCursor]
    next_page: NotRequired[PaginationCursor]
    items: list["LocalUserInvite"]


class ListInvitationsI(TypedDict):
    limit: NotRequired[int]
    page_cursor: NotRequired[PaginationCursor]


class NodeInfoSoftware(TypedDict):
    homepage: NotRequired[str]
    repository: NotRequired[str]
    version: NotRequired[str]
    name: NotRequired[str]


class NodeInfoUsers(TypedDict):
    activeMonth: NotRequired[int]
    activeHalfyear: NotRequired[int]
    total: NotRequired[int]


class NodeInfoUsage(TypedDict):
    localComments: NotRequired[int]
    localPosts: NotRequired[int]
    users: NotRequired[NodeInfoUsers]


class NodeInfoServices(TypedDict):
    outbound: NotRequired[list[str]]
    inbound: NotRequired[list[str]]


class NodeInfo(TypedDict):
    metadata: NotRequired[dict[str, Any]]
    services: NotRequired[NodeInfoServices]
    openRegistrations: NotRequired[bool]
    usage: NotRequired[NodeInfoUsage]
    protocols: NotRequired[list[str]]
    software: NotRequired[NodeInfoSoftware]
    version: NotRequired[str]
