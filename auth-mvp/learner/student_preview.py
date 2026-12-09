"""Gated, synthetic-only server-rendered student cabinet."""
import json
from pathlib import Path
from urllib.parse import urlencode

from django.conf import settings
from django.http import Http404, HttpResponseRedirect, HttpResponseBadRequest, HttpResponseForbidden
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_GET, require_POST

from . import views
from .models import Progress, LegalAcceptance
from dch_auth.legal_forms import LEGAL_VERSION
from django.db import transaction
from django.http import JsonResponse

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
    return value if value in {"all", "completed", "bookmarked", "pending"} else "all"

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
            if selected == "completed" and not completed or selected == "bookmarked" and not bookmarked or selected == "pending" and completed:
                continue
            rows.append(dict(uid=uid, code=item["code"], title=item["title_i18n"][lang],
                             url="https://dchai.ru/" + item["url_i18n"][lang],
                             completed=completed, bookmarked=bookmarked,
                             writable=uid in settings.DCH_SYNTHETIC_LESSON_UIDS))
    suffix = "" if lang == "ru" else "-" + lang
    known = {item["uid"] for item in CATALOG}
    public = getattr(settings, "DCH_PUBLIC_SIGNUP", False)
    beta = getattr(settings, "DCH_BETA_EMAILS", None) is not None or public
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
    if public:
        copy["notice"] = {"ru":"Личный кабинет студента", "en":"Student account", "zh":"学生账户"}[lang]
        copy["denied"] = {"ru":"Войдите в подтверждённый аккаунт.", "en":"Sign in to a verified account.", "zh":"请登录已验证的账户。"}[lang]
    copy.update({
        "ru": dict(legal_title="Документы и согласия", legal_intro="Для сохранения профиля и прогресса подтвердите актуальные документы.", legal_consent="Даю согласие на обработку персональных данных", legal_terms="Принимаю пользовательское соглашение", legal_policy="Политика обработки персональных данных", legal_accept="Подтвердить", track_progress="Прогресс по трекам", planet_progress="Планеты обучения", track="Трек"),
        "en": dict(legal_title="Legal documents and consent", legal_intro="Accept the current documents to save your profile and progress.", legal_consent="I consent to the processing of personal data", legal_terms="I accept the user agreement", legal_policy="Personal data policy", legal_accept="Confirm", track_progress="Track progress", planet_progress="Learning planets", track="Track"),
        "zh": dict(legal_title="法律文件与同意", legal_intro="请确认当前文件以保存个人资料与学习进度。", legal_consent="我同意处理个人数据", legal_terms="我接受用户协议", legal_policy="个人数据政策", legal_accept="确认", track_progress="学习路线进度", planet_progress="学习星球", track="路线"),
    }[lang])
    if beta and allowed:
        tracks, planets = {}, {}
        for item in CATALOG:
            track = item["uid"].split("-")[1].upper()
            planet = track + "." + item["code"].split(".")[0]
            completed = int(bool(saved.get(item["uid"]) and saved[item["uid"]].completed))
            for collection, key in ((tracks, track), (planets, planet)):
                entry = collection.setdefault(key, dict(code=key, total=0, completed=0))
                entry["total"] += 1
                entry["completed"] += completed
        for entry in list(tracks.values()) + list(planets.values()):
            entry["percent"] = round(100 * entry["completed"] / entry["total"])
            entry["fraction"] = format(entry["completed"] / entry["total"], ".3f")
        context.update(track_progress=list(tracks.values()), planet_progress=list(planets.values()))
        from allauth.account.models import EmailAddress
        email = EmailAddress.objects.filter(user=request.user, primary=True, verified=True).values_list("email", flat=True).first()
        full_name = request.user.get_full_name()
        groups = {}
        for item in CATALOG:
            key = ".".join(item["code"].split(".")[:2])
            p = saved.get(item["uid"])
            group = groups.setdefault(key, dict(code=key, title=item["title_i18n"][lang], total=0, completed=0, rows=[]))
            group["total"] += 1
            group["completed"] += int(bool(p and p.completed))
        for row in rows:
            groups[".".join(row["code"].split(".")[:2])]["rows"].append(row)
        groups = [g for g in groups.values() if g["rows"]]
        next_lesson = next((item for item in CATALOG if not (saved.get(item["uid"]) and saved[item["uid"]].completed)), None)
        context.update(profile_name=full_name, profile_email=email,
                       first_name=request.user.first_name, last_name=request.user.last_name,
                       initials=(full_name or email or "?")[:1].upper(), groups=groups,
                       remaining_count=len(CATALOG)-context["completed_count"],
                       percent=round(100*context["completed_count"]/max(1,len(CATALOG))),
                       next_lesson=next_lesson and dict(title=next_lesson["title_i18n"][lang], url="https://dchai.ru/"+next_lesson["url_i18n"][lang]),
                       profile_saved=request.GET.get("profile") == "saved")
        context["w"].update({
            "ru": dict(profile="Мой профиль", first="Имя", last="Фамилия", email="Электронная почта", save_profile="Сохранить профиль", saved="Профиль сохранён", greeting="Здравствуйте", unnamed="Студент", remaining="Осталось", resume="Продолжить обучение", module="Раздел", mark="Отметить пройденным", unmark="Отменить отметку", add_bookmark="В закладки", remove_bookmark="Убрать закладку", pending="Не пройденные", search="Поиск по урокам", no_results="Уроки не найдены"),
            "en": dict(profile="My profile", first="First name", last="Last name", email="Email", save_profile="Save profile", saved="Profile saved", greeting="Hello", unnamed="Student", remaining="Remaining", resume="Continue learning", module="Section", mark="Mark complete", unmark="Undo completion", add_bookmark="Add bookmark", remove_bookmark="Remove bookmark", pending="Not completed", search="Search lessons", no_results="No matching lessons"),
            "zh": dict(profile="我的资料", first="名", last="姓", email="电子邮件", save_profile="保存资料", saved="资料已保存", greeting="你好", unnamed="学生", remaining="剩余", resume="继续学习", module="章节", mark="标记完成", unmark="取消完成", add_bookmark="添加收藏", remove_bookmark="取消收藏", pending="未完成", search="搜索课程", no_results="未找到课程"),
        }[lang])
        context["filters"].append(("pending",context["w"]["pending"],cabinet_url(lang,"pending")))
    if public and allowed and getattr(settings, 'DCH_REQUIRE_LEGAL_ACCEPTANCE', False):
        accepted = set(LegalAcceptance.objects.filter(user=request.user, version=LEGAL_VERSION).values_list('document', flat=True))
        context.update(legal_pending=not {'student_consent', 'user_agreement'}.issubset(accepted), legal_version=LEGAL_VERSION)
    response = render(request, "learner/beta_dashboard.html" if beta and allowed else "learner/student_preview.html", context, status=200 if allowed else 403)
    response["Referrer-Policy"] = "same-origin"
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response

@never_cache
@require_POST
@csrf_protect
def student_preview_update(request):
    gate()
    if request.POST.get("operation") == "legal":
        if not getattr(settings, "DCH_REQUIRE_LEGAL_ACCEPTANCE", False) or not views.verified(request):
            return HttpResponseForbidden()
        if request.POST.get("legal_version") != LEGAL_VERSION or any(request.POST.get(k) != "on" for k in ("privacy_consent", "user_agreement")):
            return HttpResponseBadRequest("Consent required")
        with transaction.atomic():
            for kind in ("student_consent", "user_agreement"):
                LegalAcceptance.objects.get_or_create(user=request.user, document=kind, version=LEGAL_VERSION)
        return HttpResponseRedirect(cabinet_url(locale(request), selection(request)))
    if getattr(settings, "DCH_REQUIRE_LEGAL_ACCEPTANCE", False) and views.verified(request):
        accepted = set(LegalAcceptance.objects.filter(user=request.user, version=LEGAL_VERSION).values_list("document", flat=True))
        if not {"student_consent", "user_agreement"}.issubset(accepted):
            return HttpResponseForbidden("Consent required")
    if request.POST.get("operation") == "profile":
        if (getattr(settings, "DCH_BETA_EMAILS", None) is None and not getattr(settings, "DCH_PUBLIC_SIGNUP", False)) or not views.verified(request):
            return HttpResponseForbidden()
        if set(request.POST) - {"operation", "first_name", "last_name", "csrfmiddlewaretoken"}:
            return HttpResponseBadRequest()
        first, last = (request.POST.get(key, "").strip() for key in ("first_name", "last_name"))
        if not first or any(len(value) > 150 or any(ord(c) < 32 for c in value) for value in (first,last)):
            return HttpResponseBadRequest("Invalid profile name")
        request.user.first_name, request.user.last_name = first, last
        request.user.save(update_fields=["first_name", "last_name"])
        return HttpResponseRedirect(cabinet_url(locale(request), selection(request)) + "&profile=saved")
    response = views.progress(request)
    if response.status_code != 200:
        return response
    return HttpResponseRedirect(cabinet_url(locale(request), selection(request)))


@never_cache
@require_GET
def session_identity(request):
    response = JsonResponse({"authenticated": bool(views.verified(request)), "name": request.user.get_full_name() if views.verified(request) else ""})
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response
