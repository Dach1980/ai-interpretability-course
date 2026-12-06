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
                self.assertEqual(page.locator(".row").count(),58)
                self.assertEqual(page.locator(".row form").count(),116)
                self.assertEqual(page.locator("#published-count").inner_text(),"58")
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

    @override_settings(ROOT_URLCONF="dch_auth.beta_urls", DCH_BETA_EMAILS=frozenset({"a@example.invalid"}))
    def test_beta_login_password_toggle_and_responsive_card(self):
        with sync_playwright() as pw:
            self.browser = pw.chromium.launch()
            try:
                for viewport, theme in (({"width": 390, "height": 844}, "light"), ({"width": 1280, "height": 900}, "dark")):
                    context, page = self.page(viewport=viewport, color_scheme=theme)
                    page.goto(self.live_server_url + "/accounts/login/?next=/student-preview/")
                    password = page.locator('input[name="password"]')
                    toggle = page.locator("#password-toggle")
                    password.fill("Synthetic-only-A9!moon")
                    self.assertEqual(password.get_attribute("type"), "password")
                    toggle.click()
                    self.assertEqual(password.get_attribute("type"), "text")
                    self.assertEqual(toggle.get_attribute("aria-pressed"), "true")
                    toggle.click()
                    self.assertEqual(password.get_attribute("type"), "password")
                    self.assertEqual(password.input_value(), "Synthetic-only-A9!moon")
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                    context.close()
            finally:
                self.browser.close()

    @override_settings(ROOT_URLCONF="dch_auth.beta_urls", DCH_BETA_EMAILS=frozenset({"a@example.invalid"}))
    def test_beta_dashboard_profile_modules_and_progress(self):
        with sync_playwright() as pw:
            self.browser = pw.chromium.launch()
            try:
                for viewport in ({"width":390,"height":844},{"width":1280,"height":900}):
                    context, page = self.page(viewport=viewport)
                    page.goto(self.live_server_url + "/accounts/login/?next=/student-preview/%3Flang%3Den")
                    page.locator('input[name="login"]').fill(self.a.email)
                    page.locator('input[name="password"]').fill("Synthetic-only-A9!moon")
                    page.locator('form[action*="/accounts/login/"] button[type="submit"]').first.click()
                    page.wait_for_url("**/student-preview/?lang=en")
                    self.assertEqual(page.locator("#published-count").inner_text(),"58")
                    page.locator("#first-name").fill("Dmitry")
                    page.locator("#last-name").fill("Test")
                    page.get_by_role("button",name="Save profile").click()
                    page.wait_for_url("**profile=saved")
                    self.assertIn("Dmitry Test",page.locator("h1").inner_text())
                    self.assertGreater(page.locator("details.module").count(),10)
                    page.locator("#lesson-search").fill("1.1.1")
                    row=page.locator('[data-uid="les-a-0001"]')
                    self.assertTrue(row.is_visible())
                    self.assertFalse(page.locator('[data-uid="les-a-0002"]').is_visible())
                    page.locator("#lesson-search").fill("")
                    if row.get_by_role("button",name="Mark complete",exact=True).count():
                        row.get_by_role("button",name="Mark complete",exact=True).click()
                    self.assertEqual(page.locator("#completed-count").inner_text(),"1")
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                    page.get_by_role("button",name="Sign out").click()
                    self.assertEqual(page.goto(self.live_server_url+"/student-preview/").status,403)
                    context.close()
            finally:
                self.browser.close()
