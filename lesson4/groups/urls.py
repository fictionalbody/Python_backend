import debug_toolbar
from django.urls import include, path

from . import views

app_name = "groups"

urlpatterns = [
    path("create/", views.create_group, name="create_group"),
    path("", views.list_groups, name="list_groups"),
    path("<int:group_id>/join/", views.join_group, name="join_group"),
    path("<int:group_id>/leave/", views.leave_group, name="leave_group"),
    path("<int:group_id>/delete/", views.delete_group, name="delete_group"),
    path("__debug__/", include(debug_toolbar.urls)),
]
