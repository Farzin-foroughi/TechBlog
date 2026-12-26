from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from blog.models import Article, Comment, Like, Tag

from .forms import CommentForm, ContactUsForm


def article_detail(request, slug):
    article = get_object_or_404(
        Article.objects.select_related("author").prefetch_related(
            "tags",
            "comments__author__profile",
            "comments__replies__author__profile",
            "comments__replies__replies__author__profile",
        ),
        slug=slug,
    )

    is_liked = False
    if request.user.is_authenticated:
        is_liked = Like.objects.filter(article=article, user=request.user).exists()

    likes_count = article.likes.count()
    comment_form = CommentForm()

    if request.method == "POST":
        if not request.user.is_authenticated:
            messages.warning(request, "Please log in to post a comment.")
            return redirect("accounts:login")

        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            parent_comment = None
            raw_parent_id = (request.POST.get("parent_id") or "").strip()
            if raw_parent_id.isdigit():
                parent_comment = Comment.objects.filter(
                    pk=int(raw_parent_id),
                    article=article,
                ).first()

            comment = comment_form.save(commit=False)
            comment.article = article
            comment.author = request.user
            comment.parent = parent_comment
            comment.save()
            messages.success(request, "Your comment has been posted.")
            return redirect("blog:article_detail", slug=article.slug)
        messages.error(request, "Please enter a valid comment.")

    top_level_comments = [c for c in article.comments.all() if c.parent_id is None]

    context = {
        "article": article,
        "is_liked": is_liked,
        "likes_count": likes_count,
        "comment_form": comment_form,
        "top_level_comments": top_level_comments,
    }
    return render(request, "blog/post-details.html", context=context)


def article_list(request):
    articles = (
        Article.objects.select_related("author")
        .prefetch_related("tags", "comments")
        .order_by("-pub_date")
    )
    paginator = Paginator(articles, 4)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "blog/article_list.html", {"articles": page_obj})


def art_in_category(request, category_name):
    articles = (
        Article.objects.select_related("author")
        .prefetch_related("tags", "comments")
        .filter(category__iexact=category_name)
        .order_by("-pub_date")
    )
    paginator = Paginator(articles, 4)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(
        request,
        "blog/article_list.html",
        {"articles": page_obj, "active_category": category_name},
    )


def art_in_tag(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    articles = (
        Article.objects.select_related("author")
        .prefetch_related("tags", "comments")
        .filter(tags=tag)
        .order_by("-pub_date")
    )
    paginator = Paginator(articles, 4)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(
        request,
        "blog/article_list.html",
        {"articles": page_obj, "active_tag": tag},
    )


def search_article(request):
    query = (request.GET.get("q") or "").strip()
    if query:
        articles = (
            Article.objects.select_related("author")
            .prefetch_related("tags", "comments")
            .filter(
                Q(title__icontains=query)
                | Q(body__icontains=query)
                | Q(category__icontains=query)
            )
            .order_by("-pub_date")
        )
    else:
        articles = Article.objects.none()

    paginator = Paginator(articles, 4)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(
        request,
        "blog/article_list.html",
        {"articles": page_obj, "search_query": query},
    )


def contact_us(request):
    if request.method == "POST":
        form = ContactUsForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Thank you! Your message has been received.",
            )
            return redirect("blog:contact_us")
    else:
        form = ContactUsForm()

    return render(request, "blog/contact_us.html", {"form": form})


@require_POST
def like(request, slug, pk):
    if not request.user.is_authenticated:
        return JsonResponse(
            {"error": "Authentication required to like articles."},
            status=401,
        )

    article = get_object_or_404(Article, slug=slug, pk=pk)
    like_obj, created = Like.objects.get_or_create(
        article=article,
        user=request.user,
    )

    if not created:
        like_obj.delete()
        status = "unliked"
    else:
        status = "liked"

    return JsonResponse(
        {
            "status": status,
            "likes_count": article.likes.count(),
        }
    )