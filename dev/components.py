from __future__ import annotations

import schemas
from base import BaseComponent


class PostImageRequest(BaseComponent):
    def __init__(self, data: schemas.PostImageRequest) -> None:
        self.image = data.get("image")


class Site(BaseComponent):
    def __init__(self, data: schemas.Site) -> None:
        self.name = data.get("name")
        self.summary = data.get("summary")
        self.instance_id = data.get("instance_id")
        self.ap_id = data.get("ap_id")
        self.icon = data.get("icon")
        self.sidebar = data.get("sidebar")
        self.id = data.get("id")
        self.last_refreshed_at = data.get("last_refreshed_at")
        self.content_warning = data.get("content_warning")
        self.banner = data.get("banner")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.inbox_url = data.get("inbox_url")


class LocalSite(BaseComponent):
    def __init__(self, data: schemas.LocalSite) -> None:
        self.users_active_week = data.get("users_active_week")
        self.legal_information = data.get("legal_information")
        self.oauth_registration = data.get("oauth_registration")
        self.users_active_half_year = data.get("users_active_half_year")
        self.default_post_listing_type = data.get("default_post_listing_type")
        self.default_comment_upvotes = data.get("default_comment_upvotes")
        self.image_max_banner_size = data.get("image_max_banner_size")
        self.image_max_thumbnail_size = data.get("image_max_thumbnail_size")
        self.default_post_upvotes = data.get("default_post_upvotes")
        self.nsfw_content_disallowed = data.get("nsfw_content_disallowed")
        self.user_retention_month_percent = data.get("user_retention_month_percent")
        self.site_id = data.get("site_id")
        self.max_invites_per_user_allowed = data.get("max_invites_per_user_allowed")
        self.default_comment_downvotes = data.get("default_comment_downvotes")
        self.default_items_per_page = data.get("default_items_per_page")
        self.image_proxy_bypass_domains = data.get("image_proxy_bypass_domains")
        self.users_active_month = data.get("users_active_month")
        self.image_upload_timeout_seconds = data.get("image_upload_timeout_seconds")
        self.email_verification_required = data.get("email_verification_required")
        self.federation_enabled = data.get("federation_enabled")
        self.private_instance = data.get("private_instance")
        self.id = data.get("id")
        self.suggested_multi_community_id = data.get("suggested_multi_community_id")
        self.email_notifications_disabled = data.get("email_notifications_disabled")
        self.reports_email_admins = data.get("reports_email_admins")
        self.site_setup = data.get("site_setup")
        self.total_posts = data.get("total_posts")
        self.image_max_upload_size = data.get("image_max_upload_size")
        self.default_comment_sort_type = data.get("default_comment_sort_type")
        self.users_active_day = data.get("users_active_day")
        self.registration_mode = data.get("registration_mode")
        self.application_question = data.get("application_question")
        self.default_theme = data.get("default_theme")
        self.image_max_avatar_size = data.get("image_max_avatar_size")
        self.local_comments = data.get("local_comments")
        self.image_allow_video_uploads = data.get("image_allow_video_uploads")
        self.published_at = data.get("published_at")
        self.default_post_time_range_seconds = data.get("default_post_time_range_seconds")
        self.updated_at = data.get("updated_at")
        self.default_post_downvotes = data.get("default_post_downvotes")
        self.user_retention_half_year_percent = data.get("user_retention_half_year_percent")
        self.linked_instances = data.get("linked_instances")
        self.total_communities = data.get("total_communities")
        self.local_posts = data.get("local_posts")
        self.application_email_admins = data.get("application_email_admins")
        self.total_users = data.get("total_users")
        self.local_communities = data.get("local_communities")
        self.community_creation_admin_only = data.get("community_creation_admin_only")
        self.slur_filter_regex = data.get("slur_filter_regex")
        self.total_comments = data.get("total_comments")
        self.image_upload_disabled = data.get("image_upload_disabled")
        self.banned_users_percent = data.get("banned_users_percent")
        self.local_users = data.get("local_users")
        self.default_post_sort_type = data.get("default_post_sort_type")
        self.image_mode = data.get("image_mode")
        self.federation_signed_fetch = data.get("federation_signed_fetch")
        self.default_post_listing_mode = data.get("default_post_listing_mode")


class LocalSiteRateLimit(BaseComponent):
    def __init__(self, data: schemas.LocalSiteRateLimit) -> None:
        self.search_interval_seconds = data.get("search_interval_seconds")
        self.image_max_requests = data.get("image_max_requests")
        self.message_max_requests = data.get("message_max_requests")
        self.resend_verification_email_interval_seconds = data.get("resend_verification_email_interval_seconds")
        self.message_interval_seconds = data.get("message_interval_seconds")
        self.import_user_settings_interval_seconds = data.get("import_user_settings_interval_seconds")
        self.post_max_requests = data.get("post_max_requests")
        self.register_max_requests = data.get("register_max_requests")
        self.resend_verification_email_max_requests = data.get("resend_verification_email_max_requests")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.local_site_id = data.get("local_site_id")
        self.import_user_settings_max_requests = data.get("import_user_settings_max_requests")
        self.search_max_requests = data.get("search_max_requests")
        self.comment_interval_seconds = data.get("comment_interval_seconds")
        self.register_interval_seconds = data.get("register_interval_seconds")
        self.post_interval_seconds = data.get("post_interval_seconds")
        self.image_interval_seconds = data.get("image_interval_seconds")
        self.comment_max_requests = data.get("comment_max_requests")


class Instance(BaseComponent):
    def __init__(self, data: schemas.Instance) -> None:
        self.software = data.get("software")
        self.id = data.get("id")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.domain = data.get("domain")
        self.version = data.get("version")


class SiteView(BaseComponent):
    def __init__(self, data: schemas.SiteView) -> None:
        self.local_site = data.get("local_site")
        self.instance = data.get("instance")
        self.site = data.get("site")
        self.local_site_rate_limit = data.get("local_site_rate_limit")


class Person(BaseComponent):
    def __init__(self, data: schemas.Person) -> None:
        self.display_name = data.get("display_name")
        self.deleted = data.get("deleted")
        self.avatar = data.get("avatar")
        self.name = data.get("name")
        self.ap_id = data.get("ap_id")
        self.matrix_user_id = data.get("matrix_user_id")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.post_count = data.get("post_count")
        self.bio = data.get("bio")
        self.comment_count = data.get("comment_count")
        self.local = data.get("local")
        self.instance_id = data.get("instance_id")
        self.bot_account = data.get("bot_account")
        self.id = data.get("id")
        self.last_refreshed_at = data.get("last_refreshed_at")
        self.banner = data.get("banner")


class PersonActions(BaseComponent):
    def __init__(self, data: schemas.PersonActions) -> None:
        self.noted_at = data.get("noted_at")
        self.voted_at = data.get("voted_at")
        self.blocked_at = data.get("blocked_at")
        self.upvotes = data.get("upvotes")
        self.downvotes = data.get("downvotes")
        self.note = data.get("note")


class CommunityActions(BaseComponent):
    def __init__(self, data: schemas.CommunityActions) -> None:
        self.follow_state = data.get("follow_state")
        self.received_ban_at = data.get("received_ban_at")
        self.notifications = data.get("notifications")
        self.ban_expires_at = data.get("ban_expires_at")
        self.blocked_at = data.get("blocked_at")
        self.became_moderator_at = data.get("became_moderator_at")
        self.followed_at = data.get("followed_at")


class PersonView(BaseComponent):
    def __init__(self, data: schemas.PersonView) -> None:
        self.person = data.get("person")
        self.ban_expires_at = data.get("ban_expires_at")
        self.is_admin = data.get("is_admin")
        self.person_actions = data.get("person_actions")
        self.banned = data.get("banned")
        self.community_actions = data.get("community_actions")


class Language(BaseComponent):
    def __init__(self, data: schemas.Language) -> None:
        self.usage_in_local_comments_percent = data.get("usage_in_local_comments_percent")
        self.code = data.get("code")
        self.id = data.get("id")
        self.name = data.get("name")
        self.usage_in_local_posts_percent = data.get("usage_in_local_posts_percent")


class Tagline(BaseComponent):
    def __init__(self, data: schemas.Tagline) -> None:
        self.content = data.get("content")
        self.published_at = data.get("published_at")
        self.id = data.get("id")
        self.updated_at = data.get("updated_at")


class PublicOAuthProvider(BaseComponent):
    def __init__(self, data: schemas.PublicOAuthProvider) -> None:
        self.display_name = data.get("display_name")
        self.id = data.get("id")
        self.client_id = data.get("client_id")
        self.authorization_endpoint = data.get("authorization_endpoint")
        self.use_pkce = data.get("use_pkce")
        self.scopes = data.get("scopes")


class AdminOAuthProvider(BaseComponent):
    def __init__(self, data: schemas.AdminOAuthProvider) -> None:
        self.display_name = data.get("display_name")
        self.client_id = data.get("client_id")
        self.auto_verify_email = data.get("auto_verify_email")
        self.issuer = data.get("issuer")
        self.account_linking_enabled = data.get("account_linking_enabled")
        self.id_claim = data.get("id_claim")
        self.userinfo_endpoint = data.get("userinfo_endpoint")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.enabled = data.get("enabled")
        self.use_pkce = data.get("use_pkce")
        self.id = data.get("id")
        self.username_claim = data.get("username_claim")
        self.authorization_endpoint = data.get("authorization_endpoint")
        self.token_endpoint = data.get("token_endpoint")
        self.scopes = data.get("scopes")


class LocalSiteUrlBlocklist(BaseComponent):
    def __init__(self, data: schemas.LocalSiteUrlBlocklist) -> None:
        self.url = data.get("url")
        self.published_at = data.get("published_at")
        self.id = data.get("id")
        self.updated_at = data.get("updated_at")


class PluginMetadata(BaseComponent):
    def __init__(self, data: schemas.PluginMetadata) -> None:
        self.url = data.get("url")
        self.description = data.get("description")
        self.name = data.get("name")


class GetSiteResponse(BaseComponent):
    def __init__(self, data: schemas.GetSiteResponse) -> None:
        self.admins = data.get("admins")
        self.all_languages = data.get("all_languages")
        self.admin_oauth_providers = data.get("admin_oauth_providers")
        self.site_view = data.get("site_view")
        self.tagline = data.get("tagline")
        self.version = data.get("version")
        self.active_plugins = data.get("active_plugins")
        self.oauth_providers = data.get("oauth_providers")
        self.last_application_duration_seconds = data.get("last_application_duration_seconds")
        self.captcha_enabled = data.get("captcha_enabled")
        self.blocked_urls = data.get("blocked_urls")
        self.discussion_languages = data.get("discussion_languages")


class SiteResponse(BaseComponent):
    def __init__(self, data: schemas.SiteResponse) -> None:
        self.site_view = data.get("site_view")


class CreateSite(BaseComponent):
    def __init__(self, data: schemas.CreateSite) -> None:
        self.rate_limit_image_max_requests = data.get("rate_limit_image_max_requests")
        self.rate_limit_post_interval_seconds = data.get("rate_limit_post_interval_seconds")
        self.name = data.get("name")
        self.legal_information = data.get("legal_information")
        self.rate_limit_import_user_settings_interval_seconds = data.get("rate_limit_import_user_settings_interval_seconds")
        self.oauth_registration = data.get("oauth_registration")
        self.default_post_listing_type = data.get("default_post_listing_type")
        self.rate_limit_post_max_requests = data.get("rate_limit_post_max_requests")
        self.sidebar = data.get("sidebar")
        self.default_comment_upvotes = data.get("default_comment_upvotes")
        self.image_max_banner_size = data.get("image_max_banner_size")
        self.image_max_thumbnail_size = data.get("image_max_thumbnail_size")
        self.default_post_upvotes = data.get("default_post_upvotes")
        self.nsfw_content_disallowed = data.get("nsfw_content_disallowed")
        self.rate_limit_message_interval_seconds = data.get("rate_limit_message_interval_seconds")
        self.rate_limit_message_max_requests = data.get("rate_limit_message_max_requests")
        self.max_invites_per_user_allowed = data.get("max_invites_per_user_allowed")
        self.rate_limit_resend_verification_email_max_requests = data.get("rate_limit_resend_verification_email_max_requests")
        self.default_comment_downvotes = data.get("default_comment_downvotes")
        self.default_items_per_page = data.get("default_items_per_page")
        self.image_proxy_bypass_domains = data.get("image_proxy_bypass_domains")
        self.summary = data.get("summary")
        self.image_upload_timeout_seconds = data.get("image_upload_timeout_seconds")
        self.email_verification_required = data.get("email_verification_required")
        self.federation_enabled = data.get("federation_enabled")
        self.private_instance = data.get("private_instance")
        self.rate_limit_comment_interval_seconds = data.get("rate_limit_comment_interval_seconds")
        self.suggested_multi_community_id = data.get("suggested_multi_community_id")
        self.default_post_listing_mode = data.get("default_post_listing_mode")
        self.reports_email_admins = data.get("reports_email_admins")
        self.email_notifications_disabled = data.get("email_notifications_disabled")
        self.discussion_languages = data.get("discussion_languages")
        self.image_max_upload_size = data.get("image_max_upload_size")
        self.default_comment_sort_type = data.get("default_comment_sort_type")
        self.registration_mode = data.get("registration_mode")
        self.rate_limit_register_interval_seconds = data.get("rate_limit_register_interval_seconds")
        self.rate_limit_image_interval_seconds = data.get("rate_limit_image_interval_seconds")
        self.rate_limit_search_interval_seconds = data.get("rate_limit_search_interval_seconds")
        self.default_theme = data.get("default_theme")
        self.image_max_avatar_size = data.get("image_max_avatar_size")
        self.rate_limit_register_max_requests = data.get("rate_limit_register_max_requests")
        self.image_allow_video_uploads = data.get("image_allow_video_uploads")
        self.content_warning = data.get("content_warning")
        self.rate_limit_resend_verification_email_interval_seconds = data.get("rate_limit_resend_verification_email_interval_seconds")
        self.rate_limit_comment_max_requests = data.get("rate_limit_comment_max_requests")
        self.default_post_time_range_seconds = data.get("default_post_time_range_seconds")
        self.default_post_downvotes = data.get("default_post_downvotes")
        self.rate_limit_search_max_requests = data.get("rate_limit_search_max_requests")
        self.application_email_admins = data.get("application_email_admins")
        self.community_creation_admin_only = data.get("community_creation_admin_only")
        self.slur_filter_regex = data.get("slur_filter_regex")
        self.image_upload_disabled = data.get("image_upload_disabled")
        self.default_post_sort_type = data.get("default_post_sort_type")
        self.application_question = data.get("application_question")
        self.image_mode = data.get("image_mode")
        self.federation_signed_fetch = data.get("federation_signed_fetch")
        self.rate_limit_import_user_settings_max_requests = data.get("rate_limit_import_user_settings_max_requests")


class EditSite(BaseComponent):
    def __init__(self, data: schemas.EditSite) -> None:
        self.rate_limit_image_max_requests = data.get("rate_limit_image_max_requests")
        self.rate_limit_post_interval_seconds = data.get("rate_limit_post_interval_seconds")
        self.name = data.get("name")
        self.legal_information = data.get("legal_information")
        self.rate_limit_import_user_settings_interval_seconds = data.get("rate_limit_import_user_settings_interval_seconds")
        self.oauth_registration = data.get("oauth_registration")
        self.default_post_listing_type = data.get("default_post_listing_type")
        self.rate_limit_post_max_requests = data.get("rate_limit_post_max_requests")
        self.sidebar = data.get("sidebar")
        self.default_comment_upvotes = data.get("default_comment_upvotes")
        self.image_max_banner_size = data.get("image_max_banner_size")
        self.image_max_thumbnail_size = data.get("image_max_thumbnail_size")
        self.default_post_upvotes = data.get("default_post_upvotes")
        self.nsfw_content_disallowed = data.get("nsfw_content_disallowed")
        self.rate_limit_message_interval_seconds = data.get("rate_limit_message_interval_seconds")
        self.rate_limit_message_max_requests = data.get("rate_limit_message_max_requests")
        self.max_invites_per_user_allowed = data.get("max_invites_per_user_allowed")
        self.rate_limit_resend_verification_email_max_requests = data.get("rate_limit_resend_verification_email_max_requests")
        self.default_comment_downvotes = data.get("default_comment_downvotes")
        self.default_items_per_page = data.get("default_items_per_page")
        self.image_proxy_bypass_domains = data.get("image_proxy_bypass_domains")
        self.summary = data.get("summary")
        self.image_upload_timeout_seconds = data.get("image_upload_timeout_seconds")
        self.email_verification_required = data.get("email_verification_required")
        self.federation_enabled = data.get("federation_enabled")
        self.private_instance = data.get("private_instance")
        self.rate_limit_comment_interval_seconds = data.get("rate_limit_comment_interval_seconds")
        self.suggested_multi_community_id = data.get("suggested_multi_community_id")
        self.default_post_listing_mode = data.get("default_post_listing_mode")
        self.email_notifications_disabled = data.get("email_notifications_disabled")
        self.reports_email_admins = data.get("reports_email_admins")
        self.discussion_languages = data.get("discussion_languages")
        self.image_max_upload_size = data.get("image_max_upload_size")
        self.default_comment_sort_type = data.get("default_comment_sort_type")
        self.registration_mode = data.get("registration_mode")
        self.rate_limit_register_interval_seconds = data.get("rate_limit_register_interval_seconds")
        self.rate_limit_image_interval_seconds = data.get("rate_limit_image_interval_seconds")
        self.rate_limit_search_interval_seconds = data.get("rate_limit_search_interval_seconds")
        self.default_theme = data.get("default_theme")
        self.image_max_avatar_size = data.get("image_max_avatar_size")
        self.rate_limit_register_max_requests = data.get("rate_limit_register_max_requests")
        self.image_allow_video_uploads = data.get("image_allow_video_uploads")
        self.content_warning = data.get("content_warning")
        self.rate_limit_resend_verification_email_interval_seconds = data.get("rate_limit_resend_verification_email_interval_seconds")
        self.rate_limit_comment_max_requests = data.get("rate_limit_comment_max_requests")
        self.default_post_time_range_seconds = data.get("default_post_time_range_seconds")
        self.default_post_downvotes = data.get("default_post_downvotes")
        self.rate_limit_search_max_requests = data.get("rate_limit_search_max_requests")
        self.application_email_admins = data.get("application_email_admins")
        self.community_creation_admin_only = data.get("community_creation_admin_only")
        self.slur_filter_regex = data.get("slur_filter_regex")
        self.image_upload_disabled = data.get("image_upload_disabled")
        self.default_post_sort_type = data.get("default_post_sort_type")
        self.application_question = data.get("application_question")
        self.image_mode = data.get("image_mode")
        self.federation_signed_fetch = data.get("federation_signed_fetch")
        self.rate_limit_import_user_settings_max_requests = data.get("rate_limit_import_user_settings_max_requests")
        self.blocked_urls = data.get("blocked_urls")


class GenerateTotpSecretResponse(BaseComponent):
    def __init__(self, data: schemas.GenerateTotpSecretResponse) -> None:
        self.totp_secret_url = data.get("totp_secret_url")


class LocalUser(BaseComponent):
    def __init__(self, data: schemas.LocalUser) -> None:
        self.show_person_votes = data.get("show_person_votes")
        self.show_nsfw = data.get("show_nsfw")
        self.hide_posts_with_media = data.get("hide_posts_with_media")
        self.collapse_bot_comments = data.get("collapse_bot_comments")
        self.show_media = data.get("show_media")
        self.open_links_in_new_tab = data.get("open_links_in_new_tab")
        self.default_items_per_page = data.get("default_items_per_page")
        self.private_messages_enabled = data.get("private_messages_enabled")
        self.accepted_application = data.get("accepted_application")
        self.show_read_posts = data.get("show_read_posts")
        self.show_bot_accounts = data.get("show_bot_accounts")
        self.default_listing_type = data.get("default_listing_type")
        self.id = data.get("id")
        self.show_score = data.get("show_score")
        self.last_donation_notification_at = data.get("last_donation_notification_at")
        self.show_upvote_percentage = data.get("show_upvote_percentage")
        self.infinite_scroll_enabled = data.get("infinite_scroll_enabled")
        self.default_comment_sort_type = data.get("default_comment_sort_type")
        self.invited_by_local_user_id = data.get("invited_by_local_user_id")
        self.show_avatars = data.get("show_avatars")
        self.email_verified = data.get("email_verified")
        self.interface_language = data.get("interface_language")
        self.post_listing_mode = data.get("post_listing_mode")
        self.default_post_time_range_seconds = data.get("default_post_time_range_seconds")
        self.show_downvotes = data.get("show_downvotes")
        self.auto_mark_fetched_posts_as_read = data.get("auto_mark_fetched_posts_as_read")
        self.email = data.get("email")
        self.show_upvotes = data.get("show_upvotes")
        self.blur_nsfw = data.get("blur_nsfw")
        self.animated_images_enabled = data.get("animated_images_enabled")
        self.admin = data.get("admin")
        self.theme = data.get("theme")
        self.default_post_sort_type = data.get("default_post_sort_type")
        self.low_bandwidth_mode = data.get("low_bandwidth_mode")
        self.person_id = data.get("person_id")
        self.send_notifications_to_email = data.get("send_notifications_to_email")
        self.totp_2fa_enabled = data.get("totp_2fa_enabled")


class LocalUserView(BaseComponent):
    def __init__(self, data: schemas.LocalUserView) -> None:
        self.person = data.get("person")
        self.local_user = data.get("local_user")
        self.banned = data.get("banned")
        self.ban_expires_at = data.get("ban_expires_at")


class Community(BaseComponent):
    def __init__(self, data: schemas.Community) -> None:
        self.deleted = data.get("deleted")
        self.users_active_week = data.get("users_active_week")
        self.name = data.get("name")
        self.subscribers = data.get("subscribers")
        self.visibility = data.get("visibility")
        self.users_active_half_year = data.get("users_active_half_year")
        self.post_upvotes = data.get("post_upvotes")
        self.comments = data.get("comments")
        self.sidebar = data.get("sidebar")
        self.comment_upvotes = data.get("comment_upvotes")
        self.removed = data.get("removed")
        self.report_count = data.get("report_count")
        self.local_removed = data.get("local_removed")
        self.local = data.get("local")
        self.summary = data.get("summary")
        self.users_active_month = data.get("users_active_month")
        self.id = data.get("id")
        self.subscribers_local = data.get("subscribers_local")
        self.banner = data.get("banner")
        self.users_active_day = data.get("users_active_day")
        self.unresolved_report_count = data.get("unresolved_report_count")
        self.posts = data.get("posts")
        self.post_downvotes = data.get("post_downvotes")
        self.comment_downvotes = data.get("comment_downvotes")
        self.ap_id = data.get("ap_id")
        self.title = data.get("title")
        self.nsfw = data.get("nsfw")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.posting_restricted_to_mods = data.get("posting_restricted_to_mods")
        self.icon = data.get("icon")
        self.instance_id = data.get("instance_id")
        self.last_refreshed_at = data.get("last_refreshed_at")


class CommunityFollowerView(BaseComponent):
    def __init__(self, data: schemas.CommunityFollowerView) -> None:
        self.community = data.get("community")
        self.follower = data.get("follower")


class CommunityModeratorView(BaseComponent):
    def __init__(self, data: schemas.CommunityModeratorView) -> None:
        self.community = data.get("community")
        self.moderator = data.get("moderator")


class MultiCommunity(BaseComponent):
    def __init__(self, data: schemas.MultiCommunity) -> None:
        self.deleted = data.get("deleted")
        self.name = data.get("name")
        self.subscribers = data.get("subscribers")
        self.ap_id = data.get("ap_id")
        self.sidebar = data.get("sidebar")
        self.title = data.get("title")
        self.communities = data.get("communities")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.local = data.get("local")
        self.creator_id = data.get("creator_id")
        self.summary = data.get("summary")
        self.instance_id = data.get("instance_id")
        self.id = data.get("id")
        self.last_refreshed_at = data.get("last_refreshed_at")
        self.subscribers_local = data.get("subscribers_local")


class MultiCommunityView(BaseComponent):
    def __init__(self, data: schemas.MultiCommunityView) -> None:
        self.follow_state = data.get("follow_state")
        self.multi = data.get("multi")
        self.owner = data.get("owner")


class MyUserInfo(BaseComponent):
    def __init__(self, data: schemas.MyUserInfo) -> None:
        self.follows = data.get("follows")
        self.community_blocks = data.get("community_blocks")
        self.instance_communities_blocks = data.get("instance_communities_blocks")
        self.keyword_blocks = data.get("keyword_blocks")
        self.my_feed_token = data.get("my_feed_token")
        self.local_user_view = data.get("local_user_view")
        self.multi_community_follows = data.get("multi_community_follows")
        self.person_blocks = data.get("person_blocks")
        self.instance_persons_blocks = data.get("instance_persons_blocks")
        self.moderates = data.get("moderates")
        self.discussion_languages = data.get("discussion_languages")


class SuccessResponse(BaseComponent):
    def __init__(self, data: schemas.SuccessResponse) -> None:
        self.success = data.get("success")


class UserSettingsBackup(BaseComponent):
    def __init__(self, data: schemas.UserSettingsBackup) -> None:
        self.display_name = data.get("display_name")
        self.avatar = data.get("avatar")
        self.discussion_languages = data.get("discussion_languages")
        self.matrix_id = data.get("matrix_id")
        self.blocked_instances_communities = data.get("blocked_instances_communities")
        self.blocked_instances_persons = data.get("blocked_instances_persons")
        self.blocked_users = data.get("blocked_users")
        self.blocking_keywords = data.get("blocking_keywords")
        self.followed_communities = data.get("followed_communities")
        self.blocked_communities = data.get("blocked_communities")
        self.bio = data.get("bio")
        self.settings = data.get("settings")
        self.bot_account = data.get("bot_account")
        self.banner = data.get("banner")
        self.saved_comments = data.get("saved_comments")
        self.saved_posts = data.get("saved_posts")


class LoginToken(BaseComponent):
    def __init__(self, data: schemas.LoginToken) -> None:
        self.ip = data.get("ip")
        self.published_at = data.get("published_at")
        self.user_agent = data.get("user_agent")
        self.user_id = data.get("user_id")


class ListLoginsResponse(BaseComponent):
    def __init__(self, data: schemas.ListLoginsResponse) -> None:
        self.logins = data.get("logins")


class LocalImage(BaseComponent):
    def __init__(self, data: schemas.LocalImage) -> None:
        self.person_id = data.get("person_id")
        self.pictrs_alias = data.get("pictrs_alias")
        self.published_at = data.get("published_at")
        self.thumbnail_for_post_id = data.get("thumbnail_for_post_id")


class Post(BaseComponent):
    def __init__(self, data: schemas.Post) -> None:
        self.deleted = data.get("deleted")
        self.federation_pending = data.get("federation_pending")
        self.name = data.get("name")
        self.embed_video_width = data.get("embed_video_width")
        self.comments = data.get("comments")
        self.community_id = data.get("community_id")
        self.alt_text = data.get("alt_text")
        self.upvotes = data.get("upvotes")
        self.removed = data.get("removed")
        self.report_count = data.get("report_count")
        self.score = data.get("score")
        self.embed_video_url = data.get("embed_video_url")
        self.local = data.get("local")
        self.scheduled_publish_time_at = data.get("scheduled_publish_time_at")
        self.creator_id = data.get("creator_id")
        self.id = data.get("id")
        self.body = data.get("body")
        self.url_content_type = data.get("url_content_type")
        self.unresolved_report_count = data.get("unresolved_report_count")
        self.ap_id = data.get("ap_id")
        self.language_id = data.get("language_id")
        self.nsfw = data.get("nsfw")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.embed_title = data.get("embed_title")
        self.newest_comment_time_at = data.get("newest_comment_time_at")
        self.locked = data.get("locked")
        self.embed_description = data.get("embed_description")
        self.featured_local = data.get("featured_local")
        self.featured_community = data.get("featured_community")
        self.thumbnail_url = data.get("thumbnail_url")
        self.embed_video_height = data.get("embed_video_height")
        self.url = data.get("url")
        self.downvotes = data.get("downvotes")


class LocalImageView(BaseComponent):
    def __init__(self, data: schemas.LocalImageView) -> None:
        self.local_image = data.get("local_image")
        self.post = data.get("post")
        self.person = data.get("person")


class PagedResponse_LocalImageView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_LocalImageView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListMediaI(BaseComponent):
    def __init__(self, data: schemas.ListMediaI) -> None:
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class DeleteImageParamsI(BaseComponent):
    def __init__(self, data: schemas.DeleteImageParamsI) -> None:
        self.filename = data.get("filename")


class EditTotpResponse(BaseComponent):
    def __init__(self, data: schemas.EditTotpResponse) -> None:
        self.enabled = data.get("enabled")


class EditTotp(BaseComponent):
    def __init__(self, data: schemas.EditTotp) -> None:
        self.enabled = data.get("enabled")
        self.old_password = data.get("old_password")
        self.totp_token = data.get("totp_token")


class Modlog(BaseComponent):
    def __init__(self, data: schemas.Modlog) -> None:
        self.reason = data.get("reason")
        self.expires_at = data.get("expires_at")
        self.bulk_action_parent_id = data.get("bulk_action_parent_id")
        self.id = data.get("id")
        self.kind = data.get("kind")
        self.published_at = data.get("published_at")
        self.is_revert = data.get("is_revert")
        self.child_count = data.get("child_count")


class Comment(BaseComponent):
    def __init__(self, data: schemas.Comment) -> None:
        self.deleted = data.get("deleted")
        self.federation_pending = data.get("federation_pending")
        self.unresolved_report_count = data.get("unresolved_report_count")
        self.distinguished = data.get("distinguished")
        self.ap_id = data.get("ap_id")
        self.language_id = data.get("language_id")
        self.upvotes = data.get("upvotes")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.removed = data.get("removed")
        self.report_count = data.get("report_count")
        self.post_id = data.get("post_id")
        self.locked = data.get("locked")
        self.score = data.get("score")
        self.local = data.get("local")
        self.creator_id = data.get("creator_id")
        self.path = data.get("path")
        self.content = data.get("content")
        self.id = data.get("id")
        self.downvotes = data.get("downvotes")
        self.child_count = data.get("child_count")


class ModlogView(BaseComponent):
    def __init__(self, data: schemas.ModlogView) -> None:
        self.target_comment = data.get("target_comment")
        self.target_instance = data.get("target_instance")
        self.target_post = data.get("target_post")
        self.target_person = data.get("target_person")
        self.target_community = data.get("target_community")
        self.modlog = data.get("modlog")
        self.moderator = data.get("moderator")


class PagedResponse_ModlogView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_ModlogView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class GetModlogI(BaseComponent):
    def __init__(self, data: schemas.GetModlogI) -> None:
        self.mod_person_id = data.get("mod_person_id")
        self.comment_id = data.get("comment_id")
        self.page_cursor = data.get("page_cursor")
        self.listing_type = data.get("listing_type")
        self.type_ = data.get("type_")
        self.limit = data.get("limit")
        self.community_id = data.get("community_id")
        self.bulk_action_parent_id = data.get("bulk_action_parent_id")
        self.other_person_id = data.get("other_person_id")
        self.show_bulk = data.get("show_bulk")
        self.post_id = data.get("post_id")


class ImageDetails(BaseComponent):
    def __init__(self, data: schemas.ImageDetails) -> None:
        self.width = data.get("width")
        self.content_type = data.get("content_type")
        self.link = data.get("link")
        self.blurhash = data.get("blurhash")
        self.height = data.get("height")


class PostActions(BaseComponent):
    def __init__(self, data: schemas.PostActions) -> None:
        self.vote_is_upvote = data.get("vote_is_upvote")
        self.notifications = data.get("notifications")
        self.read_at = data.get("read_at")
        self.voted_at = data.get("voted_at")
        self.read_comments_amount = data.get("read_comments_amount")
        self.hidden_at = data.get("hidden_at")
        self.saved_at = data.get("saved_at")
        self.read_comments_at = data.get("read_comments_at")


class CommunityTag(BaseComponent):
    def __init__(self, data: schemas.CommunityTag) -> None:
        self.display_name = data.get("display_name")
        self.deleted = data.get("deleted")
        self.name = data.get("name")
        self.summary = data.get("summary")
        self.ap_id = data.get("ap_id")
        self.community_id = data.get("community_id")
        self.id = data.get("id")
        self.color = data.get("color")
        self.updated_at = data.get("updated_at")
        self.published_at = data.get("published_at")


class PostView(BaseComponent):
    def __init__(self, data: schemas.PostView) -> None:
        self.community = data.get("community")
        self.creator_ban_expires_at = data.get("creator_ban_expires_at")
        self.creator_is_admin = data.get("creator_is_admin")
        self.can_mod = data.get("can_mod")
        self.creator_banned_from_community = data.get("creator_banned_from_community")
        self.person_actions = data.get("person_actions")
        self.creator_community_ban_expires_at = data.get("creator_community_ban_expires_at")
        self.post_actions = data.get("post_actions")
        self.community_actions = data.get("community_actions")
        self.creator = data.get("creator")
        self.creator_is_moderator = data.get("creator_is_moderator")
        self.tags = data.get("tags")
        self.image_details = data.get("image_details")
        self.post = data.get("post")
        self.creator_banned = data.get("creator_banned")


class CommentActions(BaseComponent):
    def __init__(self, data: schemas.CommentActions) -> None:
        self.vote_is_upvote = data.get("vote_is_upvote")
        self.saved_at = data.get("saved_at")
        self.voted_at = data.get("voted_at")


class CommentView(BaseComponent):
    def __init__(self, data: schemas.CommentView) -> None:
        self.community = data.get("community")
        self.creator_ban_expires_at = data.get("creator_ban_expires_at")
        self.creator_is_admin = data.get("creator_is_admin")
        self.can_mod = data.get("can_mod")
        self.creator_banned_from_community = data.get("creator_banned_from_community")
        self.person_actions = data.get("person_actions")
        self.creator_community_ban_expires_at = data.get("creator_community_ban_expires_at")
        self.comment_actions = data.get("comment_actions")
        self.community_actions = data.get("community_actions")
        self.creator = data.get("creator")
        self.creator_is_moderator = data.get("creator_is_moderator")
        self.tags = data.get("tags")
        self.comment = data.get("comment")
        self.post = data.get("post")
        self.creator_banned = data.get("creator_banned")


class CommunityView(BaseComponent):
    def __init__(self, data: schemas.CommunityView) -> None:
        self.tags = data.get("tags")
        self.community = data.get("community")
        self.can_mod = data.get("can_mod")
        self.community_actions = data.get("community_actions")


class SearchResponse(BaseComponent):
    def __init__(self, data: schemas.SearchResponse) -> None:
        self.multi_communities = data.get("multi_communities")
        self.next_page = data.get("next_page")
        self.persons = data.get("persons")
        self.resolve = data.get("resolve")
        self.posts = data.get("posts")
        self.comments = data.get("comments")
        self.prev_page = data.get("prev_page")
        self.communities = data.get("communities")


class SearchI(BaseComponent):
    def __init__(self, data: schemas.SearchI) -> None:
        self.time_range_seconds = data.get("time_range_seconds")
        self.post_url_only = data.get("post_url_only")
        self.search_term = data.get("search_term")
        self.page_cursor = data.get("page_cursor")
        self.listing_type = data.get("listing_type")
        self.creator_username = data.get("creator_username")
        self.type_ = data.get("type_")
        self.creator_id = data.get("creator_id")
        self.show_nsfw = data.get("show_nsfw")
        self.title_only = data.get("title_only")
        self.community_name = data.get("community_name")
        self.community_id = data.get("community_id")
        self.limit = data.get("limit")


class ResolveObjectI(BaseComponent):
    def __init__(self, data: schemas.ResolveObjectI) -> None:
        self.q = data.get("q")


class CommunityResponse(BaseComponent):
    def __init__(self, data: schemas.CommunityResponse) -> None:
        self.community_view = data.get("community_view")
        self.discussion_languages = data.get("discussion_languages")


class CreateCommunity(BaseComponent):
    def __init__(self, data: schemas.CreateCommunity) -> None:
        self.posting_restricted_to_mods = data.get("posting_restricted_to_mods")
        self.name = data.get("name")
        self.visibility = data.get("visibility")
        self.post_downvotes = data.get("post_downvotes")
        self.summary = data.get("summary")
        self.comment_downvotes = data.get("comment_downvotes")
        self.post_upvotes = data.get("post_upvotes")
        self.sidebar = data.get("sidebar")
        self.comment_upvotes = data.get("comment_upvotes")
        self.title = data.get("title")
        self.nsfw = data.get("nsfw")
        self.discussion_languages = data.get("discussion_languages")


class GetCommunityResponse(BaseComponent):
    def __init__(self, data: schemas.GetCommunityResponse) -> None:
        self.community_view = data.get("community_view")
        self.site = data.get("site")
        self.moderators = data.get("moderators")
        self.discussion_languages = data.get("discussion_languages")


class GetCommunityI(BaseComponent):
    def __init__(self, data: schemas.GetCommunityI) -> None:
        self.id = data.get("id")
        self.name = data.get("name")


class EditCommunity(BaseComponent):
    def __init__(self, data: schemas.EditCommunity) -> None:
        self.posting_restricted_to_mods = data.get("posting_restricted_to_mods")
        self.visibility = data.get("visibility")
        self.post_downvotes = data.get("post_downvotes")
        self.summary = data.get("summary")
        self.comment_downvotes = data.get("comment_downvotes")
        self.post_upvotes = data.get("post_upvotes")
        self.sidebar = data.get("sidebar")
        self.community_id = data.get("community_id")
        self.comment_upvotes = data.get("comment_upvotes")
        self.title = data.get("title")
        self.nsfw = data.get("nsfw")
        self.discussion_languages = data.get("discussion_languages")


class PagedResponse_CommunityView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_CommunityView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListCommunitiesI(BaseComponent):
    def __init__(self, data: schemas.ListCommunitiesI) -> None:
        self.sort = data.get("sort")
        self.time_range_seconds = data.get("time_range_seconds")
        self.search_term = data.get("search_term")
        self.page_cursor = data.get("page_cursor")
        self.type_ = data.get("type_")
        self.show_nsfw = data.get("show_nsfw")
        self.multi_community_id = data.get("multi_community_id")
        self.search_title_only = data.get("search_title_only")
        self.limit = data.get("limit")


class FollowCommunity(BaseComponent):
    def __init__(self, data: schemas.FollowCommunity) -> None:
        self.follow = data.get("follow")
        self.community_id = data.get("community_id")


class UnreadCountsResponse(BaseComponent):
    def __init__(self, data: schemas.UnreadCountsResponse) -> None:
        self.registration_application_count = data.get("registration_application_count")
        self.notification_count = data.get("notification_count")
        self.pending_follow_count = data.get("pending_follow_count")
        self.report_count = data.get("report_count")


class PendingFollowerView(BaseComponent):
    def __init__(self, data: schemas.PendingFollowerView) -> None:
        self.follow_state = data.get("follow_state")
        self.community = data.get("community")
        self.is_new_instance = data.get("is_new_instance")
        self.person = data.get("person")


class PagedResponse_PendingFollowerView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_PendingFollowerView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListCommunityPendingFollowsI(BaseComponent):
    def __init__(self, data: schemas.ListCommunityPendingFollowsI) -> None:
        self.all_communities = data.get("all_communities")
        self.unread_only = data.get("unread_only")
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class ApproveCommunityPendingFollower(BaseComponent):
    def __init__(self, data: schemas.ApproveCommunityPendingFollower) -> None:
        self.approve = data.get("approve")
        self.community_id = data.get("community_id")
        self.follower_id = data.get("follower_id")


class BlockCommunity(BaseComponent):
    def __init__(self, data: schemas.BlockCommunity) -> None:
        self.block = data.get("block")
        self.community_id = data.get("community_id")


class DeleteCommunity(BaseComponent):
    def __init__(self, data: schemas.DeleteCommunity) -> None:
        self.deleted = data.get("deleted")
        self.community_id = data.get("community_id")


class RemoveCommunity(BaseComponent):
    def __init__(self, data: schemas.RemoveCommunity) -> None:
        self.reason = data.get("reason")
        self.community_id = data.get("community_id")
        self.removed = data.get("removed")


class TransferCommunity(BaseComponent):
    def __init__(self, data: schemas.TransferCommunity) -> None:
        self.person_id = data.get("person_id")
        self.community_id = data.get("community_id")


class PersonResponse(BaseComponent):
    def __init__(self, data: schemas.PersonResponse) -> None:
        self.person_view = data.get("person_view")


class BanFromCommunity(BaseComponent):
    def __init__(self, data: schemas.BanFromCommunity) -> None:
        self.reason = data.get("reason")
        self.community_id = data.get("community_id")
        self.remove_or_restore_data = data.get("remove_or_restore_data")
        self.expires_at = data.get("expires_at")
        self.person_id = data.get("person_id")
        self.ban = data.get("ban")


class AddModToCommunityResponse(BaseComponent):
    def __init__(self, data: schemas.AddModToCommunityResponse) -> None:
        self.moderators = data.get("moderators")


class AddModToCommunity(BaseComponent):
    def __init__(self, data: schemas.AddModToCommunity) -> None:
        self.added = data.get("added")
        self.person_id = data.get("person_id")
        self.community_id = data.get("community_id")


class GetRandomCommunityI(BaseComponent):
    def __init__(self, data: schemas.GetRandomCommunityI) -> None:
        self.type_ = data.get("type_")
        self.show_nsfw = data.get("show_nsfw")


class CommunityReport(BaseComponent):
    def __init__(self, data: schemas.CommunityReport) -> None:
        self.reason = data.get("reason")
        self.resolver_id = data.get("resolver_id")
        self.original_community_sidebar = data.get("original_community_sidebar")
        self.original_community_summary = data.get("original_community_summary")
        self.creator_id = data.get("creator_id")
        self.original_community_name = data.get("original_community_name")
        self.resolved = data.get("resolved")
        self.original_community_banner = data.get("original_community_banner")
        self.original_community_title = data.get("original_community_title")
        self.original_community_icon = data.get("original_community_icon")
        self.community_id = data.get("community_id")
        self.id = data.get("id")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.conclusion = data.get("conclusion")


class CommunityReportView(BaseComponent):
    def __init__(self, data: schemas.CommunityReportView) -> None:
        self.community = data.get("community")
        self.community_report = data.get("community_report")
        self.creator_ban_expires_at = data.get("creator_ban_expires_at")
        self.creator_is_admin = data.get("creator_is_admin")
        self.creator_banned_from_community = data.get("creator_banned_from_community")
        self.creator_community_ban_expires_at = data.get("creator_community_ban_expires_at")
        self.creator = data.get("creator")
        self.creator_is_moderator = data.get("creator_is_moderator")
        self.resolver = data.get("resolver")
        self.creator_banned = data.get("creator_banned")


class CommunityReportResponse(BaseComponent):
    def __init__(self, data: schemas.CommunityReportResponse) -> None:
        self.community_report_view = data.get("community_report_view")


class CreateCommunityReport(BaseComponent):
    def __init__(self, data: schemas.CreateCommunityReport) -> None:
        self.reason = data.get("reason")
        self.community_id = data.get("community_id")


class ResolveCommunityReport(BaseComponent):
    def __init__(self, data: schemas.ResolveCommunityReport) -> None:
        self.report_id = data.get("report_id")
        self.conclusion = data.get("conclusion")
        self.resolved = data.get("resolved")


class PostResponse(BaseComponent):
    def __init__(self, data: schemas.PostResponse) -> None:
        self.post_view = data.get("post_view")


class CreatePost(BaseComponent):
    def __init__(self, data: schemas.CreatePost) -> None:
        self.honeypot = data.get("honeypot")
        self.name = data.get("name")
        self.custom_thumbnail = data.get("custom_thumbnail")
        self.scheduled_publish_time_at = data.get("scheduled_publish_time_at")
        self.language_id = data.get("language_id")
        self.community_id = data.get("community_id")
        self.url = data.get("url")
        self.nsfw = data.get("nsfw")
        self.tags = data.get("tags")
        self.alt_text = data.get("alt_text")
        self.body = data.get("body")


class GetPostResponse(BaseComponent):
    def __init__(self, data: schemas.GetPostResponse) -> None:
        self.cross_posts = data.get("cross_posts")
        self.post_view = data.get("post_view")
        self.moderators = data.get("moderators")
        self.community_view = data.get("community_view")


class GetPostI(BaseComponent):
    def __init__(self, data: schemas.GetPostI) -> None:
        self.comment_id = data.get("comment_id")
        self.id = data.get("id")


class EditPost(BaseComponent):
    def __init__(self, data: schemas.EditPost) -> None:
        self.name = data.get("name")
        self.custom_thumbnail = data.get("custom_thumbnail")
        self.scheduled_publish_time_at = data.get("scheduled_publish_time_at")
        self.language_id = data.get("language_id")
        self.url = data.get("url")
        self.nsfw = data.get("nsfw")
        self.tags = data.get("tags")
        self.alt_text = data.get("alt_text")
        self.body = data.get("body")
        self.post_id = data.get("post_id")


class ModEditPost(BaseComponent):
    def __init__(self, data: schemas.ModEditPost) -> None:
        self.tags = data.get("tags")
        self.post_id = data.get("post_id")
        self.nsfw = data.get("nsfw")


class CreatePostWarning(BaseComponent):
    def __init__(self, data: schemas.CreatePostWarning) -> None:
        self.reason = data.get("reason")
        self.post_id = data.get("post_id")


class DeletePost(BaseComponent):
    def __init__(self, data: schemas.DeletePost) -> None:
        self.deleted = data.get("deleted")
        self.post_id = data.get("post_id")


class RemovePost(BaseComponent):
    def __init__(self, data: schemas.RemovePost) -> None:
        self.remove_children = data.get("remove_children")
        self.reason = data.get("reason")
        self.post_id = data.get("post_id")
        self.removed = data.get("removed")


class MarkPostAsRead(BaseComponent):
    def __init__(self, data: schemas.MarkPostAsRead) -> None:
        self.read = data.get("read")
        self.post_id = data.get("post_id")


class MarkManyPostsAsRead(BaseComponent):
    def __init__(self, data: schemas.MarkManyPostsAsRead) -> None:
        self.read = data.get("read")
        self.post_ids = data.get("post_ids")


class HidePost(BaseComponent):
    def __init__(self, data: schemas.HidePost) -> None:
        self.hide = data.get("hide")
        self.post_id = data.get("post_id")


class LockPost(BaseComponent):
    def __init__(self, data: schemas.LockPost) -> None:
        self.locked = data.get("locked")
        self.reason = data.get("reason")
        self.post_id = data.get("post_id")


class FeaturePost(BaseComponent):
    def __init__(self, data: schemas.FeaturePost) -> None:
        self.feature_type = data.get("feature_type")
        self.featured = data.get("featured")
        self.post_id = data.get("post_id")


class PagedResponse_PostView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_PostView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class GetPostsI(BaseComponent):
    def __init__(self, data: schemas.GetPostsI) -> None:
        self.tag_id = data.get("tag_id")
        self.time_range_seconds = data.get("time_range_seconds")
        self.mark_as_read = data.get("mark_as_read")
        self.search_term = data.get("search_term")
        self.page_cursor = data.get("page_cursor")
        self.creator_username = data.get("creator_username")
        self.type_ = data.get("type_")
        self.show_nsfw = data.get("show_nsfw")
        self.search_url_only = data.get("search_url_only")
        self.show_hidden = data.get("show_hidden")
        self.hide_posts_with_media = data.get("hide_posts_with_media")
        self.community_id = data.get("community_id")
        self.search_title_only = data.get("search_title_only")
        self.sort = data.get("sort")
        self.no_comments_only = data.get("no_comments_only")
        self.creator_id = data.get("creator_id")
        self.multi_community_name = data.get("multi_community_name")
        self.show_read = data.get("show_read")
        self.community_name = data.get("community_name")
        self.multi_community_id = data.get("multi_community_id")
        self.limit = data.get("limit")


class CreatePostLike(BaseComponent):
    def __init__(self, data: schemas.CreatePostLike) -> None:
        self.is_upvote = data.get("is_upvote")
        self.post_id = data.get("post_id")


class VoteView(BaseComponent):
    def __init__(self, data: schemas.VoteView) -> None:
        self.creator = data.get("creator")
        self.creator_banned_from_community = data.get("creator_banned_from_community")
        self.is_upvote = data.get("is_upvote")
        self.creator_banned = data.get("creator_banned")


class PagedResponse_VoteView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_VoteView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListPostLikesI(BaseComponent):
    def __init__(self, data: schemas.ListPostLikesI) -> None:
        self.post_id = data.get("post_id")
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class SavePost(BaseComponent):
    def __init__(self, data: schemas.SavePost) -> None:
        self.post_id = data.get("post_id")
        self.save = data.get("save")


class PostReport(BaseComponent):
    def __init__(self, data: schemas.PostReport) -> None:
        self.reason = data.get("reason")
        self.resolver_id = data.get("resolver_id")
        self.original_post_name = data.get("original_post_name")
        self.creator_id = data.get("creator_id")
        self.original_post_url = data.get("original_post_url")
        self.resolved = data.get("resolved")
        self.original_post_body = data.get("original_post_body")
        self.id = data.get("id")
        self.violates_instance_rules = data.get("violates_instance_rules")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.conclusion = data.get("conclusion")
        self.post_id = data.get("post_id")


class PostReportView(BaseComponent):
    def __init__(self, data: schemas.PostReportView) -> None:
        self.creator_banned_from_community = data.get("creator_banned_from_community")
        self.person_actions = data.get("person_actions")
        self.creator_community_ban_expires_at = data.get("creator_community_ban_expires_at")
        self.post_creator = data.get("post_creator")
        self.creator = data.get("creator")
        self.creator_is_moderator = data.get("creator_is_moderator")
        self.post_report = data.get("post_report")
        self.resolver = data.get("resolver")
        self.community = data.get("community")
        self.creator_ban_expires_at = data.get("creator_ban_expires_at")
        self.creator_is_admin = data.get("creator_is_admin")
        self.post_actions = data.get("post_actions")
        self.community_actions = data.get("community_actions")
        self.tags = data.get("tags")
        self.post = data.get("post")
        self.creator_banned = data.get("creator_banned")


class PostReportResponse(BaseComponent):
    def __init__(self, data: schemas.PostReportResponse) -> None:
        self.post_report_view = data.get("post_report_view")


class CreatePostReport(BaseComponent):
    def __init__(self, data: schemas.CreatePostReport) -> None:
        self.reason = data.get("reason")
        self.violates_instance_rules = data.get("violates_instance_rules")
        self.post_id = data.get("post_id")


class ResolvePostReport(BaseComponent):
    def __init__(self, data: schemas.ResolvePostReport) -> None:
        self.report_id = data.get("report_id")
        self.conclusion = data.get("conclusion")
        self.resolved = data.get("resolved")


class LinkMetadata(BaseComponent):
    def __init__(self, data: schemas.LinkMetadata) -> None:
        self.content_type = data.get("content_type")
        self.embed_video_url = data.get("embed_video_url")
        self.video_height = data.get("video_height")
        self.image_height = data.get("image_height")
        self.description = data.get("description")
        self.video_width = data.get("video_width")
        self.title = data.get("title")
        self.image = data.get("image")
        self.image_width = data.get("image_width")


class GetSiteMetadataResponse(BaseComponent):
    def __init__(self, data: schemas.GetSiteMetadataResponse) -> None:
        self.metadata = data.get("metadata")


class GetSiteMetadataI(BaseComponent):
    def __init__(self, data: schemas.GetSiteMetadataI) -> None:
        self.url = data.get("url")


class CommentResponse(BaseComponent):
    def __init__(self, data: schemas.CommentResponse) -> None:
        self.comment_view = data.get("comment_view")


class CreateComment(BaseComponent):
    def __init__(self, data: schemas.CreateComment) -> None:
        self.parent_id = data.get("parent_id")
        self.language_id = data.get("language_id")
        self.content = data.get("content")
        self.post_id = data.get("post_id")


class EditComment(BaseComponent):
    def __init__(self, data: schemas.EditComment) -> None:
        self.language_id = data.get("language_id")
        self.content = data.get("content")
        self.comment_id = data.get("comment_id")


class DeleteComment(BaseComponent):
    def __init__(self, data: schemas.DeleteComment) -> None:
        self.deleted = data.get("deleted")
        self.comment_id = data.get("comment_id")


class RemoveComment(BaseComponent):
    def __init__(self, data: schemas.RemoveComment) -> None:
        self.remove_children = data.get("remove_children")
        self.reason = data.get("reason")
        self.comment_id = data.get("comment_id")
        self.removed = data.get("removed")


class LockComment(BaseComponent):
    def __init__(self, data: schemas.LockComment) -> None:
        self.locked = data.get("locked")
        self.reason = data.get("reason")
        self.comment_id = data.get("comment_id")


class CreateCommentLike(BaseComponent):
    def __init__(self, data: schemas.CreateCommentLike) -> None:
        self.comment_id = data.get("comment_id")
        self.is_upvote = data.get("is_upvote")


class ListCommentLikesI(BaseComponent):
    def __init__(self, data: schemas.ListCommentLikesI) -> None:
        self.comment_id = data.get("comment_id")
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class SaveComment(BaseComponent):
    def __init__(self, data: schemas.SaveComment) -> None:
        self.comment_id = data.get("comment_id")
        self.save = data.get("save")


class DistinguishComment(BaseComponent):
    def __init__(self, data: schemas.DistinguishComment) -> None:
        self.comment_id = data.get("comment_id")
        self.distinguished = data.get("distinguished")


class PagedResponse_CommentView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_CommentView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class GetCommentsI(BaseComponent):
    def __init__(self, data: schemas.GetCommentsI) -> None:
        self.parent_id = data.get("parent_id")
        self.time_range_seconds = data.get("time_range_seconds")
        self.sort = data.get("sort")
        self.search_term = data.get("search_term")
        self.page_cursor = data.get("page_cursor")
        self.creator_username = data.get("creator_username")
        self.type_ = data.get("type_")
        self.creator_id = data.get("creator_id")
        self.max_depth = data.get("max_depth")
        self.community_name = data.get("community_name")
        self.community_id = data.get("community_id")
        self.limit = data.get("limit")
        self.post_id = data.get("post_id")


class CommentSlimView(BaseComponent):
    def __init__(self, data: schemas.CommentSlimView) -> None:
        self.creator_is_admin = data.get("creator_is_admin")
        self.can_mod = data.get("can_mod")
        self.creator_banned_from_community = data.get("creator_banned_from_community")
        self.person_actions = data.get("person_actions")
        self.comment_actions = data.get("comment_actions")
        self.creator = data.get("creator")
        self.creator_is_moderator = data.get("creator_is_moderator")
        self.comment = data.get("comment")
        self.creator_banned = data.get("creator_banned")


class PagedResponse_CommentSlimView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_CommentSlimView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class GetCommentI(BaseComponent):
    def __init__(self, data: schemas.GetCommentI) -> None:
        self.id = data.get("id")


class CreateCommentWarning(BaseComponent):
    def __init__(self, data: schemas.CreateCommentWarning) -> None:
        self.reason = data.get("reason")
        self.comment_id = data.get("comment_id")


class CommentReport(BaseComponent):
    def __init__(self, data: schemas.CommentReport) -> None:
        self.reason = data.get("reason")
        self.resolver_id = data.get("resolver_id")
        self.comment_id = data.get("comment_id")
        self.creator_id = data.get("creator_id")
        self.resolved = data.get("resolved")
        self.id = data.get("id")
        self.violates_instance_rules = data.get("violates_instance_rules")
        self.original_comment_text = data.get("original_comment_text")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.conclusion = data.get("conclusion")


class CommentReportView(BaseComponent):
    def __init__(self, data: schemas.CommentReportView) -> None:
        self.comment_creator = data.get("comment_creator")
        self.comment_report = data.get("comment_report")
        self.creator_banned_from_community = data.get("creator_banned_from_community")
        self.person_actions = data.get("person_actions")
        self.creator_community_ban_expires_at = data.get("creator_community_ban_expires_at")
        self.creator = data.get("creator")
        self.creator_is_moderator = data.get("creator_is_moderator")
        self.resolver = data.get("resolver")
        self.community = data.get("community")
        self.creator_ban_expires_at = data.get("creator_ban_expires_at")
        self.creator_is_admin = data.get("creator_is_admin")
        self.comment_actions = data.get("comment_actions")
        self.community_actions = data.get("community_actions")
        self.tags = data.get("tags")
        self.comment = data.get("comment")
        self.post = data.get("post")
        self.creator_banned = data.get("creator_banned")


class CommentReportResponse(BaseComponent):
    def __init__(self, data: schemas.CommentReportResponse) -> None:
        self.comment_report_view = data.get("comment_report_view")


class CreateCommentReport(BaseComponent):
    def __init__(self, data: schemas.CreateCommentReport) -> None:
        self.reason = data.get("reason")
        self.comment_id = data.get("comment_id")
        self.violates_instance_rules = data.get("violates_instance_rules")


class ResolveCommentReport(BaseComponent):
    def __init__(self, data: schemas.ResolveCommentReport) -> None:
        self.report_id = data.get("report_id")
        self.conclusion = data.get("conclusion")
        self.resolved = data.get("resolved")


class PrivateMessage(BaseComponent):
    def __init__(self, data: schemas.PrivateMessage) -> None:
        self.deleted = data.get("deleted")
        self.recipient_id = data.get("recipient_id")
        self.local = data.get("local")
        self.creator_id = data.get("creator_id")
        self.ap_id = data.get("ap_id")
        self.content = data.get("content")
        self.id = data.get("id")
        self.deleted_by_recipient = data.get("deleted_by_recipient")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.removed = data.get("removed")


class PrivateMessageView(BaseComponent):
    def __init__(self, data: schemas.PrivateMessageView) -> None:
        self.private_message = data.get("private_message")
        self.creator = data.get("creator")
        self.recipient = data.get("recipient")


class PrivateMessageResponse(BaseComponent):
    def __init__(self, data: schemas.PrivateMessageResponse) -> None:
        self.private_message_view = data.get("private_message_view")


class CreatePrivateMessage(BaseComponent):
    def __init__(self, data: schemas.CreatePrivateMessage) -> None:
        self.content = data.get("content")
        self.recipient_id = data.get("recipient_id")


class EditPrivateMessage(BaseComponent):
    def __init__(self, data: schemas.EditPrivateMessage) -> None:
        self.private_message_id = data.get("private_message_id")
        self.content = data.get("content")


class DeletePrivateMessage(BaseComponent):
    def __init__(self, data: schemas.DeletePrivateMessage) -> None:
        self.private_message_id = data.get("private_message_id")
        self.deleted = data.get("deleted")


class PrivateMessageReport(BaseComponent):
    def __init__(self, data: schemas.PrivateMessageReport) -> None:
        self.reason = data.get("reason")
        self.resolver_id = data.get("resolver_id")
        self.creator_id = data.get("creator_id")
        self.resolved = data.get("resolved")
        self.id = data.get("id")
        self.private_message_id = data.get("private_message_id")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.original_pm_text = data.get("original_pm_text")
        self.conclusion = data.get("conclusion")


class PrivateMessageReportView(BaseComponent):
    def __init__(self, data: schemas.PrivateMessageReportView) -> None:
        self.creator_ban_expires_at = data.get("creator_ban_expires_at")
        self.creator_is_admin = data.get("creator_is_admin")
        self.creator = data.get("creator")
        self.private_message_creator = data.get("private_message_creator")
        self.private_message_report = data.get("private_message_report")
        self.private_message = data.get("private_message")
        self.resolver = data.get("resolver")
        self.creator_banned = data.get("creator_banned")


class PrivateMessageReportResponse(BaseComponent):
    def __init__(self, data: schemas.PrivateMessageReportResponse) -> None:
        self.private_message_report_view = data.get("private_message_report_view")


class CreatePrivateMessageReport(BaseComponent):
    def __init__(self, data: schemas.CreatePrivateMessageReport) -> None:
        self.private_message_id = data.get("private_message_id")
        self.reason = data.get("reason")


class ResolvePrivateMessageReport(BaseComponent):
    def __init__(self, data: schemas.ResolvePrivateMessageReport) -> None:
        self.report_id = data.get("report_id")
        self.conclusion = data.get("conclusion")
        self.resolved = data.get("resolved")


class LoginResponse(BaseComponent):
    def __init__(self, data: schemas.LoginResponse) -> None:
        self.registration_created = data.get("registration_created")
        self.verify_email_sent = data.get("verify_email_sent")
        self.jwt = data.get("jwt")


class Register(BaseComponent):
    def __init__(self, data: schemas.Register) -> None:
        self.honeypot = data.get("honeypot")
        self.captcha_answer = data.get("captcha_answer")
        self.email = data.get("email")
        self.password = data.get("password")
        self.captcha_uuid = data.get("captcha_uuid")
        self.answer = data.get("answer")
        self.show_nsfw = data.get("show_nsfw")
        self.password_verify = data.get("password_verify")
        self.stay_logged_in = data.get("stay_logged_in")
        self.username = data.get("username")
        self.token = data.get("token")


class Login(BaseComponent):
    def __init__(self, data: schemas.Login) -> None:
        self.password = data.get("password")
        self.username_or_email = data.get("username_or_email")
        self.totp_2fa_token = data.get("totp_2fa_token")
        self.stay_logged_in = data.get("stay_logged_in")


class GetPersonDetailsResponse(BaseComponent):
    def __init__(self, data: schemas.GetPersonDetailsResponse) -> None:
        self.person_view = data.get("person_view")
        self.site = data.get("site")
        self.moderates = data.get("moderates")
        self.multi_communities_created = data.get("multi_communities_created")


class GetPersonDetailsI(BaseComponent):
    def __init__(self, data: schemas.GetPersonDetailsI) -> None:
        self.person_id = data.get("person_id")
        self.username = data.get("username")


class PagedResponse_PostCommentCombinedView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_PostCommentCombinedView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListPersonContentI(BaseComponent):
    def __init__(self, data: schemas.ListPersonContentI) -> None:
        self.community_id = data.get("community_id")
        self.limit = data.get("limit")
        self.person_id = data.get("person_id")
        self.page_cursor = data.get("page_cursor")
        self.type_ = data.get("type_")
        self.username = data.get("username")
        self.community_name = data.get("community_name")


class NotePerson(BaseComponent):
    def __init__(self, data: schemas.NotePerson) -> None:
        self.person_id = data.get("person_id")
        self.note = data.get("note")


class PagedResponse_PersonView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_PersonView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListPersonsI(BaseComponent):
    def __init__(self, data: schemas.ListPersonsI) -> None:
        self.sort = data.get("sort")
        self.community_id = data.get("community_id")
        self.search_term = data.get("search_term")
        self.search_title_only = data.get("search_title_only")
        self.page_cursor = data.get("page_cursor")
        self.type_ = data.get("type_")
        self.limit = data.get("limit")


class BanPerson(BaseComponent):
    def __init__(self, data: schemas.BanPerson) -> None:
        self.reason = data.get("reason")
        self.remove_or_restore_data = data.get("remove_or_restore_data")
        self.expires_at = data.get("expires_at")
        self.person_id = data.get("person_id")
        self.ban = data.get("ban")


class PagedResponse_LocalUserView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_LocalUserView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class AdminListUsersI(BaseComponent):
    def __init__(self, data: schemas.AdminListUsersI) -> None:
        self.sort = data.get("sort")
        self.banned_only = data.get("banned_only")
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class BlockPerson(BaseComponent):
    def __init__(self, data: schemas.BlockPerson) -> None:
        self.block = data.get("block")
        self.person_id = data.get("person_id")


class CaptchaResponse(BaseComponent):
    def __init__(self, data: schemas.CaptchaResponse) -> None:
        self.wav = data.get("wav")
        self.uuid = data.get("uuid")
        self.png = data.get("png")


class GetCaptchaResponse(BaseComponent):
    def __init__(self, data: schemas.GetCaptchaResponse) -> None:
        self.ok = data.get("ok")


class DeleteAccount(BaseComponent):
    def __init__(self, data: schemas.DeleteAccount) -> None:
        self.password = data.get("password")
        self.totp_2fa_token = data.get("totp_2fa_token")
        self.delete_content = data.get("delete_content")


class ResetPassword(BaseComponent):
    def __init__(self, data: schemas.ResetPassword) -> None:
        self.email = data.get("email")


class ChangePasswordAfterReset(BaseComponent):
    def __init__(self, data: schemas.ChangePasswordAfterReset) -> None:
        self.password = data.get("password")
        self.token = data.get("token")
        self.password_verify = data.get("password_verify")


class MarkNotificationAsRead(BaseComponent):
    def __init__(self, data: schemas.MarkNotificationAsRead) -> None:
        self.notification_id = data.get("notification_id")
        self.read = data.get("read")


class SaveUserSettings(BaseComponent):
    def __init__(self, data: schemas.SaveUserSettings) -> None:
        self.display_name = data.get("display_name")
        self.show_person_votes = data.get("show_person_votes")
        self.show_nsfw = data.get("show_nsfw")
        self.hide_posts_with_media = data.get("hide_posts_with_media")
        self.collapse_bot_comments = data.get("collapse_bot_comments")
        self.show_media = data.get("show_media")
        self.open_links_in_new_tab = data.get("open_links_in_new_tab")
        self.bio = data.get("bio")
        self.default_items_per_page = data.get("default_items_per_page")
        self.private_messages_enabled = data.get("private_messages_enabled")
        self.show_read_posts = data.get("show_read_posts")
        self.show_bot_accounts = data.get("show_bot_accounts")
        self.default_listing_type = data.get("default_listing_type")
        self.show_score = data.get("show_score")
        self.show_upvote_percentage = data.get("show_upvote_percentage")
        self.discussion_languages = data.get("discussion_languages")
        self.infinite_scroll_enabled = data.get("infinite_scroll_enabled")
        self.default_comment_sort_type = data.get("default_comment_sort_type")
        self.show_avatars = data.get("show_avatars")
        self.matrix_user_id = data.get("matrix_user_id")
        self.interface_language = data.get("interface_language")
        self.post_listing_mode = data.get("post_listing_mode")
        self.blocking_keywords = data.get("blocking_keywords")
        self.default_post_time_range_seconds = data.get("default_post_time_range_seconds")
        self.show_downvotes = data.get("show_downvotes")
        self.auto_mark_fetched_posts_as_read = data.get("auto_mark_fetched_posts_as_read")
        self.show_upvotes = data.get("show_upvotes")
        self.blur_nsfw = data.get("blur_nsfw")
        self.animated_images_enabled = data.get("animated_images_enabled")
        self.theme = data.get("theme")
        self.bot_account = data.get("bot_account")
        self.default_post_sort_type = data.get("default_post_sort_type")
        self.low_bandwidth_mode = data.get("low_bandwidth_mode")
        self.send_notifications_to_email = data.get("send_notifications_to_email")


class ChangePassword(BaseComponent):
    def __init__(self, data: schemas.ChangePassword) -> None:
        self.new_password_verify = data.get("new_password_verify")
        self.stay_logged_in = data.get("stay_logged_in")
        self.new_password = data.get("new_password")
        self.old_password = data.get("old_password")
        self.totp_2fa_token = data.get("totp_2fa_token")


class ChangeEmail(BaseComponent):
    def __init__(self, data: schemas.ChangeEmail) -> None:
        self.old_password = data.get("old_password")
        self.email = data.get("email")
        self.totp_2fa_token = data.get("totp_2fa_token")


class Notification(BaseComponent):
    def __init__(self, data: schemas.Notification) -> None:
        self.comment_id = data.get("comment_id")
        self.recipient_id = data.get("recipient_id")
        self.creator_id = data.get("creator_id")
        self.read = data.get("read")
        self.modlog_id = data.get("modlog_id")
        self.id = data.get("id")
        self.kind = data.get("kind")
        self.private_message_id = data.get("private_message_id")
        self.published_at = data.get("published_at")
        self.post_id = data.get("post_id")


class NotificationView(BaseComponent):
    def __init__(self, data: schemas.NotificationView) -> None:
        self.data = data.get("data")
        self.notification = data.get("notification")


class PagedResponse_NotificationView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_NotificationView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListNotificationsI(BaseComponent):
    def __init__(self, data: schemas.ListNotificationsI) -> None:
        self.page_cursor = data.get("page_cursor")
        self.unread_only = data.get("unread_only")
        self.type_ = data.get("type_")
        self.creator_id = data.get("creator_id")
        self.limit = data.get("limit")


class VerifyEmail(BaseComponent):
    def __init__(self, data: schemas.VerifyEmail) -> None:
        self.token = data.get("token")


class ResendVerificationEmail(BaseComponent):
    def __init__(self, data: schemas.ResendVerificationEmail) -> None:
        self.email = data.get("email")


class ListPersonSavedI(BaseComponent):
    def __init__(self, data: schemas.ListPersonSavedI) -> None:
        self.type_ = data.get("type_")
        self.search_term = data.get("search_term")
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class ListPersonReadI(BaseComponent):
    def __init__(self, data: schemas.ListPersonReadI) -> None:
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class ListPersonHiddenI(BaseComponent):
    def __init__(self, data: schemas.ListPersonHiddenI) -> None:
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class ListPersonLikedI(BaseComponent):
    def __init__(self, data: schemas.ListPersonLikedI) -> None:
        self.like_type = data.get("like_type")
        self.type_ = data.get("type_")
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class AddAdminResponse(BaseComponent):
    def __init__(self, data: schemas.AddAdminResponse) -> None:
        self.admins = data.get("admins")


class AddAdmin(BaseComponent):
    def __init__(self, data: schemas.AddAdmin) -> None:
        self.added = data.get("added")
        self.person_id = data.get("person_id")


class RegistrationApplication(BaseComponent):
    def __init__(self, data: schemas.RegistrationApplication) -> None:
        self.deny_reason = data.get("deny_reason")
        self.local_user_id = data.get("local_user_id")
        self.id = data.get("id")
        self.admin_id = data.get("admin_id")
        self.answer = data.get("answer")
        self.updated_at = data.get("updated_at")
        self.published_at = data.get("published_at")


class RegistrationApplicationView(BaseComponent):
    def __init__(self, data: schemas.RegistrationApplicationView) -> None:
        self.admin = data.get("admin")
        self.registration_application = data.get("registration_application")
        self.creator_local_user = data.get("creator_local_user")
        self.creator = data.get("creator")


class PagedResponse_RegistrationApplicationView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_RegistrationApplicationView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListRegistrationApplicationsI(BaseComponent):
    def __init__(self, data: schemas.ListRegistrationApplicationsI) -> None:
        self.unread_only = data.get("unread_only")
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class RegistrationApplicationResponse(BaseComponent):
    def __init__(self, data: schemas.RegistrationApplicationResponse) -> None:
        self.registration_application = data.get("registration_application")


class ApproveRegistrationApplication(BaseComponent):
    def __init__(self, data: schemas.ApproveRegistrationApplication) -> None:
        self.deny_reason = data.get("deny_reason")
        self.id = data.get("id")
        self.approve = data.get("approve")


class GetRegistrationApplicationI(BaseComponent):
    def __init__(self, data: schemas.GetRegistrationApplicationI) -> None:
        self.person_id = data.get("person_id")


class PurgePerson(BaseComponent):
    def __init__(self, data: schemas.PurgePerson) -> None:
        self.reason = data.get("reason")
        self.person_id = data.get("person_id")


class PurgeCommunity(BaseComponent):
    def __init__(self, data: schemas.PurgeCommunity) -> None:
        self.reason = data.get("reason")
        self.community_id = data.get("community_id")


class PurgePost(BaseComponent):
    def __init__(self, data: schemas.PurgePost) -> None:
        self.reason = data.get("reason")
        self.post_id = data.get("post_id")


class PurgeComment(BaseComponent):
    def __init__(self, data: schemas.PurgeComment) -> None:
        self.reason = data.get("reason")
        self.comment_id = data.get("comment_id")


class CustomEmoji(BaseComponent):
    def __init__(self, data: schemas.CustomEmoji) -> None:
        self.shortcode = data.get("shortcode")
        self.id = data.get("id")
        self.category = data.get("category")
        self.alt_text = data.get("alt_text")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")
        self.image_url = data.get("image_url")


class CustomEmojiKeyword(BaseComponent):
    def __init__(self, data: schemas.CustomEmojiKeyword) -> None:
        self.custom_emoji_id = data.get("custom_emoji_id")
        self.keyword = data.get("keyword")


class CustomEmojiView(BaseComponent):
    def __init__(self, data: schemas.CustomEmojiView) -> None:
        self.keywords = data.get("keywords")
        self.custom_emoji = data.get("custom_emoji")


class CustomEmojiResponse(BaseComponent):
    def __init__(self, data: schemas.CustomEmojiResponse) -> None:
        self.custom_emoji = data.get("custom_emoji")


class CreateCustomEmoji(BaseComponent):
    def __init__(self, data: schemas.CreateCustomEmoji) -> None:
        self.keywords = data.get("keywords")
        self.shortcode = data.get("shortcode")
        self.category = data.get("category")
        self.alt_text = data.get("alt_text")
        self.image_url = data.get("image_url")


class EditCustomEmoji(BaseComponent):
    def __init__(self, data: schemas.EditCustomEmoji) -> None:
        self.keywords = data.get("keywords")
        self.shortcode = data.get("shortcode")
        self.id = data.get("id")
        self.category = data.get("category")
        self.alt_text = data.get("alt_text")
        self.image_url = data.get("image_url")


class DeleteCustomEmoji(BaseComponent):
    def __init__(self, data: schemas.DeleteCustomEmoji) -> None:
        self.id = data.get("id")


class ListCustomEmojisResponse(BaseComponent):
    def __init__(self, data: schemas.ListCustomEmojisResponse) -> None:
        self.custom_emojis = data.get("custom_emojis")


class ListCustomEmojisI(BaseComponent):
    def __init__(self, data: schemas.ListCustomEmojisI) -> None:
        self.category = data.get("category")


class TaglineResponse(BaseComponent):
    def __init__(self, data: schemas.TaglineResponse) -> None:
        self.tagline = data.get("tagline")


class CreateTagline(BaseComponent):
    def __init__(self, data: schemas.CreateTagline) -> None:
        self.content = data.get("content")


class EditTagline(BaseComponent):
    def __init__(self, data: schemas.EditTagline) -> None:
        self.content = data.get("content")
        self.id = data.get("id")


class DeleteTagline(BaseComponent):
    def __init__(self, data: schemas.DeleteTagline) -> None:
        self.id = data.get("id")


class PagedResponse_Tagline_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_Tagline_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListTaglinesI(BaseComponent):
    def __init__(self, data: schemas.ListTaglinesI) -> None:
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class CreateCommunityTag(BaseComponent):
    def __init__(self, data: schemas.CreateCommunityTag) -> None:
        self.display_name = data.get("display_name")
        self.community_id = data.get("community_id")
        self.name = data.get("name")
        self.color = data.get("color")
        self.summary = data.get("summary")


class EditCommunityTag(BaseComponent):
    def __init__(self, data: schemas.EditCommunityTag) -> None:
        self.display_name = data.get("display_name")
        self.color = data.get("color")
        self.tag_id = data.get("tag_id")
        self.summary = data.get("summary")


class DeleteCommunityTag(BaseComponent):
    def __init__(self, data: schemas.DeleteCommunityTag) -> None:
        self.tag_id = data.get("tag_id")
        self.delete = data.get("delete")


class CreateOAuthProvider(BaseComponent):
    def __init__(self, data: schemas.CreateOAuthProvider) -> None:
        self.display_name = data.get("display_name")
        self.client_id = data.get("client_id")
        self.client_secret = data.get("client_secret")
        self.enabled = data.get("enabled")
        self.use_pkce = data.get("use_pkce")
        self.auto_verify_email = data.get("auto_verify_email")
        self.issuer = data.get("issuer")
        self.account_linking_enabled = data.get("account_linking_enabled")
        self.id_claim = data.get("id_claim")
        self.username_claim = data.get("username_claim")
        self.userinfo_endpoint = data.get("userinfo_endpoint")
        self.authorization_endpoint = data.get("authorization_endpoint")
        self.token_endpoint = data.get("token_endpoint")
        self.scopes = data.get("scopes")


class EditOAuthProvider(BaseComponent):
    def __init__(self, data: schemas.EditOAuthProvider) -> None:
        self.display_name = data.get("display_name")
        self.client_secret = data.get("client_secret")
        self.enabled = data.get("enabled")
        self.use_pkce = data.get("use_pkce")
        self.auto_verify_email = data.get("auto_verify_email")
        self.account_linking_enabled = data.get("account_linking_enabled")
        self.id_claim = data.get("id_claim")
        self.username_claim = data.get("username_claim")
        self.userinfo_endpoint = data.get("userinfo_endpoint")
        self.id = data.get("id")
        self.authorization_endpoint = data.get("authorization_endpoint")
        self.token_endpoint = data.get("token_endpoint")
        self.scopes = data.get("scopes")


class DeleteOAuthProvider(BaseComponent):
    def __init__(self, data: schemas.DeleteOAuthProvider) -> None:
        self.id = data.get("id")


class AuthenticateWithOauth(BaseComponent):
    def __init__(self, data: schemas.AuthenticateWithOauth) -> None:
        self.oauth_provider_id = data.get("oauth_provider_id")
        self.answer = data.get("answer")
        self.show_nsfw = data.get("show_nsfw")
        self.pkce_code_verifier = data.get("pkce_code_verifier")
        self.code = data.get("code")
        self.stay_logged_in = data.get("stay_logged_in")
        self.redirect_uri = data.get("redirect_uri")
        self.totp_2fa_token = data.get("totp_2fa_token")
        self.username = data.get("username")


class FederationQueueState(BaseComponent):
    def __init__(self, data: schemas.FederationQueueState) -> None:
        self.fail_count = data.get("fail_count")
        self.instance_id = data.get("instance_id")
        self.last_retry_at = data.get("last_retry_at")
        self.last_successful_id = data.get("last_successful_id")
        self.last_successful_published_time_at = data.get("last_successful_published_time_at")


class FederationBlockList(BaseComponent):
    def __init__(self, data: schemas.FederationBlockList) -> None:
        self.expires_at = data.get("expires_at")
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")


class FederationAllowList(BaseComponent):
    def __init__(self, data: schemas.FederationAllowList) -> None:
        self.published_at = data.get("published_at")
        self.updated_at = data.get("updated_at")


class FederatedInstanceView(BaseComponent):
    def __init__(self, data: schemas.FederatedInstanceView) -> None:
        self.blocked = data.get("blocked")
        self.site = data.get("site")
        self.instance = data.get("instance")
        self.queue_state = data.get("queue_state")
        self.allowed = data.get("allowed")


class PagedResponse_FederatedInstanceView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_FederatedInstanceView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class GetFederatedInstancesI(BaseComponent):
    def __init__(self, data: schemas.GetFederatedInstancesI) -> None:
        self.kind = data.get("kind")
        self.domain_filter = data.get("domain_filter")
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class PagedResponse_ReportCombinedView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_ReportCombinedView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListReportsI(BaseComponent):
    def __init__(self, data: schemas.ListReportsI) -> None:
        self.sort = data.get("sort")
        self.page_cursor = data.get("page_cursor")
        self.show_community_rule_violations = data.get("show_community_rule_violations")
        self.type_ = data.get("type_")
        self.my_reports_only = data.get("my_reports_only")
        self.community_id = data.get("community_id")
        self.unresolved_only = data.get("unresolved_only")
        self.limit = data.get("limit")
        self.post_id = data.get("post_id")


class UserBlockInstanceCommunitiesParams(BaseComponent):
    def __init__(self, data: schemas.UserBlockInstanceCommunitiesParams) -> None:
        self.instance_id = data.get("instance_id")
        self.block = data.get("block")


class UserBlockInstancePersonsParams(BaseComponent):
    def __init__(self, data: schemas.UserBlockInstancePersonsParams) -> None:
        self.instance_id = data.get("instance_id")
        self.block = data.get("block")


class AdminBlockInstanceParams(BaseComponent):
    def __init__(self, data: schemas.AdminBlockInstanceParams) -> None:
        self.expires_at = data.get("expires_at")
        self.reason = data.get("reason")
        self.instance = data.get("instance")
        self.block = data.get("block")


class AdminAllowInstanceParams(BaseComponent):
    def __init__(self, data: schemas.AdminAllowInstanceParams) -> None:
        self.reason = data.get("reason")
        self.instance = data.get("instance")
        self.allow = data.get("allow")


class UploadImageResponse(BaseComponent):
    def __init__(self, data: schemas.UploadImageResponse) -> None:
        self.image_url = data.get("image_url")
        self.filename = data.get("filename")


class CommunityIdQueryI(BaseComponent):
    def __init__(self, data: schemas.CommunityIdQueryI) -> None:
        self.id = data.get("id")


class CommunityIdQuery(BaseComponent):
    def __init__(self, data: schemas.CommunityIdQuery) -> None:
        self.id = data.get("id")


class MultiCommunityResponse(BaseComponent):
    def __init__(self, data: schemas.MultiCommunityResponse) -> None:
        self.multi_community_view = data.get("multi_community_view")


class CreateMultiCommunity(BaseComponent):
    def __init__(self, data: schemas.CreateMultiCommunity) -> None:
        self.name = data.get("name")
        self.sidebar = data.get("sidebar")
        self.title = data.get("title")
        self.summary = data.get("summary")


class EditMultiCommunity(BaseComponent):
    def __init__(self, data: schemas.EditMultiCommunity) -> None:
        self.deleted = data.get("deleted")
        self.sidebar = data.get("sidebar")
        self.id = data.get("id")
        self.title = data.get("title")
        self.summary = data.get("summary")


class GetMultiCommunityResponse(BaseComponent):
    def __init__(self, data: schemas.GetMultiCommunityResponse) -> None:
        self.multi_community_view = data.get("multi_community_view")
        self.communities = data.get("communities")


class GetMultiCommunityI(BaseComponent):
    def __init__(self, data: schemas.GetMultiCommunityI) -> None:
        self.id = data.get("id")
        self.name = data.get("name")


class CreateOrDeleteMultiCommunityEntry(BaseComponent):
    def __init__(self, data: schemas.CreateOrDeleteMultiCommunityEntry) -> None:
        self.community_id = data.get("community_id")
        self.id = data.get("id")


class PagedResponse_MultiCommunityView_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_MultiCommunityView_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListMultiCommunitiesI(BaseComponent):
    def __init__(self, data: schemas.ListMultiCommunitiesI) -> None:
        self.sort = data.get("sort")
        self.time_range_seconds = data.get("time_range_seconds")
        self.search_term = data.get("search_term")
        self.page_cursor = data.get("page_cursor")
        self.type_ = data.get("type_")
        self.creator_id = data.get("creator_id")
        self.search_title_only = data.get("search_title_only")
        self.limit = data.get("limit")


class FollowMultiCommunity(BaseComponent):
    def __init__(self, data: schemas.FollowMultiCommunity) -> None:
        self.multi_community_id = data.get("multi_community_id")
        self.follow = data.get("follow")


class EditCommunityNotifications(BaseComponent):
    def __init__(self, data: schemas.EditCommunityNotifications) -> None:
        self.community_id = data.get("community_id")
        self.mode = data.get("mode")


class EditPostNotifications(BaseComponent):
    def __init__(self, data: schemas.EditPostNotifications) -> None:
        self.mode = data.get("mode")
        self.post_id = data.get("post_id")


class LocalUserInvite(BaseComponent):
    def __init__(self, data: schemas.LocalUserInvite) -> None:
        self.uses_count = data.get("uses_count")
        self.id = data.get("id")
        self.expires_at = data.get("expires_at")
        self.published_at = data.get("published_at")
        self.max_uses = data.get("max_uses")
        self.token = data.get("token")


class CreateInvitationResponse(BaseComponent):
    def __init__(self, data: schemas.CreateInvitationResponse) -> None:
        self.invite = data.get("invite")


class CreateInvitation(BaseComponent):
    def __init__(self, data: schemas.CreateInvitation) -> None:
        self.expires_at = data.get("expires_at")
        self.max_uses = data.get("max_uses")


class RevokeInvitation(BaseComponent):
    def __init__(self, data: schemas.RevokeInvitation) -> None:
        self.token = data.get("token")


class PagedResponse_LocalUserInvite_(BaseComponent):
    def __init__(self, data: schemas.PagedResponse_LocalUserInvite_) -> None:
        self.prev_page = data.get("prev_page")
        self.items = data.get("items")
        self.next_page = data.get("next_page")


class ListInvitationsI(BaseComponent):
    def __init__(self, data: schemas.ListInvitationsI) -> None:
        self.limit = data.get("limit")
        self.page_cursor = data.get("page_cursor")


class NodeInfoSoftware(BaseComponent):
    def __init__(self, data: schemas.NodeInfoSoftware) -> None:
        self.repository = data.get("repository")
        self.homepage = data.get("homepage")
        self.name = data.get("name")
        self.version = data.get("version")


class NodeInfoUsers(BaseComponent):
    def __init__(self, data: schemas.NodeInfoUsers) -> None:
        self.activeHalfyear = data.get("activeHalfyear")
        self.total = data.get("total")
        self.activeMonth = data.get("activeMonth")


class NodeInfoUsage(BaseComponent):
    def __init__(self, data: schemas.NodeInfoUsage) -> None:
        self.users = data.get("users")
        self.localPosts = data.get("localPosts")
        self.localComments = data.get("localComments")


class NodeInfoServices(BaseComponent):
    def __init__(self, data: schemas.NodeInfoServices) -> None:
        self.outbound = data.get("outbound")
        self.inbound = data.get("inbound")


class NodeInfo(BaseComponent):
    def __init__(self, data: schemas.NodeInfo) -> None:
        self.services = data.get("services")
        self.software = data.get("software")
        self.openRegistrations = data.get("openRegistrations")
        self.usage = data.get("usage")
        self.protocols = data.get("protocols")
        self.metadata = data.get("metadata")
        self.version = data.get("version")
