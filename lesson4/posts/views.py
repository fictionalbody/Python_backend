from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from groups.models import Group

from .models import Post


@login_required
def create_post(request, group_id):
    group = get_object_or_404(Group, pk=group_id, deleted_at__isnull=True)
    if request.user not in group.members.all():
        return render(request, "posts/create_post.html", {
            "error": "You are not a member of this group!",
            "group": group
        })
    if request.method == "POST":
        content = request.POST.get("content")
        if not content:
            return render(request, "posts/create_post.html", {
                "error": "Post cannot be empty.",
                "group": group
            })
        Post.objects.create(group=group, user=request.user, content=content)
        return redirect("posts:user_posts")
    return render(request, "posts/create_post.html", {"group": group})

@login_required
def user_posts(request):
    posts = Post.objects.filter(
        group__members=request.user,
        group__deleted_at__isnull=True
    ).order_by("-created_at").distinct()
    paginator = Paginator(posts, 10)
    page_number = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_number)
    return render(request, "posts/user_posts.html", {"page_obj": page_obj})
