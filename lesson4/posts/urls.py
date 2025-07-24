from django.urls import path

from . import views

app_name = "posts"

urlpatterns = [
    path("group/<int:group_id>/create/", views.create_post, name="create_post"),
    path("my/", views.user_posts, name="user_posts"),
]
