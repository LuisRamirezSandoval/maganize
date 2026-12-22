from rest_framework import serializers

from articles.models import Article
from comments.models import Comment
from users.serializers import AuthorSerializer


class CommentSerializer(serializers.ModelSerializer):
    article = serializers.SlugRelatedField(
        slug_field="slug",
        queryset=Article.objects.all(),
    )
    author = AuthorSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ["id", "article", "author", "body", "created_at"]
        read_only_fields = ["created_at"]