from django.urls import path
from . import views

app_name = "plannings"

urlpatterns = [
    path("", views.liste_plannings, name="liste"),
]
