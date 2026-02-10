from django.urls import path
from . import views

app_name = "freelances"

urlpatterns = [
    path("", views.liste_freelances, name="liste"),
]
