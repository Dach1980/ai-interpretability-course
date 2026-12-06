from allauth.account.adapter import DefaultAccountAdapter
from django.conf import settings

class ClosedByDefaultAdapter(DefaultAccountAdapter):
    def is_open_for_signup(self, request):
        # Only tests can override this; production configuration does not exist.
        return settings.DCH_SYNTHETIC_SIGNUP is True or getattr(settings, "DCH_PUBLIC_SIGNUP", False) is True
