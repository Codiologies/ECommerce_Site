# ECommerce_Site

Django-based e-commerce project with a shop and blog app.

## Key Features

- Product listing with carousel
- Add-to-cart flow using local storage
- Product detail view, search, and tracker pages
- Contact page and basic blog app

## Tech Stack

- Django
- Bootstrap 4
- SQLite (default dev database)

## Quick Start

1. Create and activate a virtual environment.

   Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   macOS/Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies.

   ```powershell
   pip install django django-crispy-forms django-ckeditor
   ```

3. Run migrations.

   ```powershell
   python manage.py migrate
   ```

4. (Optional) Create admin user.

   ```powershell
   python manage.py createsuperuser
   ```

5. Start the server.

   ```powershell
   python manage.py runserver
   ```

6. Open the app.

   - Shop: http://127.0.0.1:8000/SHOP/
   - Admin: http://127.0.0.1:8000/admin/

## Project Structure

```
ECOMMERCE_SITE/
  BLOG/
  SHOP/
  MEDIA/
  db.sqlite3
  manage.py
```

## Useful Commands

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Notes

- Media uploads are stored in MEDIA/.
- Static assets are under each app's STATIC/ directory.
