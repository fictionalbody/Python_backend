from django.contrib.auth.models import User
from django.db import models

from core.managers import ActiveManager
from core.models import BaseModel


class Author(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    objects = ActiveManager()

    def __str__(self):
        return self.user.get_full_name() or self.user.username
