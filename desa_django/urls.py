from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

urlpatterns = [
    # ADMIN DJANGO
    path("admin/", admin.site.urls),

    # AUTH
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="dashboard/login.html"
        ),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    # PUBLIK
    path("", include("core.urls")),

    # DASHBOARD ADMIN
    path("dashboard/", include("core.urls_dashboard")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
