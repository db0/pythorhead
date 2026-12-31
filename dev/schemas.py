from __future__ import annotations

from enum import Enum
from typing import Any, Literal, TypeAlias, TypedDict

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


ListingType_Opts: TypeAlias = Literal[
    'all',
    'local',
    'subscribed',
    'moderator_view',
    'suggested',
]


class RegistrationMode(str, Enum):
    closed = 'closed'
    require_application = 'require_application'
    require_invitation = 'require_invitation'
    open = 'open'


RegistrationMode_Opts: TypeAlias = Literal[
    'closed',
    'require_application',
    'require_invitation',
    'open',
]


class PostListingMode(str, Enum):
    list = 'list'
    card = 'card'
    small_card = 'small_card'


PostListingMode_Opts: TypeAlias = Literal[
    'list',
    'card',
    'small_card',
]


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


PostSortType_Opts: TypeAlias = Literal[
    'active',
    'hot',
    'new',
    'old',
    'top',
    'most_comments',
    'new_comments',
    'controversial',
    'scaled',
]


class CommentSortType(str, Enum):
    hot = 'hot'
    top = 'top'
    new = 'new'
    old = 'old'
    controversial = 'controversial'


CommentSortType_Opts: TypeAlias = Literal[
    'hot',
    'top',
    'new',
    'old',
    'controversial',
]


class VoteSettings(str, Enum):
    all = 'all'
    local = 'local'
    subscribed = 'subscribed'
    disable = 'disable'


VoteSettings_Opts: TypeAlias = Literal[
    'all',
    'local',
    'subscribed',
    'disable',
]


class ImageMode(str, Enum):
    none = 'none'
    store_link_previews = 'store_link_previews'
    proxy_all_images = 'proxy_all_images'


ImageMode_Opts: TypeAlias = Literal[
    'none',
    'store_link_previews',
    'proxy_all_images',
]


class CommunityFollowerState(str, Enum):
    accepted = 'accepted'
    pending = 'pending'
    approval_required = 'approval_required'
    denied = 'denied'


CommunityFollowerState_Opts: TypeAlias = Literal[
    'accepted',
    'pending',
    'approval_required',
    'denied',
]


class CommunityNotificationsMode(str, Enum):
    all_posts_and_comments = 'all_posts_and_comments'
    all_posts = 'all_posts'
    replies_and_mentions = 'replies_and_mentions'
    mute = 'mute'


CommunityNotificationsMode_Opts: TypeAlias = Literal[
    'all_posts_and_comments',
    'all_posts',
    'replies_and_mentions',
    'mute',
]


class VoteShow(str, Enum):
    show = 'show'
    show_for_others = 'show_for_others'
    hide = 'hide'


VoteShow_Opts: TypeAlias = Literal[
    'show',
    'show_for_others',
    'hide',
]


class LowBandwidthMode(str, Enum):
    auto = 'auto'
    never = 'never'
    always = 'always'


LowBandwidthMode_Opts: TypeAlias = Literal[
    'auto',
    'never',
    'always',
]


class CommunityVisibility(str, Enum):
    public = 'public'
    unlisted = 'unlisted'
    local_only_public = 'local_only_public'
    local_only_private = 'local_only_private'
    private = 'private'


CommunityVisibility_Opts: TypeAlias = Literal[
    'public',
    'unlisted',
    'local_only_public',
    'local_only_private',
    'private',
]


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


ModlogKind_Opts: TypeAlias = Literal[
    'admin_add',
    'admin_ban',
    'admin_allow_instance',
    'admin_block_instance',
    'admin_purge_comment',
    'admin_purge_community',
    'admin_purge_person',
    'admin_purge_post',
    'mod_add_to_community',
    'mod_ban_from_community',
    'admin_feature_post_site',
    'mod_feature_post_community',
    'mod_change_community_visibility',
    'mod_lock_post',
    'mod_remove_comment',
    'admin_remove_community',
    'mod_remove_post',
    'mod_transfer_community',
    'mod_lock_comment',
    'mod_warn_comment',
    'mod_warn_post',
]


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


ModlogKindFilter_Opts: TypeAlias = Literal[
    'all',
    'admin_add',
    'admin_ban',
    'admin_allow_instance',
    'admin_block_instance',
    'admin_purge_comment',
    'admin_purge_community',
    'admin_purge_person',
    'admin_purge_post',
    'mod_add_to_community',
    'mod_ban_from_community',
    'admin_feature_post_site',
    'mod_feature_post_community',
    'mod_change_community_visibility',
    'mod_lock_post',
    'mod_remove_comment',
    'admin_remove_community',
    'mod_remove_post',
    'mod_transfer_community',
    'mod_lock_comment',
    'mod_warn_comment',
    'mod_warn_post',
]


class PostNotificationsMode(str, Enum):
    all_comments = 'all_comments'
    replies_and_mentions = 'replies_and_mentions'
    mute = 'mute'


PostNotificationsMode_Opts: TypeAlias = Literal[
    'all_comments',
    'replies_and_mentions',
    'mute',
]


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


TagColor_Opts: TypeAlias = Literal[
    'color01',
    'color02',
    'color03',
    'color04',
    'color05',
    'color06',
    'color07',
    'color08',
    'color09',
    'color10',
]


class SearchType(str, Enum):
    all = 'all'
    comments = 'comments'
    posts = 'posts'
    communities = 'communities'
    users = 'users'
    multi_communities = 'multi_communities'


SearchType_Opts: TypeAlias = Literal[
    'all',
    'comments',
    'posts',
    'communities',
    'users',
    'multi_communities',
]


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


CommunitySortType_Opts: TypeAlias = Literal[
    'active_six_months',
    'active_monthly',
    'active_weekly',
    'active_daily',
    'hot',
    'new',
    'old',
    'name_asc',
    'name_desc',
    'comments',
    'posts',
    'subscribers',
    'subscribers_local',
]


class PostFeatureType(str, Enum):
    local = 'local'
    community = 'community'


PostFeatureType_Opts: TypeAlias = Literal[
    'local',
    'community',
]


class PersonContentType(str, Enum):
    all = 'all'
    comments = 'comments'
    posts = 'posts'


PersonContentType_Opts: TypeAlias = Literal[
    'all',
    'comments',
    'posts',
]


class PersonListingType(str, Enum):
    all = 'all'
    local = 'local'


PersonListingType_Opts: TypeAlias = Literal[
    'all',
    'local',
]


class PersonSortType(str, Enum):
    new = 'new'
    old = 'old'
    post_score = 'post_score'
    comment_score = 'comment_score'


PersonSortType_Opts: TypeAlias = Literal[
    'new',
    'old',
    'post_score',
    'comment_score',
]


class LocalUserSortType(str, Enum):
    new = 'new'
    old = 'old'


LocalUserSortType_Opts: TypeAlias = Literal[
    'new',
    'old',
]


class NotificationType(str, Enum):
    mention = 'mention'
    reply = 'reply'
    subscribed = 'subscribed'
    private_message = 'private_message'
    mod_action = 'mod_action'


NotificationType_Opts: TypeAlias = Literal[
    'mention',
    'reply',
    'subscribed',
    'private_message',
    'mod_action',
]


class NotificationTypeFilter(str, Enum):
    all = 'all'
    mention = 'mention'
    reply = 'reply'
    subscribed = 'subscribed'
    private_message = 'private_message'
    mod_action = 'mod_action'


NotificationTypeFilter_Opts: TypeAlias = Literal[
    'all',
    'mention',
    'reply',
    'subscribed',
    'private_message',
    'mod_action',
]


class LikeType(str, Enum):
    all = 'all'
    liked_only = 'liked_only'
    disliked_only = 'disliked_only'


LikeType_Opts: TypeAlias = Literal[
    'all',
    'liked_only',
    'disliked_only',
]


class GetFederatedInstancesKind(str, Enum):
    all = 'all'
    linked = 'linked'
    allowed = 'allowed'
    blocked = 'blocked'


GetFederatedInstancesKind_Opts: TypeAlias = Literal[
    'all',
    'linked',
    'allowed',
    'blocked',
]


class ReportType(str, Enum):
    all = 'all'
    posts = 'posts'
    comments = 'comments'
    private_messages = 'private_messages'
    communities = 'communities'


ReportType_Opts: TypeAlias = Literal[
    'all',
    'posts',
    'comments',
    'private_messages',
    'communities',
]


class ReportSortType(str, Enum):
    default = 'default'
    new = 'new'
    old = 'old'


ReportSortType_Opts: TypeAlias = Literal[
    'default',
    'new',
    'old',
]


class MultiCommunityListingType(str, Enum):
    all = 'all'
    local = 'local'
    subscribed = 'subscribed'


MultiCommunityListingType_Opts: TypeAlias = Literal[
    'all',
    'local',
    'subscribed',
]


class MultiCommunitySortType(str, Enum):
    new = 'new'
    old = 'old'
    name_asc = 'name_asc'
    name_desc = 'name_desc'
    communities = 'communities'
    subscribers = 'subscribers'
    subscribers_local = 'subscribers_local'


MultiCommunitySortType_Opts: TypeAlias = Literal[
    'new',
    'old',
    'name_asc',
    'name_desc',
    'communities',
    'subscribers',
    'subscribers_local',
]


# Special case for multipart/form bodies (not from api spec)
class PostImageRequest(TypedDict):
    image: bytes


class Site(TypedDict):
    content_warning: NotRequired["str | None"]
    instance_id: InstanceId
    inbox_url: DbUrl
    last_refreshed_at: str
    ap_id: DbUrl
    summary: NotRequired["str | None"]
    banner: NotRequired["DbUrl | None"]
    icon: NotRequired["DbUrl | None"]
    updated_at: NotRequired["str | None"]
    published_at: str
    sidebar: NotRequired["str | None"]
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
    image_proxy_bypass_domains: NotRequired["str | None"]
    image_mode: ImageMode | ImageMode_Opts
    default_items_per_page: int
    suggested_multi_community_id: NotRequired["MultiCommunityId | None"]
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
    default_post_time_range_seconds: NotRequired["int | None"]
    default_comment_downvotes: VoteSettings | VoteSettings_Opts
    default_comment_upvotes: VoteSettings | VoteSettings_Opts
    default_post_downvotes: VoteSettings | VoteSettings_Opts
    default_post_upvotes: VoteSettings | VoteSettings_Opts
    oauth_registration: bool
    default_comment_sort_type: CommentSortType | CommentSortType_Opts
    default_post_sort_type: PostSortType | PostSortType_Opts
    default_post_listing_mode: PostListingMode | PostListingMode_Opts
    federation_signed_fetch: bool
    reports_email_admins: bool
    registration_mode: RegistrationMode | RegistrationMode_Opts
    updated_at: NotRequired["str | None"]
    published_at: str
    federation_enabled: bool
    slur_filter_regex: NotRequired["str | None"]
    application_email_admins: bool
    legal_information: NotRequired["str | None"]
    default_post_listing_type: ListingType | ListingType_Opts
    default_theme: str
    private_instance: bool
    application_question: NotRequired["str | None"]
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
    updated_at: NotRequired["str | None"]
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
    version: NotRequired["str | None"]
    software: NotRequired["str | None"]
    updated_at: NotRequired["str | None"]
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
    matrix_user_id: NotRequired["str | None"]
    deleted: bool
    banner: NotRequired["DbUrl | None"]
    last_refreshed_at: str
    local: bool
    bio: NotRequired["str | None"]
    ap_id: DbUrl
    updated_at: NotRequired["str | None"]
    published_at: str
    avatar: NotRequired["DbUrl | None"]
    display_name: NotRequired["str | None"]
    name: str
    id: PersonId


class PersonActions(TypedDict):
    downvotes: int
    upvotes: int
    voted_at: str
    note: str
    noted_at: str
    blocked_at: str


class CommunityActions(TypedDict):
    notifications: CommunityNotificationsMode | CommunityNotificationsMode_Opts
    follow_state: CommunityFollowerState | CommunityFollowerState_Opts
    ban_expires_at: str
    received_ban_at: str
    became_moderator_at: str
    blocked_at: str
    followed_at: str


class PersonView(TypedDict):
    community_actions: NotRequired["CommunityActions | None"]
    ban_expires_at: NotRequired["str | None"]
    banned: bool
    person_actions: NotRequired["PersonActions | None"]
    is_admin: bool
    person: Person


class Language(TypedDict):
    usage_in_local_comments_percent: int
    usage_in_local_posts_percent: int
    name: str
    code: str
    id: LanguageId


class Tagline(TypedDict):
    updated_at: NotRequired["str | None"]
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
    username_claim: NotRequired["str | None"]
    use_pkce: bool
    updated_at: NotRequired["str | None"]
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
    updated_at: NotRequired["str | None"]
    published_at: str
    url: str
    id: int


class PluginMetadata(TypedDict):
    description: NotRequired["str | None"]
    url: NotRequired["str | None"]
    name: str


class GetSiteResponse(TypedDict):
    captcha_enabled: bool
    last_application_duration_seconds: NotRequired["int | None"]
    active_plugins: list["PluginMetadata"]
    blocked_urls: list["LocalSiteUrlBlocklist"]
    admin_oauth_providers: list["AdminOAuthProvider"]
    oauth_providers: list["PublicOAuthProvider"]
    tagline: NotRequired["Tagline | None"]
    discussion_languages: list["LanguageId"]
    all_languages: list["Language"]
    version: str
    admins: list["PersonView"]
    site_view: SiteView


class SiteResponse(TypedDict):
    site_view: SiteView


class CreateSite(TypedDict):
    max_invites_per_user_allowed: NotRequired["int | None"]
    image_upload_disabled: NotRequired["bool | None"]
    image_allow_video_uploads: NotRequired["bool | None"]
    image_max_upload_size: NotRequired["int | None"]
    image_max_banner_size: NotRequired["int | None"]
    image_max_avatar_size: NotRequired["int | None"]
    image_max_thumbnail_size: NotRequired["int | None"]
    image_upload_timeout_seconds: NotRequired["int | None"]
    image_proxy_bypass_domains: NotRequired["str | None"]
    image_mode: NotRequired["ImageMode | ImageMode_Opts | None"]
    suggested_multi_community_id: NotRequired["MultiCommunityId | None"]
    email_notifications_disabled: NotRequired["bool | None"]
    nsfw_content_disallowed: NotRequired["bool | None"]
    default_comment_downvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    default_comment_upvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    default_post_downvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    default_post_upvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    federation_signed_fetch: NotRequired["bool | None"]
    reports_email_admins: NotRequired["bool | None"]
    content_warning: NotRequired["str | None"]
    oauth_registration: NotRequired["bool | None"]
    registration_mode: NotRequired["RegistrationMode | RegistrationMode_Opts | None"]
    federation_enabled: NotRequired["bool | None"]
    rate_limit_resend_verification_email_interval_seconds: NotRequired["int | None"]
    rate_limit_resend_verification_email_max_requests: NotRequired["int | None"]
    rate_limit_import_user_settings_interval_seconds: NotRequired["int | None"]
    rate_limit_import_user_settings_max_requests: NotRequired["int | None"]
    rate_limit_search_interval_seconds: NotRequired["int | None"]
    rate_limit_search_max_requests: NotRequired["int | None"]
    rate_limit_comment_interval_seconds: NotRequired["int | None"]
    rate_limit_comment_max_requests: NotRequired["int | None"]
    rate_limit_image_interval_seconds: NotRequired["int | None"]
    rate_limit_image_max_requests: NotRequired["int | None"]
    rate_limit_register_interval_seconds: NotRequired["int | None"]
    rate_limit_register_max_requests: NotRequired["int | None"]
    rate_limit_post_interval_seconds: NotRequired["int | None"]
    rate_limit_post_max_requests: NotRequired["int | None"]
    rate_limit_message_interval_seconds: NotRequired["int | None"]
    rate_limit_message_max_requests: NotRequired["int | None"]
    slur_filter_regex: NotRequired["str | None"]
    discussion_languages: NotRequired[list["LanguageId"] | None]
    application_email_admins: NotRequired["bool | None"]
    legal_information: NotRequired["str | None"]
    default_comment_sort_type: NotRequired["CommentSortType | CommentSortType_Opts | None"]
    default_items_per_page: NotRequired["int | None"]
    default_post_time_range_seconds: NotRequired["int | None"]
    default_post_sort_type: NotRequired["PostSortType | PostSortType_Opts | None"]
    default_post_listing_mode: NotRequired["PostListingMode | PostListingMode_Opts | None"]
    default_post_listing_type: NotRequired["ListingType | ListingType_Opts | None"]
    default_theme: NotRequired["str | None"]
    private_instance: NotRequired["bool | None"]
    application_question: NotRequired["str | None"]
    email_verification_required: NotRequired["bool | None"]
    community_creation_admin_only: NotRequired["bool | None"]
    summary: NotRequired["str | None"]
    sidebar: NotRequired["str | None"]
    name: str


class EditSite(TypedDict):
    max_invites_per_user_allowed: int
    image_upload_disabled: bool
    image_allow_video_uploads: bool
    image_max_upload_size: int
    image_max_banner_size: int
    image_max_avatar_size: int
    image_max_thumbnail_size: int
    image_upload_timeout_seconds: int
    image_proxy_bypass_domains: str
    image_mode: ImageMode | ImageMode_Opts
    suggested_multi_community_id: MultiCommunityId
    email_notifications_disabled: bool
    nsfw_content_disallowed: bool
    default_comment_downvotes: VoteSettings | VoteSettings_Opts
    default_comment_upvotes: VoteSettings | VoteSettings_Opts
    default_post_downvotes: VoteSettings | VoteSettings_Opts
    default_post_upvotes: VoteSettings | VoteSettings_Opts
    oauth_registration: bool
    content_warning: str
    reports_email_admins: bool
    registration_mode: RegistrationMode | RegistrationMode_Opts
    blocked_urls: list[str]
    federation_enabled: bool
    rate_limit_resend_verification_email_interval_seconds: int
    rate_limit_resend_verification_email_max_requests: int
    rate_limit_import_user_settings_interval_seconds: int
    rate_limit_import_user_settings_max_requests: int
    rate_limit_search_interval_seconds: int
    rate_limit_search_max_requests: int
    rate_limit_comment_interval_seconds: int
    rate_limit_comment_max_requests: int
    rate_limit_image_interval_seconds: int
    rate_limit_image_max_requests: int
    rate_limit_register_interval_seconds: int
    rate_limit_register_max_requests: int
    rate_limit_post_interval_seconds: int
    rate_limit_post_max_requests: int
    rate_limit_message_interval_seconds: int
    rate_limit_message_max_requests: int
    slur_filter_regex: str
    discussion_languages: list["LanguageId"]
    federation_signed_fetch: bool
    application_email_admins: bool
    legal_information: str
    default_comment_sort_type: CommentSortType | CommentSortType_Opts
    default_items_per_page: int
    default_post_time_range_seconds: int
    default_post_sort_type: PostSortType | PostSortType_Opts
    default_post_listing_mode: PostListingMode | PostListingMode_Opts
    default_post_listing_type: ListingType | ListingType_Opts
    default_theme: str
    private_instance: bool
    application_question: str
    email_verification_required: bool
    community_creation_admin_only: bool
    summary: str
    sidebar: str
    name: str


class GenerateTotpSecretResponse(TypedDict):
    totp_secret_url: SensitiveString


class LocalUser(TypedDict):
    low_bandwidth_mode: LowBandwidthMode | LowBandwidthMode_Opts
    show_media: bool
    invited_by_local_user_id: NotRequired["LocalUserId | None"]
    default_items_per_page: int
    show_person_votes: bool
    show_upvote_percentage: bool
    show_downvotes: VoteShow | VoteShow_Opts
    show_upvotes: bool
    show_score: bool
    default_post_time_range_seconds: NotRequired["int | None"]
    hide_posts_with_media: bool
    auto_mark_fetched_posts_as_read: bool
    default_comment_sort_type: CommentSortType | CommentSortType_Opts
    private_messages_enabled: bool
    last_donation_notification_at: str
    collapse_bot_comments: bool
    animated_images_enabled: bool
    totp_2fa_enabled: bool
    post_listing_mode: PostListingMode | PostListingMode_Opts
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
    default_listing_type: ListingType | ListingType_Opts
    default_post_sort_type: PostSortType | PostSortType_Opts
    theme: str
    show_nsfw: bool
    email: NotRequired["SensitiveString | None"]
    person_id: PersonId
    id: LocalUserId


class LocalUserView(TypedDict):
    ban_expires_at: NotRequired["str | None"]
    banned: bool
    person: Person
    local_user: LocalUser


class Community(TypedDict):
    comment_downvotes: VoteSettings | VoteSettings_Opts
    comment_upvotes: VoteSettings | VoteSettings_Opts
    post_downvotes: VoteSettings | VoteSettings_Opts
    post_upvotes: VoteSettings | VoteSettings_Opts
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
    summary: NotRequired["str | None"]
    visibility: CommunityVisibility | CommunityVisibility_Opts
    instance_id: InstanceId
    posting_restricted_to_mods: bool
    banner: NotRequired["DbUrl | None"]
    icon: NotRequired["DbUrl | None"]
    last_refreshed_at: str
    local: bool
    ap_id: DbUrl
    nsfw: bool
    deleted: bool
    updated_at: NotRequired["str | None"]
    published_at: str
    removed: bool
    sidebar: NotRequired["str | None"]
    title: NotRequired["str | None"]
    name: str
    id: CommunityId


class CommunityFollowerView(TypedDict):
    follower: Person
    community: Community


class CommunityModeratorView(TypedDict):
    moderator: Person
    community: Community


class MultiCommunity(TypedDict):
    sidebar: NotRequired["str | None"]
    communities: int
    subscribers_local: int
    subscribers: int
    updated_at: NotRequired["str | None"]
    published_at: str
    last_refreshed_at: str
    ap_id: DbUrl
    deleted: bool
    local: bool
    summary: NotRequired["str | None"]
    title: NotRequired["str | None"]
    name: str
    instance_id: InstanceId
    creator_id: PersonId
    id: MultiCommunityId


class MultiCommunityView(TypedDict):
    owner: Person
    follow_state: NotRequired["CommunityFollowerState | CommunityFollowerState_Opts | None"]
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
    settings: NotRequired["LocalUser | None"]
    bot_account: NotRequired["bool | None"]
    matrix_id: NotRequired["str | None"]
    banner: NotRequired["str | None"]
    avatar: NotRequired["str | None"]
    bio: NotRequired["str | None"]
    display_name: NotRequired["str | None"]


class LoginToken(TypedDict):
    user_agent: NotRequired["str | None"]
    ip: NotRequired["str | None"]
    published_at: str
    user_id: LocalUserId


class ListLoginsResponse(TypedDict):
    logins: list["LoginToken"]


class LocalImage(TypedDict):
    thumbnail_for_post_id: NotRequired["PostId | None"]
    person_id: NotRequired["PersonId | None"]
    published_at: str
    pictrs_alias: str


class Post(TypedDict):
    embed_video_height: NotRequired["int | None"]
    embed_video_width: NotRequired["int | None"]
    federation_pending: bool
    unresolved_report_count: int
    report_count: int
    downvotes: int
    upvotes: int
    score: int
    comments: int
    newest_comment_time_at: NotRequired["str | None"]
    scheduled_publish_time_at: NotRequired["str | None"]
    alt_text: NotRequired["str | None"]
    url_content_type: NotRequired["str | None"]
    featured_local: bool
    featured_community: bool
    language_id: LanguageId
    embed_video_url: NotRequired["DbUrl | None"]
    local: bool
    ap_id: DbUrl
    thumbnail_url: NotRequired["DbUrl | None"]
    embed_description: NotRequired["str | None"]
    embed_title: NotRequired["str | None"]
    nsfw: bool
    deleted: bool
    updated_at: NotRequired["str | None"]
    published_at: str
    locked: bool
    removed: bool
    community_id: CommunityId
    creator_id: PersonId
    body: NotRequired["str | None"]
    url: NotRequired["DbUrl | None"]
    name: str
    id: PostId


class LocalImageView(TypedDict):
    post: NotRequired["Post | None"]
    person: Person
    local_image: LocalImage


class PagedResponse_LocalImageView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["LocalImageView"]


class ListMediaI(TypedDict):
    limit: int
    page_cursor: PaginationCursor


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
    bulk_action_parent_id: NotRequired["ModlogId | None"]
    published_at: str
    expires_at: NotRequired["str | None"]
    reason: NotRequired["str | None"]
    is_revert: bool
    kind: ModlogKind | ModlogKind_Opts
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
    updated_at: NotRequired["str | None"]
    published_at: str
    removed: bool
    content: str
    post_id: PostId
    creator_id: PersonId
    id: CommentId


class ModlogView(TypedDict):
    target_comment: NotRequired["Comment | None"]
    target_post: NotRequired["Post | None"]
    target_community: NotRequired["Community | None"]
    target_instance: NotRequired["Instance | None"]
    target_person: NotRequired["Person | None"]
    moderator: NotRequired["Person | None"]
    modlog: Modlog


class PagedResponse_ModlogView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["ModlogView"]


class GetModlogI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    bulk_action_parent_id: ModlogId
    show_bulk: bool
    comment_id: CommentId
    post_id: PostId
    other_person_id: PersonId
    listing_type: ListingType | ListingType_Opts
    type_: ModlogKindFilter | ModlogKindFilter_Opts
    community_id: CommunityId
    mod_person_id: PersonId


class ImageDetails(TypedDict):
    blurhash: NotRequired["str | None"]
    content_type: str
    height: int
    width: int
    link: DbUrl


class PostActions(TypedDict):
    notifications: PostNotificationsMode | PostNotificationsMode_Opts
    vote_is_upvote: bool
    read_comments_amount: int
    hidden_at: str
    voted_at: str
    saved_at: str
    read_comments_at: str
    read_at: str


class CommunityTag(TypedDict):
    color: TagColor | TagColor_Opts
    deleted: bool
    updated_at: NotRequired["str | None"]
    published_at: str
    community_id: CommunityId
    summary: NotRequired["str | None"]
    display_name: NotRequired["str | None"]
    name: str
    ap_id: DbUrl
    id: CommunityTagId


class PostView(TypedDict):
    creator_community_ban_expires_at: NotRequired["str | None"]
    creator_banned_from_community: bool
    creator_is_moderator: bool
    creator_ban_expires_at: NotRequired["str | None"]
    creator_banned: bool
    can_mod: bool
    tags: CommunityTagsView
    creator_is_admin: bool
    post_actions: NotRequired["PostActions | None"]
    person_actions: NotRequired["PersonActions | None"]
    community_actions: NotRequired["CommunityActions | None"]
    image_details: NotRequired["ImageDetails | None"]
    community: Community
    creator: Person
    post: Post


class CommentActions(TypedDict):
    vote_is_upvote: bool
    saved_at: str
    voted_at: str


class CommentView(TypedDict):
    creator_community_ban_expires_at: NotRequired["str | None"]
    creator_banned_from_community: bool
    creator_is_moderator: bool
    creator_ban_expires_at: NotRequired["str | None"]
    creator_banned: bool
    can_mod: bool
    tags: CommunityTagsView
    creator_is_admin: bool
    person_actions: NotRequired["PersonActions | None"]
    comment_actions: NotRequired["CommentActions | None"]
    community_actions: NotRequired["CommunityActions | None"]
    community: Community
    post: Post
    creator: Person
    comment: Comment


class CommunityView(TypedDict):
    tags: CommunityTagsView
    can_mod: bool
    community_actions: NotRequired["CommunityActions | None"]
    community: Community


class SearchResponse(TypedDict):
    next_page: NotRequired["PaginationCursor | None"]
    prev_page: NotRequired["PaginationCursor | None"]
    multi_communities: list["MultiCommunityView"]
    persons: list["PersonView"]
    communities: list["CommunityView"]
    posts: list["PostView"]
    comments: list["CommentView"]
    resolve: NotRequired["ResolveObjectView | None"]


class SearchI(TypedDict):
    limit: NotRequired["int | None"]
    page_cursor: NotRequired["PaginationCursor | None"]
    show_nsfw: NotRequired["bool | None"]
    post_url_only: NotRequired["bool | None"]
    title_only: NotRequired["bool | None"]
    listing_type: NotRequired["ListingType | ListingType_Opts | None"]
    time_range_seconds: NotRequired["int | None"]
    type_: NotRequired["SearchType | SearchType_Opts | None"]
    creator_username: NotRequired["str | None"]
    creator_id: NotRequired["PersonId | None"]
    community_name: NotRequired["str | None"]
    community_id: NotRequired["CommunityId | None"]
    search_term: str


class ResolveObjectI(TypedDict):
    q: str


class CommunityResponse(TypedDict):
    discussion_languages: list["LanguageId"]
    community_view: CommunityView


class CreateCommunity(TypedDict):
    comment_downvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    comment_upvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    post_downvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    post_upvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    visibility: NotRequired["CommunityVisibility | CommunityVisibility_Opts | None"]
    discussion_languages: NotRequired[list["LanguageId"] | None]
    posting_restricted_to_mods: NotRequired["bool | None"]
    nsfw: NotRequired["bool | None"]
    summary: NotRequired["str | None"]
    sidebar: NotRequired["str | None"]
    title: NotRequired["str | None"]
    name: str


class GetCommunityResponse(TypedDict):
    discussion_languages: list["LanguageId"]
    moderators: list["CommunityModeratorView"]
    site: NotRequired["Site | None"]
    community_view: CommunityView


class GetCommunityI(TypedDict):
    name: str
    id: CommunityId


class EditCommunity(TypedDict):
    comment_downvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    comment_upvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    post_downvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    post_upvotes: NotRequired["VoteSettings | VoteSettings_Opts | None"]
    visibility: NotRequired["CommunityVisibility | CommunityVisibility_Opts | None"]
    discussion_languages: NotRequired[list["LanguageId"] | None]
    posting_restricted_to_mods: NotRequired["bool | None"]
    nsfw: NotRequired["bool | None"]
    summary: NotRequired["str | None"]
    sidebar: NotRequired["str | None"]
    title: NotRequired["str | None"]
    community_id: CommunityId


class PagedResponse_CommunityView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["CommunityView"]


class ListCommunitiesI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    search_title_only: bool
    search_term: str
    multi_community_id: MultiCommunityId
    show_nsfw: bool
    time_range_seconds: int
    sort: CommunitySortType | CommunitySortType_Opts
    type_: ListingType | ListingType_Opts


class FollowCommunity(TypedDict):
    follow: bool
    community_id: CommunityId


class UnreadCountsResponse(TypedDict):
    registration_application_count: NotRequired["int | None"]
    pending_follow_count: NotRequired["int | None"]
    report_count: NotRequired["int | None"]
    notification_count: int


class PendingFollowerView(TypedDict):
    follow_state: NotRequired["CommunityFollowerState | CommunityFollowerState_Opts | None"]
    is_new_instance: bool
    community: Community
    person: Person


class PagedResponse_PendingFollowerView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["PendingFollowerView"]


class ListCommunityPendingFollowsI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    all_communities: bool
    unread_only: bool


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
    expires_at: NotRequired["int | None"]
    reason: str
    remove_or_restore_data: NotRequired["bool | None"]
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
    show_nsfw: bool
    type_: ListingType | ListingType_Opts


class CommunityReport(TypedDict):
    conclusion: NotRequired["str | None"]
    updated_at: NotRequired["str | None"]
    published_at: str
    resolver_id: NotRequired["PersonId | None"]
    resolved: bool
    reason: str
    original_community_banner: NotRequired["str | None"]
    original_community_icon: NotRequired["str | None"]
    original_community_sidebar: NotRequired["str | None"]
    original_community_summary: NotRequired["str | None"]
    original_community_title: NotRequired["str | None"]
    original_community_name: str
    community_id: CommunityId
    creator_id: PersonId
    id: CommunityReportId


class CommunityReportView(TypedDict):
    creator_community_ban_expires_at: NotRequired["str | None"]
    creator_banned_from_community: bool
    creator_ban_expires_at: NotRequired["str | None"]
    creator_banned: bool
    creator_is_moderator: bool
    creator_is_admin: bool
    resolver: NotRequired["Person | None"]
    creator: Person
    community: Community
    community_report: CommunityReport


class CommunityReportResponse(TypedDict):
    community_report_view: CommunityReportView


class CreateCommunityReport(TypedDict):
    reason: str
    community_id: CommunityId


class ResolveCommunityReport(TypedDict):
    conclusion: NotRequired["str | None"]
    resolved: bool
    report_id: CommunityReportId


class PostResponse(TypedDict):
    post_view: PostView


class CreatePost(TypedDict):
    scheduled_publish_time_at: NotRequired["int | None"]
    tags: NotRequired[list["CommunityTagId"] | None]
    custom_thumbnail: NotRequired["str | None"]
    language_id: NotRequired["LanguageId | None"]
    nsfw: NotRequired["bool | None"]
    honeypot: NotRequired["str | None"]
    alt_text: NotRequired["str | None"]
    body: NotRequired["str | None"]
    url: NotRequired["str | None"]
    community_id: CommunityId
    name: str


class GetPostResponse(TypedDict):
    moderators: list["CommunityModeratorView"]
    cross_posts: list["PostView"]
    community_view: CommunityView
    post_view: PostView


class GetPostI(TypedDict):
    comment_id: CommentId
    id: PostId


class EditPost(TypedDict):
    tags: NotRequired[list["CommunityTagId"] | None]
    scheduled_publish_time_at: NotRequired["int | None"]
    custom_thumbnail: NotRequired["str | None"]
    language_id: NotRequired["LanguageId | None"]
    nsfw: NotRequired["bool | None"]
    alt_text: NotRequired["str | None"]
    body: NotRequired["str | None"]
    url: NotRequired["str | None"]
    name: NotRequired["str | None"]
    post_id: PostId


class ModEditPost(TypedDict):
    tags: NotRequired[list["CommunityTagId"] | None]
    nsfw: NotRequired["bool | None"]
    post_id: PostId


class CreatePostWarning(TypedDict):
    reason: str
    post_id: PostId


class DeletePost(TypedDict):
    deleted: bool
    post_id: PostId


class RemovePost(TypedDict):
    remove_children: NotRequired["bool | None"]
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
    feature_type: PostFeatureType | PostFeatureType_Opts
    featured: bool
    post_id: PostId


class PagedResponse_PostView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["PostView"]


class GetPostsI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    tag_id: CommunityTagId
    search_url_only: bool
    search_title_only: bool
    search_term: str
    no_comments_only: bool
    mark_as_read: bool
    hide_posts_with_media: bool
    show_nsfw: bool
    show_read: bool
    show_hidden: bool
    multi_community_name: str
    multi_community_id: MultiCommunityId
    creator_username: str
    creator_id: PersonId
    community_name: str
    community_id: CommunityId
    time_range_seconds: int
    sort: PostSortType | PostSortType_Opts
    type_: ListingType | ListingType_Opts


class CreatePostLike(TypedDict):
    is_upvote: NotRequired["bool | None"]
    post_id: PostId


class VoteView(TypedDict):
    is_upvote: bool
    creator_banned_from_community: bool
    creator_banned: bool
    creator: Person


class PagedResponse_VoteView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["VoteView"]


class ListPostLikesI(TypedDict):
    limit: NotRequired["int | None"]
    page_cursor: NotRequired["PaginationCursor | None"]
    post_id: PostId


class SavePost(TypedDict):
    save: bool
    post_id: PostId


class PostReport(TypedDict):
    conclusion: NotRequired["str | None"]
    violates_instance_rules: bool
    updated_at: NotRequired["str | None"]
    published_at: str
    resolver_id: NotRequired["PersonId | None"]
    resolved: bool
    reason: str
    original_post_body: NotRequired["str | None"]
    original_post_url: NotRequired["DbUrl | None"]
    original_post_name: str
    post_id: PostId
    creator_id: PersonId
    id: PostReportId


class PostReportView(TypedDict):
    tags: CommunityTagsView
    creator_community_ban_expires_at: NotRequired["str | None"]
    creator_banned_from_community: bool
    creator_ban_expires_at: NotRequired["str | None"]
    creator_banned: bool
    creator_is_moderator: bool
    creator_is_admin: bool
    resolver: NotRequired["Person | None"]
    person_actions: NotRequired["PersonActions | None"]
    post_actions: NotRequired["PostActions | None"]
    community_actions: NotRequired["CommunityActions | None"]
    post_creator: Person
    creator: Person
    community: Community
    post: Post
    post_report: PostReport


class PostReportResponse(TypedDict):
    post_report_view: PostReportView


class CreatePostReport(TypedDict):
    violates_instance_rules: NotRequired["bool | None"]
    reason: str
    post_id: PostId


class ResolvePostReport(TypedDict):
    conclusion: NotRequired["str | None"]
    resolved: bool
    report_id: PostReportId


class LinkMetadata(TypedDict):
    video_height: int
    video_width: int
    embed_video_url: DbUrl
    image_height: int
    image_width: int
    image: DbUrl
    description: str
    title: str
    content_type: str


class GetSiteMetadataResponse(TypedDict):
    metadata: LinkMetadata


class GetSiteMetadataI(TypedDict):
    url: str


class CommentResponse(TypedDict):
    comment_view: CommentView


class CreateComment(TypedDict):
    language_id: NotRequired["LanguageId | None"]
    parent_id: NotRequired["CommentId | None"]
    post_id: PostId
    content: str


class EditComment(TypedDict):
    language_id: NotRequired["LanguageId | None"]
    content: NotRequired["str | None"]
    comment_id: CommentId


class DeleteComment(TypedDict):
    deleted: bool
    comment_id: CommentId


class RemoveComment(TypedDict):
    remove_children: NotRequired["bool | None"]
    reason: str
    removed: bool
    comment_id: CommentId


class LockComment(TypedDict):
    reason: str
    locked: bool
    comment_id: CommentId


class CreateCommentLike(TypedDict):
    is_upvote: NotRequired["bool | None"]
    comment_id: CommentId


class ListCommentLikesI(TypedDict):
    limit: NotRequired["int | None"]
    page_cursor: NotRequired["PaginationCursor | None"]
    comment_id: CommentId


class SaveComment(TypedDict):
    save: bool
    comment_id: CommentId


class DistinguishComment(TypedDict):
    distinguished: bool
    comment_id: CommentId


class PagedResponse_CommentView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["CommentView"]


class GetCommentsI(TypedDict):
    search_term: str
    parent_id: CommentId
    post_id: PostId
    creator_username: str
    creator_id: PersonId
    community_name: str
    community_id: CommunityId
    limit: int
    page_cursor: PaginationCursor
    max_depth: int
    time_range_seconds: int
    sort: CommentSortType | CommentSortType_Opts
    type_: ListingType | ListingType_Opts


class CommentSlimView(TypedDict):
    creator_banned_from_community: bool
    creator_is_moderator: bool
    creator_banned: bool
    can_mod: bool
    creator_is_admin: bool
    person_actions: NotRequired["PersonActions | None"]
    comment_actions: NotRequired["CommentActions | None"]
    creator: Person
    comment: Comment


class PagedResponse_CommentSlimView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["CommentSlimView"]


class GetCommentI(TypedDict):
    id: CommentId


class CreateCommentWarning(TypedDict):
    reason: str
    comment_id: CommentId


class CommentReport(TypedDict):
    conclusion: NotRequired["str | None"]
    violates_instance_rules: bool
    updated_at: NotRequired["str | None"]
    published_at: str
    resolver_id: NotRequired["PersonId | None"]
    resolved: bool
    reason: str
    original_comment_text: str
    comment_id: CommentId
    creator_id: PersonId
    id: CommentReportId


class CommentReportView(TypedDict):
    tags: CommunityTagsView
    creator_community_ban_expires_at: NotRequired["str | None"]
    creator_banned_from_community: bool
    creator_ban_expires_at: NotRequired["str | None"]
    creator_banned: bool
    creator_is_moderator: bool
    creator_is_admin: bool
    community_actions: NotRequired["CommunityActions | None"]
    person_actions: NotRequired["PersonActions | None"]
    resolver: NotRequired["Person | None"]
    comment_actions: NotRequired["CommentActions | None"]
    comment_creator: Person
    creator: Person
    community: Community
    post: Post
    comment: Comment
    comment_report: CommentReport


class CommentReportResponse(TypedDict):
    comment_report_view: CommentReportView


class CreateCommentReport(TypedDict):
    violates_instance_rules: NotRequired["bool | None"]
    reason: str
    comment_id: CommentId


class ResolveCommentReport(TypedDict):
    conclusion: NotRequired["str | None"]
    resolved: bool
    report_id: CommentReportId


class PrivateMessage(TypedDict):
    deleted_by_recipient: bool
    removed: bool
    local: bool
    ap_id: DbUrl
    updated_at: NotRequired["str | None"]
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
    conclusion: NotRequired["str | None"]
    updated_at: NotRequired["str | None"]
    published_at: str
    resolver_id: NotRequired["PersonId | None"]
    resolved: bool
    reason: str
    original_pm_text: str
    private_message_id: PrivateMessageId
    creator_id: PersonId
    id: PrivateMessageReportId


class PrivateMessageReportView(TypedDict):
    creator_ban_expires_at: NotRequired["str | None"]
    creator_banned: bool
    creator_is_admin: bool
    resolver: NotRequired["Person | None"]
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
    conclusion: NotRequired["str | None"]
    resolved: bool
    report_id: PrivateMessageReportId


class LoginResponse(TypedDict):
    verify_email_sent: bool
    registration_created: bool
    jwt: NotRequired["SensitiveString | None"]


class Register(TypedDict):
    token: NotRequired["str | None"]
    stay_logged_in: NotRequired["bool | None"]
    answer: NotRequired["str | None"]
    honeypot: NotRequired["str | None"]
    captcha_answer: NotRequired["str | None"]
    captcha_uuid: NotRequired["str | None"]
    email: NotRequired["SensitiveString | None"]
    show_nsfw: NotRequired["bool | None"]
    password_verify: SensitiveString
    password: SensitiveString
    username: str


class Login(TypedDict):
    stay_logged_in: NotRequired["bool | None"]
    totp_2fa_token: NotRequired["str | None"]
    password: SensitiveString
    username_or_email: SensitiveString


class GetPersonDetailsResponse(TypedDict):
    multi_communities_created: list["MultiCommunityView"]
    moderates: list["CommunityModeratorView"]
    site: NotRequired["Site | None"]
    person_view: PersonView


class GetPersonDetailsI(TypedDict):
    username: str
    person_id: PersonId


class PagedResponse_PostCommentCombinedView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["PostCommentCombinedView"]


class ListPersonContentI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    community_name: str
    community_id: CommunityId
    username: str
    person_id: PersonId
    type_: PersonContentType | PersonContentType_Opts


class NotePerson(TypedDict):
    note: str
    person_id: PersonId


class PagedResponse_PersonView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["PersonView"]


class ListPersonsI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    community_id: CommunityId
    search_title_only: bool
    search_term: str
    sort: PersonSortType | PersonSortType_Opts
    type_: PersonListingType | PersonListingType_Opts


class BanPerson(TypedDict):
    expires_at: NotRequired["int | None"]
    reason: str
    remove_or_restore_data: NotRequired["bool | None"]
    ban: bool
    person_id: PersonId


class PagedResponse_LocalUserView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["LocalUserView"]


class AdminListUsersI(TypedDict):
    limit: int
    sort: LocalUserSortType | LocalUserSortType_Opts
    page_cursor: PaginationCursor
    banned_only: bool


class BlockPerson(TypedDict):
    block: bool
    person_id: PersonId


class CaptchaResponse(TypedDict):
    uuid: str
    wav: str
    png: str


class GetCaptchaResponse(TypedDict):
    ok: CaptchaResponse


class DeleteAccount(TypedDict):
    delete_content: bool
    totp_2fa_token: NotRequired["str | None"]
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
    show_person_votes: bool
    hide_posts_with_media: bool
    auto_mark_fetched_posts_as_read: bool
    show_upvote_percentage: bool
    show_downvotes: VoteShow | VoteShow_Opts
    show_upvotes: bool
    show_score: bool
    collapse_bot_comments: bool
    private_messages_enabled: bool
    animated_images_enabled: bool
    infinite_scroll_enabled: bool
    open_links_in_new_tab: bool
    blocking_keywords: list[str]
    discussion_languages: list["LanguageId"]
    show_read_posts: bool
    show_bot_accounts: bool
    bot_account: bool
    send_notifications_to_email: bool
    low_bandwidth_mode: LowBandwidthMode | LowBandwidthMode_Opts
    show_media: bool
    show_avatars: bool
    matrix_user_id: str
    bio: str
    display_name: str
    interface_language: str
    default_comment_sort_type: CommentSortType | CommentSortType_Opts
    default_items_per_page: int
    default_post_time_range_seconds: int
    default_post_sort_type: PostSortType | PostSortType_Opts
    post_listing_mode: PostListingMode | PostListingMode_Opts
    default_listing_type: ListingType | ListingType_Opts
    theme: str
    blur_nsfw: bool
    show_nsfw: bool


class ChangePassword(TypedDict):
    stay_logged_in: NotRequired["bool | None"]
    totp_2fa_token: NotRequired["str | None"]
    new_password_verify: SensitiveString
    new_password: SensitiveString
    old_password: SensitiveString


class ChangeEmail(TypedDict):
    totp_2fa_token: NotRequired["str | None"]
    email: SensitiveString
    old_password: SensitiveString


class Notification(TypedDict):
    creator_id: PersonId
    modlog_id: NotRequired["ModlogId | None"]
    private_message_id: NotRequired["PrivateMessageId | None"]
    post_id: NotRequired["PostId | None"]
    kind: NotificationType | NotificationType_Opts
    published_at: str
    read: bool
    comment_id: NotRequired["CommentId | None"]
    recipient_id: PersonId
    id: NotificationId


class NotificationView(TypedDict):
    data: NotificationData
    notification: Notification


class PagedResponse_NotificationView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["NotificationView"]


class ListNotificationsI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    creator_id: PersonId
    unread_only: bool
    type_: NotificationTypeFilter | NotificationTypeFilter_Opts


class VerifyEmail(TypedDict):
    token: str


class ResendVerificationEmail(TypedDict):
    email: SensitiveString


class ListPersonSavedI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    search_term: str
    type_: PersonContentType | PersonContentType_Opts


class ListPersonReadI(TypedDict):
    limit: int
    page_cursor: PaginationCursor


class ListPersonHiddenI(TypedDict):
    limit: int
    page_cursor: PaginationCursor


class ListPersonLikedI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    like_type: LikeType | LikeType_Opts
    type_: PersonContentType | PersonContentType_Opts


class AddAdminResponse(TypedDict):
    admins: list["PersonView"]


class AddAdmin(TypedDict):
    added: bool
    person_id: PersonId


class RegistrationApplication(TypedDict):
    updated_at: NotRequired["str | None"]
    published_at: str
    deny_reason: NotRequired["str | None"]
    admin_id: NotRequired["PersonId | None"]
    answer: str
    local_user_id: LocalUserId
    id: RegistrationApplicationId


class RegistrationApplicationView(TypedDict):
    admin: NotRequired["Person | None"]
    creator: Person
    creator_local_user: LocalUser
    registration_application: RegistrationApplication


class PagedResponse_RegistrationApplicationView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["RegistrationApplicationView"]


class ListRegistrationApplicationsI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    unread_only: bool


class RegistrationApplicationResponse(TypedDict):
    registration_application: RegistrationApplicationView


class ApproveRegistrationApplication(TypedDict):
    deny_reason: NotRequired["str | None"]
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
    updated_at: NotRequired["str | None"]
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
    keywords: NotRequired["list[str] | None"]
    alt_text: NotRequired["str | None"]
    image_url: NotRequired["DbUrl | None"]
    shortcode: NotRequired["str | None"]
    category: NotRequired["str | None"]
    id: CustomEmojiId


class DeleteCustomEmoji(TypedDict):
    id: CustomEmojiId


class ListCustomEmojisResponse(TypedDict):
    custom_emojis: list["CustomEmojiView"]


class ListCustomEmojisI(TypedDict):
    category: str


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
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["Tagline"]


class ListTaglinesI(TypedDict):
    limit: int
    page_cursor: PaginationCursor


class CreateCommunityTag(TypedDict):
    color: NotRequired["TagColor | TagColor_Opts | None"]
    summary: NotRequired["str | None"]
    display_name: NotRequired["str | None"]
    name: str
    community_id: CommunityId


class EditCommunityTag(TypedDict):
    color: NotRequired["TagColor | TagColor_Opts | None"]
    summary: NotRequired["str | None"]
    display_name: NotRequired["str | None"]
    tag_id: CommunityTagId


class DeleteCommunityTag(TypedDict):
    delete: bool
    tag_id: CommunityTagId


class CreateOAuthProvider(TypedDict):
    username_claim: NotRequired["str | None"]
    enabled: NotRequired["bool | None"]
    use_pkce: NotRequired["bool | None"]
    account_linking_enabled: NotRequired["bool | None"]
    auto_verify_email: NotRequired["bool | None"]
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
    username_claim: NotRequired["str | None"]
    enabled: NotRequired["bool | None"]
    use_pkce: NotRequired["bool | None"]
    account_linking_enabled: NotRequired["bool | None"]
    auto_verify_email: NotRequired["bool | None"]
    scopes: NotRequired["str | None"]
    client_secret: NotRequired["str | None"]
    id_claim: NotRequired["str | None"]
    userinfo_endpoint: NotRequired["str | None"]
    token_endpoint: NotRequired["str | None"]
    authorization_endpoint: NotRequired["str | None"]
    display_name: NotRequired["str | None"]
    id: OAuthProviderId


class DeleteOAuthProvider(TypedDict):
    id: OAuthProviderId


class AuthenticateWithOauth(TypedDict):
    stay_logged_in: NotRequired["bool | None"]
    totp_2fa_token: NotRequired["str | None"]
    pkce_code_verifier: NotRequired["str | None"]
    answer: NotRequired["str | None"]
    username: NotRequired["str | None"]
    show_nsfw: NotRequired["bool | None"]
    redirect_uri: str
    oauth_provider_id: OAuthProviderId
    code: str


class FederationQueueState(TypedDict):
    last_retry_at: NotRequired["str | None"]
    fail_count: int
    last_successful_published_time_at: NotRequired["str | None"]
    last_successful_id: NotRequired["ActivityId | None"]
    instance_id: InstanceId


class FederationBlockList(TypedDict):
    expires_at: NotRequired["str | None"]
    updated_at: NotRequired["str | None"]
    published_at: str


class FederationAllowList(TypedDict):
    updated_at: NotRequired["str | None"]
    published_at: str


class FederatedInstanceView(TypedDict):
    allowed: NotRequired["FederationAllowList | None"]
    blocked: NotRequired["FederationBlockList | None"]
    queue_state: NotRequired["FederationQueueState | None"]
    site: NotRequired["Site | None"]
    instance: Instance


class PagedResponse_FederatedInstanceView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["FederatedInstanceView"]


class GetFederatedInstancesI(TypedDict):
    limit: NotRequired["int | None"]
    page_cursor: NotRequired["PaginationCursor | None"]
    kind: GetFederatedInstancesKind | GetFederatedInstancesKind_Opts
    domain_filter: NotRequired["str | None"]


class PagedResponse_ReportCombinedView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["ReportCombinedView"]


class ListReportsI(TypedDict):
    my_reports_only: bool
    show_community_rule_violations: bool
    limit: int
    page_cursor: PaginationCursor
    sort: ReportSortType | ReportSortType_Opts
    community_id: CommunityId
    post_id: PostId
    type_: ReportType | ReportType_Opts
    unresolved_only: bool


class UserBlockInstanceCommunitiesParams(TypedDict):
    block: bool
    instance_id: InstanceId


class UserBlockInstancePersonsParams(TypedDict):
    block: bool
    instance_id: InstanceId


class AdminBlockInstanceParams(TypedDict):
    expires_at: NotRequired["int | None"]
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
    sidebar: NotRequired["str | None"]
    summary: NotRequired["str | None"]
    title: NotRequired["str | None"]
    name: str


class EditMultiCommunity(TypedDict):
    deleted: NotRequired["bool | None"]
    sidebar: NotRequired["str | None"]
    summary: NotRequired["str | None"]
    title: NotRequired["str | None"]
    id: MultiCommunityId


class GetMultiCommunityResponse(TypedDict):
    communities: list["CommunityView"]
    multi_community_view: MultiCommunityView


class GetMultiCommunityI(TypedDict):
    name: str
    id: MultiCommunityId


class CreateOrDeleteMultiCommunityEntry(TypedDict):
    community_id: CommunityId
    id: MultiCommunityId


class PagedResponse_MultiCommunityView_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["MultiCommunityView"]


class ListMultiCommunitiesI(TypedDict):
    limit: int
    page_cursor: PaginationCursor
    search_title_only: bool
    search_term: str
    time_range_seconds: int
    creator_id: PersonId
    sort: MultiCommunitySortType | MultiCommunitySortType_Opts
    type_: MultiCommunityListingType | MultiCommunityListingType_Opts


class FollowMultiCommunity(TypedDict):
    follow: bool
    multi_community_id: MultiCommunityId


class EditCommunityNotifications(TypedDict):
    mode: CommunityNotificationsMode | CommunityNotificationsMode_Opts
    community_id: CommunityId


class EditPostNotifications(TypedDict):
    mode: PostNotificationsMode | PostNotificationsMode_Opts
    post_id: PostId


class LocalUserInvite(TypedDict):
    published_at: str
    expires_at: NotRequired["str | None"]
    uses_count: int
    max_uses: NotRequired["int | None"]
    token: str
    id: InvitationId


class CreateInvitationResponse(TypedDict):
    invite: LocalUserInvite


class CreateInvitation(TypedDict):
    expires_at: str
    max_uses: int


class RevokeInvitation(TypedDict):
    token: str


class PagedResponse_LocalUserInvite_(TypedDict):
    prev_page: NotRequired["PaginationCursor | None"]
    next_page: NotRequired["PaginationCursor | None"]
    items: list["LocalUserInvite"]


class ListInvitationsI(TypedDict):
    limit: int
    page_cursor: PaginationCursor


class NodeInfoSoftware(TypedDict):
    homepage: str
    repository: str
    version: str
    name: str


class NodeInfoUsers(TypedDict):
    activeMonth: int
    activeHalfyear: int
    total: int


class NodeInfoUsage(TypedDict):
    localComments: int
    localPosts: int
    users: NodeInfoUsers


class NodeInfoServices(TypedDict):
    outbound: list[str]
    inbound: list[str]


class NodeInfo(TypedDict):
    metadata: dict[str, Any]
    services: NodeInfoServices
    openRegistrations: bool
    usage: NodeInfoUsage
    protocols: list[str]
    software: NodeInfoSoftware
    version: str
