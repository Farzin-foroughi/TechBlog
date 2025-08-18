from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.urls import reverse

CATEGORY_CHOICES = (
    ('LIFESTYLE', 'LIFESTYLE'), ('NATURE', 'NATURE'), ('TECHNOLOGY', 'TECHNOLOGY'), ('Medicine', 'Medicine'),
)


class Article(models.Model):
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    title = models.CharField(max_length=80)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    body = models.TextField()
    image = models.ImageField(upload_to="articles/image/")
    pub_date = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    slug = models.SlugField(null=True, unique=True)

    def save(self, force_insert=False, force_update=False, using=None, update_fields=None):
        self.slug = slugify(self.title)
        super(Article, self).save()

    def get_absolute_url(self):
        return reverse('blog:article_detail', kwargs={'slug': self.slug})

    def __str__(self):
        return f"{self.category} - {self.title}"


# model relationships:
# ManyToMany
# ManyToOne => ForeignKey
# OneToOne
# --------
# USER => Delete  (on_delete) :
# model.CASCADE
# model.SET_NULL
# model.PROTECT
# model.SET_DEFAULT


class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    body = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    parent = models.ForeignKey('self', null=True, blank=True, related_name='replies', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.author} - {self.body[0:30]}"


class Like(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.user} - {self.article}"
