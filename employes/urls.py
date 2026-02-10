from django.urls import path
from . import views

app_name = "employes"

urlpatterns = [
    path("", views.liste_employes, name="liste"),
]
