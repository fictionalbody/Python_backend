from django.db import models

from core.models import TimestampedModel
from groups.models import Group
from users.models import User


class Post(TimestampedModel):
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="posts")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    content = models.TextField()

    def __str__(self):
        return f"Post {self.id} in {self.group.name} by {self.user.username}"
