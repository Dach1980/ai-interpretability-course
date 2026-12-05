from django.contrib.auth import get_user_model
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from allauth.account.models import EmailAddress
from .models import Progress
from .student_preview import CATALOG

class StudentPreviewDisabledTests(TestCase):
    def test_disabled_by_default(self):
        self.assertEqual(self.client.get(reverse("student_preview")).status_code, 404)
        self.assertEqual(self.client.post(reverse("student_preview_update")).status_code, 404)

@override_settings(DCH_STUDENT_PREVIEW=True)
class StudentPreviewTests(TestCase):
    def setUp(self):
        self.a = get_user_model().objects.create_user(username="a",email="a@example.invalid",password="Synthetic-only-A9!moon")
        self.b = get_user_model().objects.create_user(username="b",email="b@example.invalid",password="Synthetic-only-A9!moon")
        EmailAddress.objects.create(user=self.a,email=self.a.email,primary=True,verified=True)
        EmailAddress.objects.create(user=self.b,email=self.b.email,primary=True,verified=False)
        self.url = reverse("student_preview")
        self.update = reverse("student_preview_update")

    def test_anonymous_and_unverified(self):
        self.assertEqual(self.client.get(self.url).status_code,403)
        self.client.force_login(self.b)
        self.assertEqual(self.client.get(self.url).status_code,403)
        self.assertEqual(self.client.post(self.update,{"lesson_uid":"les-a-0001","completed":"true"}).status_code,403)
        self.assertFalse(Progress.objects.exists())

    def test_catalog_locales_and_write_scope(self):
        self.client.force_login(self.a)
        self.assertEqual(len(CATALOG),58)
        lesson = next(item for item in CATALOG if item["uid"] == "les-a-0186")
        self.assertEqual(lesson["code"], "10.2.2")
        anchors = next(item for item in CATALOG if item["uid"] == "les-a-0189")
        self.assertEqual(anchors["code"], "11.1.2")
        self.assertEqual(set(anchors["url_i18n"]), {"ru", "en", "zh"})
        self.assertEqual(set(lesson["url_i18n"]), {"ru", "en", "zh"})
        for lang,html_lang in (("ru","ru"),("en","en"),("zh","zh-CN")):
            response=self.client.get(self.url,{"lang":lang},secure=True)
            self.assertContains(response,'lang="'+html_lang+'"')
            self.assertContains(response,'data-uid=',count=58)
            self.assertContains(response,'name="lesson_uid"',count=116)
            self.assertIn("no-store",response["Cache-Control"])
            self.assertEqual(response["Referrer-Policy"],"same-origin")
            self.assertContains(response, 'name="referrer" content="same-origin"')
            self.assertEqual(response["X-Robots-Tag"],"noindex, nofollow")
        self.assertEqual(self.client.post(self.update,{"lesson_uid":"not-published","completed":"true"}).status_code,400)

    def test_all_published_lessons_writable(self):
        self.client.force_login(self.a)
        for item in CATALOG:
            self.assertEqual(self.client.post(self.update, {"lesson_uid": item["uid"], "completed": "true", "bookmarked": "true"}).status_code, 302)
        self.assertEqual(Progress.objects.filter(user=self.a, completed=True, bookmarked=True).count(), 58)
        self.assertFalse(Progress.objects.filter(user=self.b).exists())

    def test_persistence_filters_and_owner_isolation(self):
        self.client.force_login(self.a)
        for fields in ({"completed":"true"},{"bookmarked":"true"},{"completed":"true"}):
            self.assertRedirects(self.client.post(self.update+"?lang=en&filter=bookmarked",{"lesson_uid":"les-a-0001",**fields}),self.url+"?lang=en&filter=bookmarked",fetch_redirect_response=False)
        self.assertEqual(Progress.objects.count(),1)
        p=Progress.objects.get(user=self.a)
        self.assertTrue(p.completed and p.bookmarked)
        self.assertContains(self.client.get(self.url,{"filter":"bookmarked"}),'data-uid=',count=1)
        EmailAddress.objects.filter(user=self.b).update(verified=True)
        self.client.force_login(self.b)
        self.assertNotContains(self.client.get(self.url,{"filter":"bookmarked"}),'data-uid=')
        self.assertEqual(self.client.post(self.update,{"lesson_uid":"les-a-0001","user_id":self.a.pk,"completed":"false"}).status_code,400)
        p.refresh_from_db()
        self.assertTrue(p.completed)

    def test_csrf_and_actual_login_session(self):
        client=Client(enforce_csrf_checks=True)
        # Actual authentication via allauth, rather than a forged browser session.
        client.get(reverse("account_login"),secure=True)
        token=client.cookies["csrftoken"].value
        response=client.post(reverse("account_login"),{"login":self.a.email,"password":"Synthetic-only-A9!moon","csrfmiddlewaretoken":token},secure=True,HTTP_ORIGIN="https://testserver")
        self.assertEqual(response.status_code,302)
        page=client.get(self.url,secure=True)
        self.assertEqual(page.status_code,200)
        token=client.cookies["csrftoken"].value
        self.assertEqual(client.post(self.update,{"lesson_uid":"les-a-0001","completed":"true"},secure=True,HTTP_ORIGIN="https://testserver").status_code,403)
        self.assertEqual(client.post(self.update,{"lesson_uid":"les-a-0001","completed":"true","csrfmiddlewaretoken":token},secure=True,HTTP_ORIGIN="https://testserver").status_code,302)
        self.assertTrue(Progress.objects.get(user=self.a).completed)
        self.assertEqual(client.post(reverse("account_logout"),{"csrfmiddlewaretoken":token},secure=True,HTTP_ORIGIN="https://testserver").status_code,302)
        self.assertEqual(client.get(self.url,secure=True).status_code,403)
