"""Real browser acceptance against a disposable Django test server.
Never runs against the VPS or a real account/database.
"""
import os
import unittest

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import LiveServerTestCase, override_settings
from allauth.account.models import EmailAddress
from .models import Progress

ENABLED = os.environ.get("DCH_AUTH_BROWSER_TESTS") == "1"
if ENABLED:
    from playwright.sync_api import sync_playwright


@unittest.skipUnless(ENABLED, "Explicit isolated browser job required")
@override_settings(DCH_STUDENT_PREVIEW=True, STATIC_URL="/static/")
class StudentBrowserTests(LiveServerTestCase):
    host = "localhost"

    def setUp(self):
        cache.clear()
        self.a = self.user("a", True)
        self.b = self.user("b", True)
        self.c = self.user("c", False)

    def user(self, label, verified):
        u = get_user_model().objects.create_user(
            username=label, email=f"{label}@example.invalid",
            password="Synthetic-only-A9!moon"
        )
        EmailAddress.objects.create(user=u, email=u.email, primary=True, verified=verified)
        return u

    def page(self, **kwargs):
        context = self.browser.new_context(**kwargs)
        page = context.new_page()
        # Browser can contact only the actual disposable Django test server.
        context.route("**/*", lambda route: route.continue_()
                      if route.request.url.startswith(self.live_server_url + "/")
                      else route.abort())
        return context, page

    def login(self, page, user):
        response = page.goto(self.live_server_url + "/student-preview/?lang=en")
        self.assertEqual(response.status, 403)
        page.locator('a[href*="/accounts/login/"]').click()
        page.locator('input[name="login"]').fill(user.email)
        page.locator('input[name="password"]').fill("Synthetic-only-A9!moon")
        page.locator('form[action*="/accounts/login/"] button[type="submit"], form[action*="/accounts/login/"] input[type="submit"]').first.click()
        page.wait_for_url("**/student-preview/?lang=en&filter=all")
        self.assertEqual(page.locator("h1").inner_text(), "Learning cabinet")

    def test_browser_persistent_progress_isolation_locales_and_logout(self):
        # Playwright's sync API owns an asyncio loop on this thread. Complete
        # fixture setup before entering it and inspect ORM only after exit.
        with sync_playwright() as pw:
            self.browser = pw.chromium.launch()
            try:
                context, page = self.page(viewport={"width":390,"height":844}, java_script_enabled=False)
                self.login(page,self.a)
                self.assertEqual(page.locator(".row").count(),56)
                self.assertEqual(page.locator(".row form").count(),112)
                self.assertEqual(page.locator("#published-count").inner_text(),"56")
                row = page.locator('[data-uid="les-a-0001"]')
                for label, counter in (("Completed", "#completed-count"), ("Bookmark", "#bookmark-count")):
                    with page.expect_response(lambda response: "/student-preview/update/" in response.url and response.request.method == "POST") as pending:
                        row.get_by_role("button", name=label, exact=True).click()
                    response = pending.value
                    self.assertEqual(response.status, 302, f"Progress POST returned {response.status}")
                    self.assertEqual(response.headers.get("location"), "/student-preview/?lang=en&filter=all")
                    page.wait_for_url("**/student-preview/?lang=en&filter=all", wait_until="load")
                    self.assertEqual(page.locator(counter).inner_text(), "1")
                page.reload()
                self.assertEqual(page.locator("#completed-count").inner_text(),"1")
                self.assertEqual(page.locator("#bookmark-count").inner_text(),"1")
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                for label, language in (("RU","ru"),("ZH","zh-CN"),("EN","en")):
                    page.locator("header nav").get_by_role("link",name=label,exact=True).click()
                    self.assertEqual(page.locator("html").get_attribute("lang"),language)
                    self.assertEqual(page.locator("#completed-count").inner_text(),"1")
                session = next(c for c in context.cookies() if c["name"]=="sessionid")
                self.assertTrue(session["httpOnly"])
                self.assertTrue(session["secure"])
                self.assertNotIn(self.a.email,page.url)
                page.get_by_role("button",name="Sign out").click()
                self.assertEqual(page.goto(self.live_server_url+"/student-preview/").status,403)
                _, other = self.page(java_script_enabled=False)
                self.login(other,self.b)
                self.assertEqual(other.locator("#completed-count").inner_text(),"0")
                self.assertEqual(other.locator("#bookmark-count").inner_text(),"0")
            finally:
                self.browser.close()
        self.assertEqual(Progress.objects.filter(user=self.a,completed=True,bookmarked=True).count(),1)
        self.assertFalse(Progress.objects.filter(user=self.b).exists())

    def test_browser_csrf_and_closed_signup(self):
        with sync_playwright() as pw:
            self.browser = pw.chromium.launch()
            try:
                _, page = self.page()
                self.login(page,self.a)
                status = page.evaluate("""async () => {
                    const response=await fetch('/student-preview/update/',{
                        method:'POST',credentials:'same-origin',
                        headers:{'Content-Type':'application/x-www-form-urlencoded'},
                        body:'lesson_uid=les-a-0001&completed=true'
                    });return response.status;
                }""")
                self.assertEqual(status,403)
                _, guest = self.page()
                self.assertEqual(guest.goto(self.live_server_url+"/accounts/signup/").status,200)
                self.assertIn("Регистрация закрыта",guest.locator("body").inner_text())
            finally:
                self.browser.close()
        self.assertFalse(Progress.objects.exists())
        self.assertEqual(get_user_model().objects.count(),3)
