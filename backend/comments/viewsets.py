from rest_framework import viewsets

from comments.models import Comment
from comments.permissions import CommentPermission
from comments.serializers import CommentSerializer


class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [CommentPermission]
    http_method_names = ["get", "post", "delete", "head", "options"]

    def get_queryset(self):
        queryset = Comment.objects.select_related("article", "author")
        article_slug = self.request.query_params.get("article")
        if article_slug:
            queryset = queryset.filter(article__slug=article_slug)
        return queryset

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)