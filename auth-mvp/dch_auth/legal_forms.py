from allauth.account.forms import SignupForm
from django import forms
from django.db import transaction
from django.utils.html import format_html
from learner.models import LegalAcceptance

LEGAL_VERSION = "2026-12-v1"

class ConsentSignupForm(SignupForm):
    privacy_consent = forms.BooleanField(required=True, label=format_html('Даю <a href="{}">согласие на обработку персональных данных</a>', "/legal/student-consent.html"))
    user_agreement = forms.BooleanField(required=True, label=format_html('Принимаю <a href="{}">пользовательское соглашение</a>', "/legal/user-agreement.html"))
    legal_version = forms.CharField(widget=forms.HiddenInput, initial=LEGAL_VERSION)

    def clean_legal_version(self):
        if self.cleaned_data["legal_version"] != LEGAL_VERSION:
            raise forms.ValidationError("Обновите страницу и ознакомьтесь с актуальными документами.")
        return LEGAL_VERSION

    @transaction.atomic
    def save(self, request):
        user = super().save(request)
        LegalAcceptance.objects.bulk_create([
            LegalAcceptance(user=user, document=kind, version=LEGAL_VERSION)
            for kind in ("student_consent", "user_agreement")
        ])
        return user
