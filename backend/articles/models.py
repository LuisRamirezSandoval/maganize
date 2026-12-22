import uuid
from pathlib import Path

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Q
from django.utils.text import slugify

MAX_IMAGE_SIZE_MB = 5


def build_upload_path(folder, filename):
    extension = Path(filename).suffix.lower()
    return f"articles/{folder}/{uuid.uuid4().hex}{extension}"


def album_cover_path(instance, filename):
    return build_upload_path("albums", filename)


def artist_photo_path(instance, filename):
    return build_upload_path("artists", filename)


def validate_image_size(image):
    if image.size > MAX_IMAGE_SIZE_MB * 1024 * 1024:
        raise ValidationError(f"Image size cannot exceed {MAX_IMAGE_SIZE_MB} MB.")


class Article(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField()
    album_cover = models.ImageField(
        upload_to=album_cover_path,
        validators=[validate_image_size],
    )
    artist_photo = models.ImageField(
        upload_to=artist_photo_path,
        validators=[validate_image_size],
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="articles",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["created_at"]
        indexes = [models.Index(fields=["created_at"])]
        constraints = [
            models.CheckConstraint(
                condition=Q(rating__gte=1) & Q(rating__lte=5),
                name="article_rating_between_1_and_5",
            )
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = self.build_unique_slug()
        super().save(*args, **kwargs)

    def build_unique_slug(self):
        max_length = self._meta.get_field("slug").max_length
        base_slug = slugify(self.title)[: max_length - 9] or "article"
        slug = base_slug
        while Article.objects.filter(slug=slug).exclude(pk=self.pk).exists():
            slug = f"{base_slug}-{uuid.uuid4().hex[:8]}"
        return slug