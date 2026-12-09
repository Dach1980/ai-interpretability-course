from django.test import SimpleTestCase, override_settings
from django.urls import resolve, Resolver404, reverse

@override_settings(ROOT_URLCONF="dch_auth.beta_urls")
class BetaRouteTests(SimpleTestCase):
    def test_only_expected_routes(self):
        for name in ("account_login","account_logout","account_reset_password","student_preview","student_preview_update"):
            self.assertEqual(resolve(reverse(name)).url_name, name)
        for path in ("/accounts/signup/","/accounts/email/","/admin/","/learner/"):
            with self.assertRaises(Resolver404):
                resolve(path)

from django.test import TestCase
from django.contrib.auth import get_user_model
from allauth.account.models import EmailAddress

@override_settings(ROOT_URLCONF="dch_auth.beta_urls", DCH_STUDENT_PREVIEW=True,
                   DCH_BETA_EMAILS=frozenset({"invited@example.invalid"}),
                   ACCOUNT_SIGNUP_ENABLED=False)
class BetaAccessTests(TestCase):
    def test_verified_noninvite_denied_and_invite_can_read(self):
        for email in ("invited@example.invalid","other@example.invalid"):
            user=get_user_model().objects.create_user(username=email,email=email,password="Only-test-12345!")
            EmailAddress.objects.create(user=user,email=email,primary=True,verified=True)
            self.client.force_login(user)
            expected=200 if email.startswith("invited") else 403
            self.assertEqual(self.client.get(reverse("student_preview"),secure=True).status_code,expected)
            if expected==403:
                self.assertEqual(self.client.post(reverse("student_preview_update"),{"lesson_uid":"les-a-0001","completed":"true"},secure=True).status_code,403)

    def test_invited_browser_workflow(self):
        from django.core import mail
        from django.core.cache import cache
        cache.clear()
        email="invited@example.invalid"
        pw="Only-test-12345!"
        user=get_user_model().objects.create_user(username="invited",email=email,password=pw)
        EmailAddress.objects.create(user=user,email=email,primary=True,verified=True)
        self.assertEqual(self.client.get(reverse("account_login"),secure=True).status_code,200)
        self.assertEqual(self.client.post(reverse("account_login"),{"login":email,"password":pw},secure=True).status_code,302)
        self.assertEqual(self.client.get(reverse("student_preview"),secure=True).status_code,200)
        self.assertEqual(self.client.post(reverse("student_preview_update"),{"lesson_uid":"les-a-0001","completed":"true"},secure=True).status_code,302)
        self.assertContains(self.client.get(reverse("student_preview"),secure=True),'id="completed-count">1')
        self.assertEqual(self.client.post(reverse("account_logout"),secure=True).status_code,302)
        self.assertEqual(self.client.get(reverse("student_preview"),secure=True).status_code,403)
        self.assertEqual(self.client.get(reverse("account_reset_password"),secure=True).status_code,200)
        self.assertEqual(self.client.post(reverse("account_reset_password"),{"email":email},secure=True).status_code,302)
        self.assertEqual(len(mail.outbox),1)

    def test_branded_login_preserves_form_and_safe_redirect(self):
        response = self.client.get(reverse("account_login"), {"next": "/student-preview/?lang=en"}, secure=True)
        self.assertTemplateUsed(response, "learner/beta_login.html")
        self.assertContains(response, 'id="password-toggle"')
        self.assertContains(response, 'type="password"')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertContains(response, 'name="next" value="/student-preview/?lang=en"')
        self.assertContains(response, reverse("account_reset_password"))

    def test_dashboard_profile_progress_and_isolation(self):
        email="invited@example.invalid"
        user=get_user_model().objects.create_user(username="invited",email=email,password="Only-test-12345!")
        EmailAddress.objects.create(user=user,email=email,primary=True,verified=True)
        self.client.force_login(user)
        url=reverse("student_preview")
        update=reverse("student_preview_update")
        response=self.client.get(url,secure=True)
        self.assertTemplateUsed(response,"learner/beta_dashboard.html")
        self.assertContains(response,'id="course-progress"')
        self.assertContains(response, 'dch-titanium-v3-metallic-transparent.png')
        self.assertEqual(sum(x['total'] for x in response.context['track_progress']), response.context['total'])
        self.assertEqual(sum(x['completed'] for x in response.context['planet_progress']), response.context['completed_count'])
        self.assertContains(response,'id="lesson-search"')
        self.assertContains(response,reverse("account_logout"))
        self.assertEqual(self.client.post(update,{"operation":"profile","first_name":"Dmitry","last_name":"Test"},secure=True).status_code,302)
        user.refresh_from_db()
        self.assertEqual(user.first_name,"Dmitry")
        self.assertContains(self.client.get(url,secure=True),"Dmitry Test")
        self.assertEqual(self.client.post(update,{"operation":"profile","first_name":"X","user_id":999},secure=True).status_code,400)
        self.assertEqual(self.client.post(update,{"lesson_uid":"les-a-0001","completed":"true","bookmarked":"true"},secure=True).status_code,302)
        self.assertNotContains(self.client.get(url,{"filter":"pending"},secure=True),'data-uid="les-a-0001"')
        self.assertContains(self.client.get(url,{"filter":"completed"},secure=True),'data-uid="les-a-0001"')
        self.client.logout()
        self.assertEqual(self.client.post(update,{"operation":"profile","first_name":"X"},secure=True).status_code,403)
        user.refresh_from_db()
        self.assertEqual(user.first_name,"Dmitry")
