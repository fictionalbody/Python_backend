from django.db import models
from django.utils import timezone

from core.models import TimestampedModel
from users.models import User


class Group(TimestampedModel):
    name = models.CharField(max_length=128)
    members = models.ManyToManyField(User, related_name="member_groups")

    def soft_delete(self):
        self.deleted_at = timezone.now()
        self.save()

    def __str__(self):
        return self.name
