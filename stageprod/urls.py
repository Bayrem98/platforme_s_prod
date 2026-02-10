from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("dashboard.urls")),
    path("dashboard/", include("dashboard.urls")),
    path("employes/", include("employes.urls")),
    path("freelances/", include("freelances.urls")),
    path("plannings/", include("plannings.urls")),
    path("materiels/", include("materiels.urls")),
    path("demandes/", include("demandes.urls")),
    
    # URLs d"authentification
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
