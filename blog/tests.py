from io import StringIO

from django.contrib.auth.models import User
from django.core.management import call_command
from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse

from blog.models import Article, Category, Comment, ContactMessage, Like, Tag


class BlogModelsTest(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(username="writer", password="Password123!")

    def test_article_generates_unique_slug_on_collision(self):
        first = Article.objects.create(
            title="Same Title",
            category=Category.TECHNOLOGY,
            author=self.author,
            body="First article body.",
        )
        second = Article.objects.create(
            title="Same Title",
            category=Category.TECHNOLOGY,
            author=self.author,
            body="Second article body.",
        )
        self.assertEqual(first.slug, "same-title")
        self.assertEqual(second.slug, "same-title-2")

    def test_article_preserves_slug_when_title_edited(self):
        article = Article.objects.create(
            title="Original Title",
            category=Category.TECHNOLOGY,
            author=self.author,
            body="Body text.",
        )
        article.title = "Updated Title"
        article.save()
        article.refresh_from_db()
        self.assertEqual(article.slug, "original-title")

    def test_article_non_ascii_title_gets_fallback_slug(self):
        article = Article.objects.create(
            title="مقاله تستی جنگو",
            category=Category.TECHNOLOGY,
            author=self.author,
            body="Persian title slug fallback test.",
        )
        self.assertTrue(article.slug.startswith("article-"))
        self.assertTrue(article.get_absolute_url())

    def test_reading_time_calculation(self):
        article = Article.objects.create(
            title="Long Read",
            category=Category.TECHNOLOGY,
            author=self.author,
            body="word " * 450,
        )
        self.assertEqual(article.reading_time, 3)

    def test_like_unique_constraint(self):
        article = Article.objects.create(
            title="Likeable Post",
            category=Category.TECHNOLOGY,
            author=self.author,
            body="Content.",
        )
        Like.objects.create(article=article, user=self.author)
        with self.assertRaises(IntegrityError):
            Like.objects.create(article=article, user=self.author)


class BlogViewsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="reader",
            password="Password123!",
            first_name="Sara",
            last_name="Dev",
        )
        self.tag = Tag.objects.create(name="Django")
        self.article = Article.objects.create(
            title="Testing Django Views",
            category=Category.TECHNOLOGY,
            author=self.user,
            body="Automated tests give confidence when refactoring.",
        )
        self.article.tags.add(self.tag)

    def test_article_list_and_filters(self):
        self.assertEqual(self.client.get(reverse("blog:article_list")).status_code, 200)
        cat_resp = self.client.get(
            reverse("blog:category_list", kwargs={"category_name": "technology"})
        )
        self.assertEqual(cat_resp.status_code, 200)
        self.assertContains(cat_resp, self.article.title)

        tag_resp = self.client.get(
            reverse("blog:tag_list", kwargs={"tag_slug": self.tag.slug})
        )
        self.assertEqual(tag_resp.status_code, 200)
        self.assertContains(tag_resp, self.article.title)

    def test_search_handles_missing_empty_and_matching_queries(self):
        self.assertEqual(self.client.get(reverse("blog:search_article")).status_code, 200)
        self.assertEqual(
            self.client.get(f"{reverse('blog:search_article')}?q=").status_code, 200
        )
        resp = self.client.get(f"{reverse('blog:search_article')}?q=Django")
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, self.article.title)

    def test_article_detail_and_comment_permissions(self):
        url = reverse("blog:article_detail", kwargs={"slug": self.article.slug})
        self.assertEqual(self.client.get(url).status_code, 200)

        # Unauthenticated POST redirects to login and creates no comment
        anon_resp = self.client.post(url, {"body": "Anonymous comment", "parent_id": ""})
        self.assertEqual(anon_resp.status_code, 302)
        self.assertEqual(Comment.objects.count(), 0)

        # Authenticated POST creates top-level comment and nested reply
        self.client.login(username="reader", password="Password123!")
        post_resp = self.client.post(url, {"body": "Great article!", "parent_id": ""})
        self.assertEqual(post_resp.status_code, 302)
        parent = Comment.objects.get(body="Great article!")

        reply_resp = self.client.post(
            url, {"body": "Thanks for sharing!", "parent_id": str(parent.id)}
        )
        self.assertEqual(reply_resp.status_code, 302)
        reply = Comment.objects.get(body="Thanks for sharing!")
        self.assertEqual(reply.parent, parent)

    def test_like_requires_post_and_auth_and_toggles(self):
        url = reverse(
            "blog:like",
            kwargs={"slug": self.article.slug, "pk": self.article.pk},
        )
        self.assertEqual(self.client.get(url).status_code, 405)

        unauth_resp = self.client.post(url)
        self.assertEqual(unauth_resp.status_code, 401)
        self.assertEqual(unauth_resp.json()["error"], "Authentication required to like articles.")

        self.client.login(username="reader", password="Password123!")
        like_resp = self.client.post(url)
        self.assertEqual(like_resp.status_code, 200)
        self.assertEqual(like_resp.json(), {"status": "liked", "likes_count": 1})

        unlike_resp = self.client.post(url)
        self.assertEqual(unlike_resp.status_code, 200)
        self.assertEqual(unlike_resp.json(), {"status": "unliked", "likes_count": 0})

    def test_contact_us_persists_message(self):
        url = reverse("blog:contact_us")
        resp = self.client.post(
            url,
            {
                "name": "Alex",
                "email": "alex@example.com",
                "message": "Love this starter kit!",
            },
        )
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_seed_blog_command_is_idempotent(self):
        out = StringIO()
        call_command("seed_blog", stdout=out)
        count_first = Article.objects.count()
        self.assertGreaterEqual(count_first, 5)

        call_command("seed_blog", stdout=out)
        self.assertEqual(Article.objects.count(), count_first)
