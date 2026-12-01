from django.urls import include, path
from learner import views, student_preview
urlpatterns = [
    path("student-preview/", student_preview.student_preview, name="student_preview"),
    path("student-preview/update/", student_preview.student_preview_update, name="student_preview_update"),
    path("accounts/", include("allauth.urls")),
    path("learner/", views.cabinet, name="cabinet"),
    path("learner/progress/", views.progress, name="progress"),
]
