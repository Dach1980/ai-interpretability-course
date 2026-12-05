import re

from allauth.account.models import EmailAddress
from django.contrib.auth import get_user_model
from django.core import mail
from django.core.cache import cache
from django.test import Client, TestCase, override_settings
from django.db import IntegrityError, transaction
from django.urls import resolve, reverse
from .models import Progress

User = get_user_model()
PW = "synthetic-only-A9!moon"

class GateTests(TestCase):
    def setUp(self):
        cache.clear()

    def test_registration_closed_server_side(self):
        self.client.post(reverse("account_signup"), {"email": "new@example.invalid", "password1": PW, "password2": PW})
        self.assertFalse(User.objects.exists())
        self.assertEqual(len(mail.outbox), 0)

    @override_settings(DCH_SYNTHETIC_SIGNUP=True)
    def test_synthetic_signup_requires_confirmation(self):
        self.client.post(reverse("account_signup"), {"email": "new@example.invalid", "password1": PW, "password2": PW})
        user = User.objects.get(email="new@example.invalid")
        self.assertTrue(user.check_password(PW))
        self.assertFalse(EmailAddress.objects.get(user=user).verified)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(self.client.get(reverse("cabinet")).status_code, 403)

    def test_anonymous_and_unverified_cannot_read_or_write(self):
        self.assertEqual(self.client.get(reverse("cabinet")).status_code, 403)
        self.assertEqual(self.client.post(reverse("progress"), {"lesson_uid": "les-a-0001", "completed": "true"}).status_code, 403)
        user = User.objects.create_user(username="a", email="a@example.invalid", password=PW)
        EmailAddress.objects.create(user=user, email=user.email, primary=True, verified=False)
        self.client.force_login(user)
        self.assertEqual(self.client.get(reverse("cabinet")).status_code, 403)
        self.assertFalse(Progress.objects.exists())

    def test_verified_owner_isolation_and_idempotent_updates(self):
        a = User.objects.create_user(username="a", email="a@example.invalid", password=PW)
        b = User.objects.create_user(username="b", email="b@example.invalid", password=PW)
        for u in (a, b):
            EmailAddress.objects.create(user=u, email=u.email, primary=True, verified=True)
        self.client.force_login(a)
        for _ in range(2):
            self.assertEqual(self.client.post(reverse("progress"), {"lesson_uid": "les-a-0001", "completed": "true"}).status_code, 200)
        self.assertEqual(Progress.objects.count(), 1)
        self.assertEqual(self.client.post(reverse("progress"), {"lesson_uid": "les-a-0001", "user_id": b.pk, "completed": "false"}).status_code, 400)
        self.assertEqual(self.client.post(reverse("progress"), {"lesson_uid": "not-published", "completed": "true"}).status_code, 400)
        self.assertEqual(self.client.get(reverse("cabinet")).json()["progress"][0]["completed"], True)
        self.client.force_login(b)
        self.assertEqual(self.client.get(reverse("cabinet")).json()["progress"], [])

    def test_csrf_required_for_progress(self):
        user = User.objects.create_user(username="a", email="a@example.invalid", password=PW)
        EmailAddress.objects.create(user=user, email=user.email, primary=True, verified=True)
        client = Client(enforce_csrf_checks=True)
        client.force_login(user)
        self.assertEqual(client.post(reverse("progress"), {"lesson_uid": "les-a-0001", "completed": "true"}).status_code, 403)

    @override_settings(DCH_SYNTHETIC_SIGNUP=True)
    def test_confirm_email_then_login_and_logout(self):
        self.client.post(reverse("account_signup"), {"email": "lifecycle@example.invalid", "password1": PW, "password2": PW}, secure=True)
        user = User.objects.get(email="lifecycle@example.invalid")
        address = EmailAddress.objects.get(user=user)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, [user.email])
        # Use the actual signed URL sent by allauth; regenerating a token
        # can cross a timestamp boundary and produce a different signature.
        routes = re.findall(r"https://testserver(/accounts/confirm-email/[^/\s]+/)", mail.outbox[0].body)
        self.assertEqual(len(routes), 1)
        route = routes[0]
        self.assertEqual(resolve(route).url_name, "account_confirm_email")
        self.client.get(route, secure=True)
        address.refresh_from_db()
        self.assertFalse(address.verified)
        self.client.post(route, secure=True)
        address.refresh_from_db()
        self.assertTrue(address.verified)
        self.client.logout()
        self.client.post(reverse("account_login"), {"login": user.email, "password": PW}, secure=True)
        self.assertEqual(self.client.get(reverse("cabinet"), secure=True).status_code, 200)
        self.client.post(reverse("account_logout"), secure=True)
        self.assertEqual(self.client.get(reverse("cabinet"), secure=True).status_code, 403)

    def test_database_uniqueness_and_account_deletion_cascade(self):
        user = User.objects.create_user(username="delete-me", email="delete-me@example.invalid", password=PW)
        EmailAddress.objects.create(user=user, email=user.email, primary=True, verified=True)
        Progress.objects.create(user=user, lesson_uid="les-a-0001", completed=True)
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Progress.objects.create(user=user, lesson_uid="les-a-0001", bookmarked=True)
        self.assertEqual(Progress.objects.filter(user=user).count(), 1)
        user.delete()
        self.assertFalse(Progress.objects.exists())
        self.assertFalse(EmailAddress.objects.filter(email="delete-me@example.invalid").exists())


class PasswordRecoveryTests(TestCase):
    def setUp(self):
        cache.clear()

    def test_verified_account_reset_request_uses_private_mail_fixture(self):
        user = User.objects.create_user(username="recover", email="recover@example.invalid", password=PW)
        EmailAddress.objects.create(user=user, email=user.email, primary=True, verified=True)
        response = self.client.post(reverse("account_reset_password"), {"email": user.email}, secure=True)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, [user.email])
        self.assertIn("https://testserver/accounts/password/reset/key/", mail.outbox[0].body)
        user.refresh_from_db()
        self.assertTrue(user.check_password(PW))

    def test_reset_request_requires_csrf(self):
        client = Client(enforce_csrf_checks=True)
        response = client.post(reverse("account_reset_password"), {"email": "unused@example.invalid"}, secure=True)
        self.assertEqual(response.status_code, 403)
        self.assertFalse(User.objects.exists())

    def test_reset_link_changes_password_and_cannot_be_reused(self):
        user = User.objects.create_user(username="reset-life", email="reset-life@example.invalid", password=PW)
        EmailAddress.objects.create(user=user, email=user.email, primary=True, verified=True)
        self.client.post(reverse("account_reset_password"), {"email": user.email}, secure=True)
        routes = re.findall(r"https://testserver(/accounts/password/reset/key/[^/\s]+/)", mail.outbox[0].body)
        self.assertEqual(len(routes), 1)
        route = routes[0]
        response = self.client.get(route, secure=True)
        self.assertEqual(response.status_code, 302)
        form_url = response["Location"]
        new_password = "New-synthetic-A9!sunrise"
        self.client.post(form_url, {"password1": new_password, "password2": new_password}, secure=True)
        user.refresh_from_db()
        self.assertTrue(user.check_password(new_password))
        self.assertFalse(user.check_password(PW))
        replay = Client()
        response = replay.get(route, secure=True)
        if response.status_code == 302:
            replay.post(response["Location"], {"password1": PW, "password2": PW}, secure=True)
        else:
            replay.post(route, {"password1": PW, "password2": PW}, secure=True)
        user.refresh_from_db()
        self.assertTrue(user.check_password(new_password))
        self.client.logout()
        self.client.post(reverse("account_login"), {"login": user.email, "password": new_password}, secure=True)
        self.assertEqual(self.client.get(reverse("cabinet"), secure=True).status_code, 200)
        self.client.post(reverse("account_logout"), secure=True)
        self.assertEqual(self.client.get(reverse("cabinet"), secure=True).status_code, 403)

    def test_logout_get_does_not_end_session_and_post_requires_csrf(self):
        user = User.objects.create_user(username="logout-test", email="logout-test@example.invalid", password=PW)
        EmailAddress.objects.create(user=user, email=user.email, primary=True, verified=True)
        client = Client(enforce_csrf_checks=True)
        client.force_login(user)
        client.get(reverse("account_logout"), secure=True)
        self.assertEqual(client.get(reverse("cabinet"), secure=True).status_code, 200)
        self.assertEqual(client.post(reverse("account_logout"), secure=True).status_code, 403)
        self.assertEqual(client.get(reverse("cabinet"), secure=True).status_code, 200)

    @override_settings(DCH_SYNTHETIC_SIGNUP=True)
    def test_confirmation_post_requires_csrf(self):
        self.client.post(reverse("account_signup"), {"email":"confirm-csrf@example.invalid","password1":PW,"password2":PW}, secure=True)
        address = EmailAddress.objects.get(email="confirm-csrf@example.invalid")
        route = re.findall(r"https://testserver(/accounts/confirm-email/[^/\s]+/)", mail.outbox[0].body)[0]
        client = Client(enforce_csrf_checks=True)
        client.get(route, secure=True)
        self.assertEqual(client.post(route, secure=True).status_code, 403)
        address.refresh_from_db()
        self.assertFalse(address.verified)
