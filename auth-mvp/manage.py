#!/usr/bin/env python3
"""Synthetic test runner only; no server or production database supported."""
import os
import sys
if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in {"test", "check", "makemigrations"}:
        raise SystemExit("Synthetic prototype: only test/check/makemigrations commands are allowed")
    os.environ["DJANGO_SETTINGS_MODULE"] = "dch_auth.settings"
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
