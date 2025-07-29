from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone

from core.models import TimestampedModel


class Group(TimestampedModel):
    name = models.CharField(max_length=128)

    def soft_delete(self):
        self.deleted_at = timezone.now()
        self.save()

    def __str__(self):
        return self.name


class Post(TimestampedModel):
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="posts")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    content = models.TextField()

    def __str__(self):
        return f"Post {self.id} in {self.group.name} by {self.user.username}"  # type: ignore[attr-defined]


class Membership(TimestampedModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("user", "group")

    def __str__(self):
        return f"{self.user.username} in {self.group.name}"
