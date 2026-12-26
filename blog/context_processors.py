"""Global template context processors for the blog sidebar and navigation."""

from django.db.models import Count

from blog.models import Article, Tag


def blog_sidebar(request):
    """Provide recent articles, distinct categories with counts, tags, and latest article."""
    recent_articles = (
        Article.objects.select_related("author")
        .order_by("-pub_date")[:5]
    )
    latest_article = recent_articles[0] if recent_articles else None

    categories = (
        Article.objects.values("category")
        .annotate(article_count=Count("id"))
        .order_by("category")
    )
    tags = (
        Tag.objects.annotate(article_count=Count("articles"))
        .filter(article_count__gt=0)
        .order_by("name")[:12]
    )

    return {
        "recent_art": recent_articles,
        "latest_article": latest_article,
        "sidebar_categories": categories,
        "sidebar_tags": tags,
    }
