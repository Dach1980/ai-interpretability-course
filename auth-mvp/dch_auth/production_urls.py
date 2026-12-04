"""Strict prelaunch routing: no login, signup, progress or admin endpoints."""
from django.http import HttpResponse
from django.urls import path
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET

@never_cache
@require_GET
def cabinet_closed(request):
    messages = {
        "ru": ("Личный кабинет", "Регистрация пока закрыта. Все открытые уроки доступны без аккаунта."),
        "en": ("Student cabinet", "Registration is closed for now. All open lessons remain available without an account."),
        "zh": ("个人学习中心", "暂不开放注册。所有公开课程无需账户即可访问。"),
    }
    lang = request.GET.get("lang", "ru")
    if lang not in messages:
        lang = "ru"
    title, message = messages[lang]
    suffix = {"ru": "", "en": "-en", "zh": "-zh"}[lang]
    response = HttpResponse(
        f'<!doctype html><html lang="{lang}"><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<meta name="robots" content="noindex,nofollow"><title>{title}</title>'
        f'<main><h1>{title}</h1><p>{message}</p>'
        f'<p><a href="/lessons/index{suffix}.html">DCH School</a></p></main></html>',
        content_type="text/html; charset=utf-8",
    )
    response["X-Robots-Tag"] = "noindex, nofollow"
    response["X-Frame-Options"] = "DENY"
    return response

urlpatterns = [path("student-preview/", cabinet_closed, name="cabinet_closed")]

