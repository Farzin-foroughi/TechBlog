"""Management command to populate TechBlog with idempotent sample data."""

from pathlib import Path

from django.conf import settings
from django.contrib.auth.models import User
from django.core.files import File
from django.core.management.base import BaseCommand

from blog.models import Article, Category, Comment, Tag

SAMPLE_ARTICLES = [
    {
        "title": "Building Production-Ready Django Apps with Clean Architecture",
        "category": Category.TECHNOLOGY,
        "tags": ["Django", "Python", "Backend"],
        "static_image": "images/blog-post-01.jpg",
        "body": (
            "Shipping a Django project beyond localhost starts with disciplined configuration. "
            "Separating secrets into environment variables with python-decouple, guarding media "
            "serving behind DEBUG, and keeping context processors lean prevent common production "
            "pitfalls.\n\n"
            "In this starter kit, every view uses select_related and prefetch_related where "
            "appropriate to avoid N+1 query storms, and slugs are generated with collision checks "
            "so editing a title never breaks bookmarked URLs."
        ),
    },
    {
        "title": "Why Query Optimization Matters Even on Small Blogs",
        "category": Category.TECHNOLOGY,
        "tags": ["Django", "SQL", "Performance"],
        "static_image": "images/blog-post-02.jpg",
        "body": (
            "A single template loop accessing article.author or comment.author.profile can "
            "quietly trigger dozens of redundant SQL queries per page load. Using "
            "select_related for ForeignKey fields and prefetch_related for ManyToMany or reverse "
            "relations keeps response times fast and predictable as your content grows.\n\n"
            "Combine query optimization with pagination and database constraints like "
            "UniqueConstraint to protect data integrity under concurrent traffic."
        ),
    },
    {
        "title": "Designing Calm, Focused Workspaces for Deep Engineering Work",
        "category": Category.LIFESTYLE,
        "tags": ["Productivity", "Workflow"],
        "static_image": "images/blog-post-03.jpg",
        "body": (
            "Great software is rarely written in five-minute fragments between notifications. "
            "Structuring your day around uninterrupted 90-minute coding blocks, clear written "
            "specs, and automated CI checks reduces mental friction and makes shipping feel calm.\n\n"
            "Start small: automate repetitive setup with Docker or a seed command so you spend "
            "energy on architecture rather than environment troubleshooting."
        ),
    },
    {
        "title": "Field Notes: How Outdoor Walks Improve Debugging Clarity",
        "category": Category.NATURE,
        "tags": ["Mindfulness", "Creativity"],
        "static_image": "images/banner-item-01.jpg",
        "body": (
            "When you have stared at the same traceback for forty minutes, stepping outside "
            "for a short walk often reveals the root cause faster than adding another print "
            "statement. Stepping away shifts your brain from narrow tunnel vision to broader "
            "pattern recognition.\n\n"
            "Pair that reset with a reproducible automated test so once the insight clicks, "
            "you can lock the fix in permanently."
        ),
    },
    {
        "title": "Digital Ergonomics: Protecting Posture and Eyesight During Long Sprints",
        "category": Category.MEDICINE,
        "tags": ["Health", "Ergonomics"],
        "static_image": "images/banner-item-02.jpg",
        "body": (
            "Developers spend thousands of hours in front of monitors each year. Following the "
            "20-20-20 rule—looking 20 feet away for 20 seconds every 20 minutes—significantly "
            "reduces eye strain, while aligning monitor height with eye level helps prevent "
            "neck fatigue.\n\n"
            "Treat ergonomics as part of your engineering toolkit, just like version control "
            "and automated testing."
        ),
    },
]


class Command(BaseCommand):
    help = "Seed the database with sample author, tags, articles, and comments."

    def add_arguments(self, parser):
        parser.add_argument(
            "--with-images",
            action="store_true",
            help="Attach bundled static demo images to seeded articles.",
        )

    def handle(self, *args, **options):
        author, created_user = User.objects.get_or_create(
            username="demo_author",
            defaults={
                "first_name": "Farzin",
                "last_name": "Foroughi",
                "email": "demo@techblog.local",
                "is_staff": True,
            },
        )
        if created_user:
            author.set_password("TechBlogDemo123!")
            author.save()
            self.stdout.write(self.style.SUCCESS("Created demo user: demo_author"))

        created_articles = 0
        for item in SAMPLE_ARTICLES:
            article, created = Article.objects.get_or_create(
                title=item["title"],
                defaults={
                    "category": item["category"],
                    "author": author,
                    "body": item["body"],
                },
            )
            if created:
                created_articles += 1
                if options["with_images"]:
                    static_path = Path(settings.BASE_DIR) / "static" / item["static_image"]
                    if static_path.exists():
                        with static_path.open("rb") as img_file:
                            article.image.save(static_path.name, File(img_file), save=True)

            tag_objs = [Tag.objects.get_or_create(name=name)[0] for name in item["tags"]]
            article.tags.add(*tag_objs)

            if not article.comments.exists():
                Comment.objects.create(
                    article=article,
                    author=author,
                    body="Welcome to TechBlog! Feel free to test replies, likes, and search.",
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed complete: {created_articles} new article(s) created "
                f"({Article.objects.count()} total)."
            )
        )
