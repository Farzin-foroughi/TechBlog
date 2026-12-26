from django.contrib import admin

from .models import Article, Comment, ContactMessage, Like, Tag


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    fields = ("author", "parent", "body", "created")
    readonly_fields = ("created",)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "reading_time_display", "pub_date")
    list_filter = ("category", "pub_date", "tags")
    search_fields = ("title", "body", "author__username")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)
    date_hierarchy = "pub_date"
    inlines = [CommentInline]

    @admin.display(description="Read time")
    def reading_time_display(self, obj):
        return f"{obj.reading_time} min"


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("author", "article", "parent", "short_body", "created")
    list_filter = ("created",)
    search_fields = ("body", "author__username", "article__title")
    raw_id_fields = ("article", "author", "parent")

    @admin.display(description="Comment")
    def short_body(self, obj):
        return obj.body[:50]


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ("user", "article", "created")
    list_filter = ("created",)
    search_fields = ("user__username", "article__title")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "is_resolved", "created")
    list_filter = ("is_resolved", "created")
    search_fields = ("name", "email", "message")
    readonly_fields = ("created",)
