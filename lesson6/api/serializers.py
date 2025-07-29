from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Group, Membership, Post


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]


class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ["id", "name", "created_at", "updated_at"]


class PostSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.id")
    group = serializers.PrimaryKeyRelatedField(queryset=Group.objects.all())

    class Meta:
        model = Post
        fields = ["id", "group", "user", "content", "created_at", "updated_at"]


class MembershipSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Membership
        fields = ["id", "user", "group", "created_at", "updated_at"]
