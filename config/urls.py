
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView




urlpatterns = [
    path("admin/", admin.site.urls),

    # Frontend
    path("", include("frontend.urls")),

    # API
    path("api/", include("social.urls")),
    path("api-auth/", include("rest_framework.urls")),

    # Auth
    path("accounts/", include("django.contrib.auth.urls")),

    # JWT 
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    
]