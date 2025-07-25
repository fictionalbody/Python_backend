from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .analytics import (
    get_posts_with_top_comment,
    get_tag_filtered_feed,
    get_top_posts_by_engagement,
)
from .forms import CommentForm, PostForm, TagForm
from .models import Comment, CommentLike, Post, Tag


# POSTS
@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            form.save_m2m()
            return redirect("post-detail", pk=post.pk)
    else:
        form = PostForm()
    return render(request, "posts/post_form.html", {"form": form})


@login_required
def post_list(request):
    posts = Post.objects.select_related("user").prefetch_related("tags").all()
    return render(request, "posts/post_list.html", {"posts": posts})


@login_required
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # How to fix types for Pylance?
    comments = post.comments.select_related("user").prefetch_related("likes").all()  # type: ignore[attr-defined]
    comment_likes = {comment.id: comment.likes.count() for comment in comments}

    return render(
        request,
        "posts/post_detail.html",
        {
            "post": post,
            "comments": comments,
            "comment_likes": comment_likes,
        },
    )


# TAGS
@login_required
def tag_list(request):
    tags = Tag.objects.all()
    return render(request, "tags/tag_list.html", {"tags": tags})


@login_required
def tag_create(request):
    if request.method == "POST":
        form = TagForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tag-list")
    else:
        form = TagForm()
    return render(request, "tags/tag_form.html", {"form": form})


# COMMENTS
@login_required
def comment_create(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.post = post
            comment.save()
            return redirect("post-detail", pk=post.id)
    else:
        form = CommentForm()
    return render(request, "comments/comment_form.html", {"form": form, "post": post})


# LIKES
@login_required
def comment_like(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    CommentLike.objects.get_or_create(comment=comment, user=request.user)
    return redirect("post-detail", pk=comment.post.id)


# ANALYTICS
@login_required
def analytics_dashboard(request):
    return render(
        request,
        "analytics/analytics_dashboard.html",
        {
            "top_posts": get_top_posts_by_engagement(),
            "tag_feed": get_tag_filtered_feed(),
            "posts_with_top_comment": get_posts_with_top_comment(),
        },
    )
