from django.shortcuts import render

from blog.models import Article


def home(request):
    articles = (
        Article.objects.select_related("author")
        .prefetch_related("tags", "comments")
        .order_by("-pub_date")[:6]
    )
    return render(request, "home/index.html", {"articles": articles})


def about(request):
    return render(request, "home/about.html")
