import json

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import Client, TestCase

from apps.signals.models import Signal

User = get_user_model()


class SignalApiTests(TestCase):
    def setUp(self):
        cache.clear()
        self.owner = User.objects.create_user(
            username="owner",
            password="pw",
            is_staff=True,
            is_superuser=True,
        )
        self.non_staff = User.objects.create_user(
            username="guest_user",
            password="pw",
            is_staff=False,
        )

    def test_guest_submit_rate_limit_and_moderation_flow(self):
        guest = Client()

        # 1. Guest submits a signal
        resp = guest.post(
            "/api/signals",
            data=json.dumps({"source": "访客A", "message": "测试一下这个丝滑博客"}),
            content_type="application/json",
            REMOTE_ADDR="10.0.0.5",
        )
        self.assertEqual(resp.status_code, 200)
        sig_id = resp.json()["id"]

        # 2. Immediate duplicate from same IP is rate limited
        resp_rate = guest.post(
            "/api/signals",
            data=json.dumps({"source": "访客A", "message": "第二条"}),
            content_type="application/json",
            REMOTE_ADDR="10.0.0.5",
        )
        self.assertEqual(resp_rate.status_code, 429)

        # 3. Public GET does not expose pending signals
        public_list = guest.get("/api/signals").json()["data"]
        self.assertEqual(public_list, [])

        # 4. Anonymous or non-staff cannot access pending list
        self.assertEqual(guest.get("/api/signals?scope=pending").status_code, 401)
        guest.force_login(self.non_staff)
        self.assertEqual(guest.get("/api/signals?scope=pending").status_code, 403)

        # 5. Staff session with CSRF approves signal
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.force_login(self.owner)
        me_resp = csrf_client.get("/api/auth/me")
        csrf_token = me_resp.cookies["csrftoken"].value

        pending_resp = csrf_client.get("/api/signals?scope=pending")
        self.assertEqual(pending_resp.status_code, 200)
        self.assertEqual(len(pending_resp.json()["data"]), 1)

        # PATCH without CSRF token must fail
        no_csrf = csrf_client.patch(
            "/api/signals",
            data=json.dumps({"id": sig_id, "status": "approved"}),
            content_type="application/json",
        )
        self.assertEqual(no_csrf.status_code, 403)

        # PATCH with CSRF token succeeds
        ok_patch = csrf_client.patch(
            "/api/signals",
            data=json.dumps({"id": sig_id, "status": "approved"}),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=csrf_token,
        )
        self.assertEqual(ok_patch.status_code, 200)

        # Public GET now returns approved signal without leaking clientIp
        approved_list = Client().get("/api/signals").json()["data"]
        self.assertEqual(len(approved_list), 1)
        self.assertEqual(approved_list[0]["source"], "访客A")
        self.assertNotIn("clientIp", approved_list[0])
