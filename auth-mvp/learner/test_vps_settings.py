"""Offline checks for VPS configuration; never connect to the VPS in CI."""
import os
import subprocess
import sys
import unittest

class VPSSettingsTests(unittest.TestCase):
    def run_probe(self, body, enabled=True):
        env = os.environ.copy()
        for key in ("GITHUB_ACTIONS", "DCH_AUTH_TEST_DB", "DJANGO_SETTINGS_MODULE"):
            env.pop(key, None)
        env.update(DCH_AUTH_SYNTHETIC_ONLY="1",
                   DCH_AUTH_VPS_INTEGRATION="1" if enabled else "0",
                   DCH_AUTH_SECRET_KEY="synthetic-probe-" + "x" * 50)
        return subprocess.run([sys.executable, "-c", body],
                              env=env, capture_output=True, text=True)
    def test_role_settings(self):
        for role in ("dch_app", "dch_migrate"):
            with self.subTest(role=role):
                probe = self.run_probe(
                    "from unittest.mock import patch; from types import SimpleNamespace; "
                    f"p=patch('pwd.getpwuid', return_value=SimpleNamespace(pw_name={role!r})); p.start(); "
                    "from dch_auth import vps_settings as s; "
                    "d=s.DATABASES['default']; "
                    f"assert d['USER']=={role!r}; "
                    "assert d['HOST']=='/var/run/postgresql' and d['NAME']=='dch_school'; "
                    f"assert d['OPTIONS'].get('assume_role')=={('dch_owner' if role == 'dch_migrate' else None)!r}; "
                    "assert not s.DCH_SYNTHETIC_SIGNUP and not s.DEBUG; "
                    "assert s.EMAIL_BACKEND.endswith('locmem.EmailBackend')"
                )
                self.assertEqual(probe.returncode, 0, probe.stderr)
    def test_missing_gate(self):
        probe = self.run_probe("import dch_auth.vps_settings", enabled=False)
        self.assertNotEqual(probe.returncode, 0)
        self.assertIn("Explicit local synthetic", probe.stderr)
    def test_unapproved_identity(self):
        probe = self.run_probe(
            "from unittest.mock import patch; from types import SimpleNamespace; "
            "p=patch('pwd.getpwuid', return_value=SimpleNamespace(pw_name='root')); p.start(); "
            "import dch_auth.vps_settings")
        self.assertNotEqual(probe.returncode, 0)
        self.assertIn("Dedicated service identity required", probe.stderr)
