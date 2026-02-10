from django.urls import path
from . import views

app_name = "materiels"

urlpatterns = [
    path("", views.liste_materiels, name="liste"),
]
