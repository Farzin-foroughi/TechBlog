from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from blog.models import Article, Category


class HomeViewsTest(TestCase):
    def test_home_renders_cleanly_on_empty_database(self):
        response = self.client.get(reverse("home:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No articles published yet")

    def test_about_page_renders_cleanly(self):
        response = self.client.get(reverse("home:about"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About TechBlog")

    def test_home_displays_published_articles(self):
        author = User.objects.create_user(username="alice", password="Password123!")
        Article.objects.create(
            title="Django Architecture Guide",
            category=Category.TECHNOLOGY,
            author=author,
            body="Clean Django architecture keeps apps modular and maintainable.",
        )
        response = self.client.get(reverse("home:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django Architecture Guide")
        self.assertContains(response, "Latest Post")
