from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from blog.models import Article, Comment, Like
from django.core.paginator import Paginator
from .forms import ContactUsForm


# Create your views here.
def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug)
    is_liked = False
    if request.user.is_authenticated:
        is_liked = request.user.likes.filter(article__slug=slug).exists()

    likes_count = Like.objects.filter(article__slug=slug).count()

    if request.method == 'POST':
        body = request.POST['body']
        parent_id = request.POST['parent_id']
        Comment.objects.create(body=body, article=article, author=request.user, parent_id=parent_id)

    context = {'article': article, 'is_liked': is_liked, 'likes_count': likes_count}

    return render(request, 'blog/post-details.html', context=context )


def article_list(request):
    articles = Article.objects.all().order_by('-pub_date')
    page_number = request.GET.get('page')
    paginator = Paginator(articles, 4)
    objects_list = paginator.get_page(page_number)
    return render(request, 'blog/article_list.html', {'articles': objects_list})


def art_in_category(request, category_name):
    articles = Article.objects.filter(category=category_name)

    return render(request, 'blog/article_list.html', {'articles': articles})


def search_article(request):
    r = request.GET.get('q')
    articles = Article.objects.filter(title__icontains=r)
    paginator = Paginator(articles, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog/article_list.html', {'articles': page_obj})


def contact_us(request):
    if request.method == 'POST':
        form = ContactUsForm(request.POST)
        if form.is_valid():
            form.save()

    else:
        form = ContactUsForm()

    return render(request, 'blog/contact_us.html', {'form': form})


# def like(request, slug, pk):
#     if request.user.is_authenticated:
#         try:
#             like = Like.objects.get(article__slug=slug, user_id=request.user.id)
#             like.delete()
#         except:
#             Like.objects.create(user_id=request.user.id, article_id=pk)
#     else:
#
#
#     return redirect('blog:article_detail', slug=slug)

def like(request, slug, pk):
    if not request.user.is_authenticated:
        return redirect('accounts:login')  # یا صفحه لاگین خودت

    article = get_object_or_404(Article, slug=slug, pk=pk)

    like, created = Like.objects.get_or_create(
        article=article,
        user=request.user
    )

    if not created:
        # یعنی قبلاً لایک شده بوده → پس حذفش می‌کنیم
        like.delete()
        status = "unliked"
    else:
        status = "liked"

    return JsonResponse({
        'status': status,
        'likes_count': article.likes.count()
    })