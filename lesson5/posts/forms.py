from django import forms

from .models import Comment, Post, Tag


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content", "tags"]
        widgets = {
            "tags": forms.CheckboxSelectMultiple,
        }


class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ["name"]


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]
