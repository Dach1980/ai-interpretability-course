from django.urls import include, path
from learner import views
urlpatterns = [
    path("accounts/", include("allauth.urls")),
    path("learner/", views.cabinet, name="cabinet"),
    path("learner/progress/", views.progress, name="progress"),
]
