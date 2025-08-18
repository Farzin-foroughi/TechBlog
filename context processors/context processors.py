from blog.models import Article


def recent_articles(request):
    recent_art = Article.objects.order_by('-pub_date')[:5]
    return {"recent_art": recent_art}


def arti(request):
    art = Article.objects.all()
    return {"art": art}


