from allauth.account.models import EmailAddress
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET, require_POST
from .models import Progress

def verified(request):
    if not request.user.is_authenticated:
        return False
    emails = EmailAddress.objects.filter(user=request.user, primary=True, verified=True)
    allowlist = getattr(settings, "DCH_BETA_EMAILS", None)
    if allowlist is None:
        return emails.exists()
    return any(email.casefold() in allowlist for email in emails.values_list("email", flat=True))

@never_cache
@require_GET
def cabinet(request):
    if not verified(request):
        return JsonResponse({"error": "verified_account_required"}, status=403)
    rows = list(Progress.objects.filter(user=request.user).order_by("-updated_at").values("lesson_uid", "completed", "bookmarked"))
    return JsonResponse({"progress": rows})

@never_cache
@require_POST
def progress(request):
    if not verified(request):
        return JsonResponse({"error": "verified_account_required"}, status=403)
    uid = request.POST.get("lesson_uid", "")
    values = {}
    if set(request.POST) - {"lesson_uid", "completed", "bookmarked", "csrfmiddlewaretoken"}:
        return JsonResponse({"error": "unknown_fields"}, status=400)
    if uid not in settings.DCH_SYNTHETIC_LESSON_UIDS:
        return JsonResponse({"error": "unknown_lesson"}, status=400)
    for field in ("completed", "bookmarked"):
        if field in request.POST:
            value = request.POST[field]
            if value not in {"true", "false"}:
                return JsonResponse({"error": "invalid_value"}, status=400)
            values[field] = value == "true"
    if not values:
        return JsonResponse({"error": "empty_update"}, status=400)
    item, _ = Progress.objects.update_or_create(user=request.user, lesson_uid=uid, defaults=values)
    return JsonResponse({"lesson_uid": item.lesson_uid, "completed": item.completed, "bookmarked": item.bookmarked})
