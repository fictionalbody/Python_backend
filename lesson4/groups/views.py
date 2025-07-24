from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .models import Group


@login_required
def create_group(request):
    if request.method == "POST":
        name = request.POST.get("name")
        if not name:
            return render(request, "groups/create_group.html", {"error": "Name is required"})
        group = Group.objects.create(name=name)
        group.members.add(request.user)
        return redirect("groups:list_groups")
    return render(request, "groups/create_group.html")

@login_required
def list_groups(request):
    page_number = request.GET.get("page", 1)
    groups = Group.objects.filter(deleted_at__isnull=True)
    paginator = Paginator(groups, 10)
    page_obj = paginator.get_page(page_number)
    return render(request, "groups/list_groups.html", {"page_obj": page_obj})

@login_required
def join_group(request, group_id):
    group = get_object_or_404(Group, pk=group_id, deleted_at__isnull=True)
    group.members.add(request.user)
    return redirect("groups:list_groups")

@login_required
def leave_group(request, group_id):
    group = get_object_or_404(Group, pk=group_id, deleted_at__isnull=True)
    group.members.remove(request.user)
    return redirect("groups:list_groups")

@login_required
def delete_group(request, group_id):
    group = get_object_or_404(Group, pk=group_id, deleted_at__isnull=True)
    if request.user in group.members.all():
        group.soft_delete()
    return redirect("groups:list_groups")
