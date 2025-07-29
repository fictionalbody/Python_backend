from django.contrib import admin
from django.urls import include, path

from api.swagger import schema_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("core.auth_urls")),
    path("api/v1/", include("api.urls")),
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="schema-swagger-ui"),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
]
