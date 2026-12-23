from rest_framework.routers import SimpleRouter

from articles.viewsets import ArticleViewSet

router = SimpleRouter()
router.register("articles", ArticleViewSet, basename="article")

urlpatterns = router.urls