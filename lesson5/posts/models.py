from django.contrib.auth.models import User
from django.db import models

from core.managers import ActiveManager
from core.models import BaseModel


class Tag(BaseModel):
    name = models.CharField(max_length=30, unique=True)

    objects = ActiveManager()

    def __str__(self):
        return self.name


class Post(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    title = models.CharField(max_length=200)
    content = models.TextField()
    tags = models.ManyToManyField(Tag, related_name="posts")

    objects = ActiveManager()

    def __str__(self):
        return self.title


class Comment(BaseModel):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    content = models.TextField()

    objects = ActiveManager()

    def __str__(self):
        return f"Comment by {self.user.username} on {self.post}"


class CommentLike(BaseModel):
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name="likes")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comment_likes")

    class Meta:
        unique_together = ("comment", "user")
