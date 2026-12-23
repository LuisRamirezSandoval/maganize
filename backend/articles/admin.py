from django.contrib import admin

from articles.models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "rating", "created_at"]
    list_select_related = ["author"]
    search_fields = ["title"]
    readonly_fields = ["slug"]