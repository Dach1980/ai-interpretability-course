"""Actual Chromium checks of isolated public auth templates; no live accounts."""
import os
import unittest
from pathlib import Path
from django.test import LiveServerTestCase, override_settings

@unittest.skipUnless(os.environ.get("DCH_AUTH_BROWSER_TESTS") == "1", "Explicit browser job required")
@override_settings(STATIC_URL="/static/", ROOT_URLCONF="dch_auth.public_urls", DCH_PUBLIC_SIGNUP=True,
                   DCH_BETA_EMAILS=None, DCH_STUDENT_PREVIEW=True,
                   ACCOUNT_FORMS={"signup": "dch_auth.legal_forms.ConsentSignupForm"})
class AuthUIBrowserTests(LiveServerTestCase):
    host = "localhost"

    def test_public_auth_responsive(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            options = {}
            if os.environ.get("DCH_CHROMIUM_EXECUTABLE"):
                options["executable_path"] = os.environ["DCH_CHROMIUM_EXECUTABLE"]
            browser = pw.chromium.launch(**options)
            try:
                for width, height, theme in [(390,844,"light"),(1280,900,"dark")]:
                    context = browser.new_context(viewport={"width":width,"height":height},color_scheme=theme)
                    context.route("**/*", lambda r: r.continue_() if r.request.url.startswith(self.live_server_url+"/") else r.abort())
                    page = context.new_page()
                    for name,path in [("signup","/accounts/signup/"),("login","/accounts/login/"),("reset","/accounts/password/reset/"),("verify","/accounts/confirm-email/")]:
                        self.assertEqual(page.goto(self.live_server_url+path).status,200,path)
                        self.assertTrue(page.locator(".card").is_visible(), path)
                        self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                        if name == "signup":
                            self.assertEqual(page.locator(".eye").count(),2)
                            for field in ("privacy_consent","user_agreement"):
                                checkbox=page.locator('input[name="'+field+'"]')
                                self.assertFalse(checkbox.is_checked())
                                self.assertIsNotNone(checkbox.get_attribute("required"))
                            self.assertEqual(page.locator('input[name="legal_version"]').input_value(),"2026-12-v1")
                            for field in ("password1","password2"):
                                password=page.locator('input[name="'+field+'"]')
                                password.fill("Synthetic-only-A9!moon")
                                toggle=password.locator("..").locator("button")
                                toggle.click()
                                self.assertEqual(password.get_attribute("type"),"text")
                                toggle.click()
                                self.assertEqual(password.get_attribute("type"),"password")
                            self.assertEqual(page.locator("#password-match").inner_text(),"Пароли совпадают")
                            page.locator('input[name="password2"]').fill("different")
                            self.assertEqual(page.locator("#password-match").inner_text(),"Пароли не совпадают")
                            page.reload()
                        output=os.environ.get("DCH_AUTH_SCREENSHOTS")
                        if output:
                            directory=Path(output);directory.mkdir(parents=True,exist_ok=True)
                            page.screenshot(path=str(directory/f"{name}-{width}-{theme}.png"),full_page=True)
                    context.close()
            finally:
                browser.close()
