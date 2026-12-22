from rest_framework import serializers

from articles.models import Article
from users.serializers import AuthorSerializer


class ArticleSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)

    class Meta:
        model = Article
        fields = [
            "id",
            "title",
            "slug",
            "description",
            "album_cover",
            "artist_photo",
            "rating",
            "author",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["slug", "created_at", "updated_at"]