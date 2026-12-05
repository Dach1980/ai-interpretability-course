"""Gated, synthetic-only server-rendered student cabinet."""
import json
from pathlib import Path
from urllib.parse import urlencode

from django.conf import settings
from django.http import Http404, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_GET, require_POST

from . import views
from .models import Progress

COPY = {
    "ru": dict(title="Личный кабинет", notice="Закрытое испытание. Регистрация закрыта. Используйте только синтетические учётные записи.", library="Все уроки", login="Войти", logout="Выйти", published="Открытые уроки", completed="Пройдено", bookmarks="Закладки", learning="Моё обучение", denied="Войдите в подтверждённый тестовый аккаунт.", done="Пройден", save="Закладка", unavailable="Сохранение пока недоступно для этого урока", all="Все", done_filter="Пройденные", saved_filter="Закладки", empty="Нет уроков в этом разделе.", scope="Сохранение проверяется на всех открытых уроках. Все бесплатные уроки остаются открытыми."),
    "en": dict(title="Learning cabinet", notice="Closed test. Registration is closed. Use synthetic accounts only.", library="All lessons", login="Sign in", logout="Sign out", published="Open lessons", completed="Completed", bookmarks="Bookmarks", learning="My learning", denied="Sign in to a verified synthetic account.", done="Completed", save="Bookmark", unavailable="Saving is not available for this lesson yet", all="All", done_filter="Completed", saved_filter="Bookmarks", empty="No lessons in this section.", scope="Saving is tested on all open lessons. All free lessons remain open."),
    "zh": dict(title="个人学习中心", notice="封闭测试。暂不开放注册。仅使用测试账户。", library="全部课程", login="登录", logout="退出", published="公开课程", completed="已完成", bookmarks="收藏", learning="我的学习", denied="请登录已验证的测试账户。", done="已完成", save="收藏", unavailable="暂不支持保存本课程的进度", all="全部", done_filter="已完成", saved_filter="收藏", empty="此分类暂无课程。", scope="测试所有公开课程的进度保存。所有免费课程仍然公开。"),
}
CATALOG = json.loads((Path(__file__).parent / "student_catalog.json").read_text(encoding="utf-8"))["lessons"]

def gate():
    if not getattr(settings, "DCH_STUDENT_PREVIEW", False):
        raise Http404

def locale(request):
    value = request.GET.get("lang", "ru")
    return value if value in COPY else "ru"

def selection(request):
    value = request.GET.get("filter", "all")
    return value if value in {"all", "completed", "bookmarked"} else "all"

def cabinet_url(lang, selected="all"):
    return reverse("student_preview") + "?" + urlencode({"lang": lang, "filter": selected})

@never_cache
@require_GET
def student_preview(request):
    gate()
    lang = locale(request)
    selected = selection(request)
    allowed = views.verified(request)
    rows = []
    saved = {}
    if allowed:
        saved = {p.lesson_uid: p for p in Progress.objects.filter(user=request.user)}
        for item in CATALOG:
            uid = item["uid"]
            p = saved.get(uid)
            completed = bool(p and p.completed)
            bookmarked = bool(p and p.bookmarked)
            if selected == "completed" and not completed or selected == "bookmarked" and not bookmarked:
                continue
            rows.append(dict(uid=uid, code=item["code"], title=item["title_i18n"][lang],
                             url="https://dchai.ru/" + item["url_i18n"][lang],
                             completed=completed, bookmarked=bookmarked,
                             writable=uid in settings.DCH_SYNTHETIC_LESSON_UIDS))
    suffix = "" if lang == "ru" else "-" + lang
    known = {item["uid"] for item in CATALOG}
    beta = getattr(settings, "DCH_BETA_EMAILS", None) is not None
    copy = dict(COPY[lang])
    if beta:
        copy.update({
            "ru": dict(notice="Закрытая бета-версия. Доступ только приглашённым студентам.", denied="Войдите в приглашённый подтверждённый аккаунт.", scope="Все бесплатные уроки доступны без аккаунта."),
            "en": dict(notice="Private beta. Access for invited students only.", denied="Sign in to an invited verified account.", scope="All free lessons remain available without an account."),
            "zh": dict(notice="封闭测试，仅限受邀学生。", denied="请登录已验证的受邀账户。", scope="所有免费课程无需账户即可访问。"),
        }[lang])
    context = dict(w=copy, beta=beta, lang=lang, html_lang="zh-CN" if lang == "zh" else lang,
                   allowed=allowed, rows=rows, total=len(CATALOG),
                   completed_count=sum(p.completed for uid,p in saved.items() if uid in known),
                   bookmark_count=sum(p.bookmarked for uid,p in saved.items() if uid in known),
                   library="https://dchai.ru/lessons/index" + suffix + ".html",
                   login_url=reverse("account_login") + "?" + urlencode({"next": cabinet_url(lang, selected)}),
                   update_url=reverse("student_preview_update") + "?" + urlencode({"lang":lang,"filter":selected}),
                   selected=selected, current_url=cabinet_url(lang, selected),
                   locale_links=[(key,cabinet_url(key,selected)) for key in COPY],
                   filters=[(key,label,cabinet_url(lang,key)) for key,label in (("all",COPY[lang]["all"]),("completed",COPY[lang]["done_filter"]),("bookmarked",COPY[lang]["saved_filter"]))])
    response = render(request, "learner/student_preview.html", context, status=200 if allowed else 403)
    response["Referrer-Policy"] = "same-origin"
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response

@never_cache
@require_POST
@csrf_protect
def student_preview_update(request):
    gate()
    response = views.progress(request)
    if response.status_code != 200:
        return response
    return HttpResponseRedirect(cabinet_url(locale(request), selection(request)))
