from allauth.account.models import EmailAddress
from allauth.core.exceptions import ImmediateHttpResponse
from allauth.socialaccount.models import SocialAccount, SocialApp, SocialLogin
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from django.test import Client, RequestFactory, TestCase, override_settings
from django.urls import reverse

from apps.accounts.adapters import OwnerOnlyAccountAdapter, OwnerOnlySocialAccountAdapter
from apps.accounts.providers.linuxdo.provider import LinuxDoProvider

User = get_user_model()


class OwnerOnlyAuthTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.owner = User.objects.create_user(
            username="site_owner",
            email="owner@example.com",
            password="dev-password-123",
            is_staff=True,
            is_superuser=True,
        )
        self.non_staff = User.objects.create_user(
            username="ordinary_user",
            email="user@example.com",
            password="user-password-123",
            is_staff=False,
        )

    def test_public_signup_is_closed(self):
        req = self.factory.get("/accounts/signup/")
        self.assertFalse(OwnerOnlyAccountAdapter().is_open_for_signup(req))

        client = Client()
        resp = client.get("/accounts/signup/")
        self.assertIn(resp.status_code, (200, 403))
        if resp.status_code == 200:
            self.assertNotContains(resp, 'name="password1"')

    def test_unbound_social_login_is_rejected_without_creating_user(self):
        adapter = OwnerOnlySocialAccountAdapter()
        req = self.factory.get("/accounts/linuxdo/login/callback/")
        req.user = AnonymousUser()

        account = SocialAccount(provider="linuxdo", uid="99999", extra_data={"username": "stranger"})
        sociallogin = SocialLogin(account=account)
        self.assertFalse(adapter.is_open_for_signup(req, sociallogin))

        with self.assertRaises(ImmediateHttpResponse) as ctx:
            adapter.pre_social_login(req, sociallogin)
        self.assertEqual(ctx.exception.response.status_code, 302)
        self.assertIn("auth_error=unregistered_owner", ctx.exception.response["Location"])
        self.assertEqual(User.objects.count(), 2)
        self.assertEqual(SocialAccount.objects.count(), 0)

    def test_bound_non_staff_user_is_rejected(self):
        account = SocialAccount.objects.create(
            user=self.non_staff,
            provider="google",
            uid="google-non-staff",
        )
        sociallogin = SocialLogin(user=self.non_staff, account=account)
        req = self.factory.get("/accounts/google/login/callback/")
        req.user = AnonymousUser()

        with self.assertRaises(ImmediateHttpResponse) as ctx:
            OwnerOnlySocialAccountAdapter().pre_social_login(req, sociallogin)
        self.assertIn("auth_error=not_staff", ctx.exception.response["Location"])

    def test_bound_owner_login_is_allowed_and_sensitive_data_stripped(self):
        account = SocialAccount.objects.create(
            user=self.owner,
            provider="linuxdo",
            uid="linuxdo-owner-1",
            extra_data={"username": "boss", "api_key": "should-be-removed"},
        )
        sociallogin = SocialLogin(user=self.owner, account=account)
        req = self.factory.get("/accounts/linuxdo/login/callback/")
        req.user = AnonymousUser()

        OwnerOnlySocialAccountAdapter().pre_social_login(req, sociallogin)
        self.assertNotIn("api_key", sociallogin.account.extra_data)

    def test_authenticated_owner_can_connect_second_provider(self):
        account = SocialAccount(provider="google", uid="google-owner-1")
        sociallogin = SocialLogin(account=account)
        req = self.factory.get("/accounts/google/login/callback/")
        req.user = self.owner

        OwnerOnlySocialAccountAdapter().pre_social_login(req, sociallogin)

    def test_linuxdo_provider_extracts_fields_without_email_and_strips_secrets(self):
        app = SocialApp(provider="linuxdo", name="LINUX DO", client_id="id", secret="sec")
        provider = LinuxDoProvider(request=self.factory.get("/"), app=app)
        self.assertEqual(reverse("linuxdo_login"), "/accounts/linuxdo/login/")
        self.assertEqual(reverse("linuxdo_callback"), "/accounts/linuxdo/login/callback/")
        raw = {
            "id": 12345,
            "username": "linus",
            "name": "Linus",
            "avatar_url": "https://linux.do/avatar.png",
            "trust_level": 3,
            "api_key": "leaked-secret",
        }
        self.assertEqual(provider.extract_uid(raw), "12345")
        self.assertEqual(
            provider.extract_common_fields(raw),
            {"username": "linus", "name": "Linus", "email": ""},
        )
        extra = provider.extract_extra_data(raw)
        self.assertNotIn("api_key", extra)
        self.assertEqual(extra["trust_level"], 3)

    @override_settings(
        ALLOW_DEV_PASSWORD_LOGIN=False,
        SOCIALACCOUNT_PROVIDERS={
            "google": {"APPS": [{"client_id": "g-id", "secret": "g-sec", "key": ""}]},
            "linuxdo": {"APPS": [{"client_id": "l-id", "secret": "l-sec", "key": ""}]},
        },
    )
    def test_admin_login_page_shows_oauth_buttons_only_when_dev_password_disabled(self):
        client = Client()
        resp = client.get("/admin/login/")
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "使用 Google 账号登录")
        self.assertContains(resp, "使用 LINUX DO 登录")
        self.assertNotContains(resp, 'id="login-form"')

    def test_auth_me_endpoint(self):
        client = Client()
        resp = client.get("/api/auth/me")
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(resp.json()["authenticated"])

        client.force_login(self.owner)
        resp2 = client.get("/api/auth/me")
        self.assertEqual(resp2.status_code, 200)
        data = resp2.json()
        self.assertTrue(data["authenticated"])
        self.assertTrue(data["isStaff"])
        self.assertEqual(data["username"], "site_owner")


class PasswordlessGoogleBootstrapTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.adapter = OwnerOnlySocialAccountAdapter()

    def _make_request(self, path: str):
        from django.contrib.messages.storage.fallback import FallbackStorage
        from django.contrib.sessions.middleware import SessionMiddleware

        req = self.factory.get(path)
        SessionMiddleware(lambda r: None).process_request(req)
        req.session.save()
        req._messages = FallbackStorage(req)  # type: ignore[attr-defined]
        req.user = AnonymousUser()
        return req

    @override_settings(OWNER_GOOGLE_EMAIL="owner@gmail.com")
    def test_first_verified_owner_google_login_bootstraps_and_locks_afterwards(self):
        from allauth.core.context import request_context
        from allauth.socialaccount.internal.flows.login import complete_login
        from allauth.socialaccount.providers.google.provider import GoogleProvider

        req = self._make_request("/accounts/google/login/callback/")
        app = SocialApp(provider="google", name="Google", client_id="g-id", secret="g-sec")
        provider = GoogleProvider(request=req, app=app)

        with request_context(req):
            # Unverified matching email must be rejected
            unverified_account = SocialAccount(
                provider="google",
                uid="g-unverified",
                extra_data={"email": "owner@gmail.com", "email_verified": False},
            )
            unverified_login = SocialLogin(
                provider=provider,
                account=unverified_account,
                email_addresses=[EmailAddress(email="owner@gmail.com", verified=False, primary=True)],
            )
            resp_unverified = complete_login(req, unverified_login)
            self.assertEqual(resp_unverified.status_code, 302)
            self.assertIn("auth_error=unregistered_owner", resp_unverified["Location"])
            self.assertEqual(User.objects.count(), 0)

            # Wrong email must be rejected
            other_account = SocialAccount(
                provider="google",
                uid="g-other",
                extra_data={"email": "stranger@gmail.com", "email_verified": True},
            )
            other_login = SocialLogin(
                provider=provider,
                account=other_account,
                email_addresses=[EmailAddress(email="stranger@gmail.com", verified=True, primary=True)],
            )
            resp_other = complete_login(req, other_login)
            self.assertEqual(resp_other.status_code, 302)
            self.assertIn("auth_error=unregistered_owner", resp_other["Location"])
            self.assertEqual(User.objects.count(), 0)

            # Matching verified email creates passwordless superuser once and logs in
            owner_account = SocialAccount(
                provider="google",
                uid="g-owner",
                extra_data={"email": "owner@gmail.com", "email_verified": True},
            )
            owner_login = SocialLogin(
                provider=provider,
                account=owner_account,
                email_addresses=[EmailAddress(email="owner@gmail.com", verified=True, primary=True)],
            )
            resp_ok = complete_login(req, owner_login)
            self.assertEqual(resp_ok.status_code, 302)
            self.assertEqual(resp_ok["Location"], "/admin/")
            self.assertTrue(owner_login.is_existing)
            self.assertTrue(owner_login.user.is_superuser)
            self.assertTrue(owner_login.user.is_staff)
            self.assertFalse(owner_login.user.has_usable_password())

        # Any further unbound login with same email and different uid is blocked once owner exists
        req2 = self._make_request("/accounts/google/login/callback/")
        with request_context(req2):
            second_account = SocialAccount(
                provider="google",
                uid="g-second-uid",
                extra_data={"email": "owner@gmail.com", "email_verified": True},
            )
            second_login = SocialLogin(
                provider=provider,
                account=second_account,
                email_addresses=[EmailAddress(email="owner@gmail.com", verified=True, primary=True)],
            )
            resp_blocked = complete_login(req2, second_login)
            self.assertEqual(resp_blocked.status_code, 302)
            self.assertIn("auth_error=unregistered_owner", resp_blocked["Location"])
            self.assertEqual(User.objects.count(), 1)


class AuthAndAdminTemplateTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(
            username="template_owner",
            email="owner@example.com",
            password="dev-password-123",
            is_staff=True,
            is_superuser=True,
        )

    def test_accounts_login_and_admin_login_render_unified_theme(self):
        client = Client()
        for path in ("/accounts/login/", "/admin/login/"):
            resp = client.get(path)
            self.assertEqual(resp.status_code, 200)
            self.assertContains(resp, "@jawstitch")
            self.assertContains(resp, "icon.svg")
            self.assertNotContains(resp, "菜单:")

    def test_socialaccount_connections_uses_rice_paper_layout(self):
        client = Client()
        client.force_login(self.owner)
        resp = client.get("/accounts/3rdparty/")
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "@jawstitch")
        self.assertNotContains(resp, "菜单:")
