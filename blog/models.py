import math
import uuid

from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.TextChoices):
    TECHNOLOGY = "TECHNOLOGY", "Technology"
    LIFESTYLE = "LIFESTYLE", "Lifestyle"
    NATURE = "NATURE", "Nature"
    MEDICINE = "MEDICINE", "Medicine"


# Backwards-compatible alias for earlier imports/migrations
CATEGORY_CHOICES = Category.choices


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=60, unique=True, blank=True)

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name) or f"tag-{uuid.uuid4().hex[:6]}"
            slug = base_slug
            counter = 2
            while Tag.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:tag_list", kwargs={"tag_slug": self.slug})

    def __str__(self):
        return self.name


class Article(models.Model):
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.TECHNOLOGY,
    )
    title = models.CharField(max_length=120)
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="articles",
    )
    body = models.TextField()
    image = models.ImageField(upload_to="articles/image/", blank=True, null=True)
    tags = models.ManyToManyField(Tag, blank=True, related_name="articles")
    pub_date = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)

    class Meta:
        ordering = ["-pub_date"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title) or f"article-{uuid.uuid4().hex[:8]}"
            slug = base_slug
            counter = 2
            while Article.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    @property
    def reading_time(self):
        """Return estimated reading time in minutes (200 words/min)."""
        words = len((self.body or "").split())
        return max(1, math.ceil(words / 200))

    @property
    def excerpt(self):
        """Return a clean short excerpt for SEO meta descriptions and previews."""
        text = " ".join((self.body or "").split())
        if len(text) <= 160:
            return text
        return f"{text[:157].rstrip()}..."

    def get_absolute_url(self):
        if not self.slug:
            return ""
        return reverse("blog:article_detail", kwargs={"slug": self.slug})

    def __str__(self):
        return f"{self.get_category_display()} - {self.title}"


class Comment(models.Model):
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    body = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        related_name="replies",
        on_delete=models.CASCADE,
    )

    class Meta:
        ordering = ["created"]

    def __str__(self):
        return f"{self.author} - {self.body[:30]}"


class Like(models.Model):
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="likes",
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="likes",
    )
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["article", "user"],
                name="unique_article_like",
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.article}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.name} ({self.email})"
