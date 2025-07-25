from django.db.models import Count, OuterRef, Subquery

from .models import Comment, Post


def get_top_posts_by_engagement(limit=5):
    return (
        Post.objects.annotate(num_comments=Count("comments"))
        .order_by("-num_comments")[:limit]
        .select_related("user")
        .prefetch_related("tags")
    )


def get_tag_filtered_feed():
    return Post.objects.filter(
        Q(tags__name="django") & Q(tags__name="performance")
    ).distinct()


def get_posts_with_top_comment():
    top_comments = (
        Comment.objects.filter(post=OuterRef("pk"))
        .annotate(likes_count=Count("likes"))
        .order_by("-likes_count", "created_at")
    )
    return Post.objects.annotate(
        top_comment_content=Subquery(top_comments.values("content")[:1]),
        top_comment_likes=Subquery(top_comments.values("likes_count")[:1]),
    )
