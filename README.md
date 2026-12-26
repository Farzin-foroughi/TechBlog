# TechBlog

[![Python 3.12–3.13](https://img.shields.io/badge/Python-3.12%20%7C%203.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Django 6.1.4](https://img.shields.io/badge/Django-6.1.4-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![CI](https://github.com/Farzin-foroughi/TechBlog/actions/workflows/ci.yml/badge.svg)](https://github.com/Farzin-foroughi/TechBlog/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**TechBlog** is a clean, modular Django blog platform designed to serve two purposes:

1. **Educational Starter Kit:** Approachable, readable code that beginners can clone, migrate, seed, and run in under two minutes.
2. **Production-Minded Portfolio Showcase:** Demonstrates 12-factor `.env` configuration, ORM query optimization, collision-safe slug generation, POST-enforced state mutations, automated tests, Docker packaging, and GitHub Actions CI.

---

## Features

- **Blog Engine:** Articles with categories, tags, estimated reading time, SEO/Open Graph meta tags, full-text search, pagination, and collision-safe slugs (with non-ASCII fallback).
- **Engagement:** Nested comments with replies (authenticated `POST` + Post-Redirect-Get), AJAX likes (`POST`-only JSON API + DB `UniqueConstraint`), and social sharing.
- **Accounts & Profiles:** Validated user registration (`UserCreationForm`), auto-provisioned `Profile` via signal, avatar uploads, `POST`-only logout, and profile editing.
- **Contact & Admin:** Persisted `ContactMessage` submissions with Django flash messages, plus a customized Django Admin with filters, search, prepopulated slugs, and inline comments.
- **Instant Onboarding:** Idempotent `python manage.py seed_blog --with-images` command and empty-database safety (no `500` errors on a fresh install).

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Backend** | Python 3.12–3.13, Django 6.1.4 |
| **Media & Forms** | Pillow 13.0.0, `django-cleanup` 9.0.0, `django-social-share` 2.3.0 |
| **Config** | `python-decouple` 3.8 (`.env` / `.env.example`) |
| **Frontend** | Django Templates, Bootstrap 4, Font Awesome, Owl Carousel (homepage-scoped) |
| **Database** | SQLite3 (default for local dev; ready for PostgreSQL in production) |
| **DevOps & QA** | Docker, Docker Compose, GitHub Actions CI, Django `TestCase` |

---

## Project Architecture

```text
TechBlog/
├── .github/workflows/ci.yml       # Automated checks, migration check & test suite
├── TechBlog/                      # Project config (settings.py, urls.py, wsgi/asgi)
├── accounts/                      # Auth, registration, Profile model & auto-creation signal
├── blog/                          # Articles, Tags, Comments, Likes, ContactMessage & Admin
│   ├── context_processors.py      # Lean sidebar queries (recent posts, categories, tags)
│   └── management/commands/
│       └── seed_blog.py           # Idempotent sample data seeder
├── home/                          # Homepage & About views
├── templates/                     # Shared base.html & sidebar include
├── static/                        # CSS, JS, fonts, and fallback images
├── screenshots/                   # Project screenshots for documentation
├── Dockerfile & docker-compose.yml
├── .env.example
└── requirements.txt               # Clean UTF-8 LF pinned dependencies
```

---

## Screenshots

### Homepage
![TechBlog Homepage](screenshots/homepage.jpg)

### Additional Views *(Capture & Add Locally)*
Add these optional screenshots to `screenshots/` and uncomment the lines below once pushed:

<!--
![Article Detail & Nested Comments](screenshots/article-detail.jpg)
![All Articles & Category Filter](screenshots/article-list.jpg)
![Django Admin Dashboard](screenshots/admin-panel.jpg)
-->

---

## Quick Start

### Option 1: Local Virtual Environment (`venv`)

```bash
# 1. Clone the repository
git clone https://github.com/Farzin-foroughi/TechBlog.git
cd TechBlog

# 2. Create and activate a Python 3.12 or 3.13 virtual environment
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# (On Windows PowerShell: Copy-Item .env.example .env)

# 5. Run migrations and seed sample articles
python manage.py migrate
python manage.py seed_blog --with-images

# 6. Start the development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000` (demo staff user created by `seed_blog`: `demo_author` / `TechBlogDemo123!`, or create your own superuser with `python manage.py createsuperuser`).

### Option 2: Docker Compose

```bash
docker compose up --build
```

This builds the Python 3.13 container, applies migrations, seeds demo articles with images, and serves the app at `http://127.0.0.1:8000`.

---

## Running Tests

```bash
python -Wa manage.py check
python -Wa manage.py makemigrations --check --dry-run
python -Wa manage.py test --verbosity=2
```

---

## Windows & Python Version Notes

- **Supported Python baseline:** **Python 3.12–3.13** (Django 6.1 requires Python 3.12+ and dropped Python 3.11).
- **Why Python 3.15 fails Pillow on Windows:** Pre-release or very recent Python builds (such as Python 3.15 on Windows) often lack prebuilt `pillow` binary wheels on PyPI. `pip` then attempts to compile Pillow from source, which fails unless local C build tools and `zlib` / `libjpeg` headers are installed. Use **Python 3.12 or 3.13** for smooth, zero-compilation installs on Windows.

---

## Roadmap & Extension Ideas

- [ ] Markdown rendering with syntax highlighting for code blocks
- [ ] PostgreSQL + Gunicorn + WhiteNoise production deployment profile
- [ ] RSS/Atom feed and XML sitemap (`django.contrib.sitemaps`)
- [ ] Draft / Published article workflow and author dashboard

---

## راهنمای سریع فارسی (Persian Quick Guide)

پروژه **TechBlog** یک وبلاگ استاندارد و آموزشی ساخته‌شده با **Django 6.1.4** و **Python 3.12–3.13** است که هم به‌عنوان نقطه شروع یادگیری جنگو و هم به‌عنوان نمونه کار مهندسی نرم‌افزار طراحی شده است.

**اجرای سریع روی سیستم محلی:**
```bash
git clone https://github.com/Farzin-foroughi/TechBlog.git
cd TechBlog
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1 | Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_blog --with-images
python manage.py runserver
```
> **نکته ویندوز:** برای جلوگیری از خطای کامپایل `Pillow` (`zlib`) روی ویندوز، از **Python 3.12 یا 3.13** استفاده کنید (جنگو ۶.۱ از پایتون ۳.۱۱ پشتیبانی نمی‌کند و برای پایتون ۳.۱۵ ممکن است فایل wheel آماده موجود نباشد).

---

## Contributing & License

Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

- **Author:** Farzin Foroughi — [GitHub](https://github.com/Farzin-foroughi) · [LinkedIn](https://linkedin.com/in/farzin-foroughi/) · `farzin.foroughi.m@gmail.com`
- **Template Credit:** Adapted from [Stand Blog Template](https://templatemo.com/tm-551-stand-blog) (Creative Commons 4.0)
- **License:** [MIT](LICENSE)