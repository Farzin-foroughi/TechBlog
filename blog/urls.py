from django.urls import path

from . import views

app_name = "blog"

urlpatterns = [
    path("detail/<slug:slug>/", views.article_detail, name="article_detail"),
    path("list/", views.article_list, name="article_list"),
    path("category/<str:category_name>/", views.art_in_category, name="category_list"),
    path("tag/<slug:tag_slug>/", views.art_in_tag, name="tag_list"),
    path("search/", views.search_article, name="search_article"),
    path("contact_us/", views.contact_us, name="contact_us"),
    path("<slug:slug>/<int:pk>/like/", views.like, name="like"),
]
