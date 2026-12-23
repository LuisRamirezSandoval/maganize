from rest_framework import viewsets

from articles.models import Article
from articles.serializers import ArticleSerializer
from users.permissions import IsAdminRoleOrReadOnly


class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.select_related("author")
    serializer_class = ArticleSerializer
    permission_classes = [IsAdminRoleOrReadOnly]
    lookup_field = "slug"

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)