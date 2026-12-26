# Contributing to TechBlog

Thanks for your interest in improving **TechBlog**! This project aims to stay clean, well-tested, and approachable for Django learners.

## Getting Started

1. Fork the repository and create a feature branch:
   ```bash
   git checkout -b feat/your-feature-name
   ```
2. Set up a Python 3.12 or 3.13 virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   cp .env.example .env
   ```
3. Apply migrations and optionally seed sample data:
   ```bash
   python manage.py migrate
   python manage.py seed_blog --with-images
   ```

## Before Opening a Pull Request

Please verify all checks pass locally:

```bash
python -Wa manage.py check
python -Wa manage.py makemigrations --check --dry-run
python -Wa manage.py test --verbosity=2
```

## Guidelines

- Keep views, models, and templates simple and readable — avoid unnecessary third-party dependencies.
- Add or update automated tests for any new behavior or bug fix.
- Never commit `.env`, `db.sqlite3`, or uploaded files in `media/`.
- Use clear, descriptive commit messages.
