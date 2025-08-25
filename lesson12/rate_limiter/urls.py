from django.contrib import admin
from django.http import JsonResponse
from django.urls import path


def ping(request):
    return JsonResponse({"ok": True})


urlpatterns = [
    path("api/v1/ping/", ping),
    path("admin/", admin.site.urls),
]
