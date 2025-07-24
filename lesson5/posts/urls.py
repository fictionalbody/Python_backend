from django.urls import path

from .views import (
    analytics_dashboard,
    comment_create,
    comment_like,
    post_create,
    post_detail,
    post_list,
    tag_create,
    tag_list,
)

urlpatterns = [
    path("posts/", post_list, name="post-list"),
    path("posts/<int:pk>/", post_detail, name="post-detail"),
    path("posts/create/", post_create, name="post-create"),
    path("posts/<int:post_id>/comment/", comment_create, name="comment-create"),
    path("tags/", tag_list, name="tag-list"),
    path("tags/create/", tag_create, name="tag-create"),
    path("comments/<int:comment_id>/like/", comment_like, name="comment-like"),
    path("posts/analytics/", analytics_dashboard, name="analytics-dashboard"),
]
