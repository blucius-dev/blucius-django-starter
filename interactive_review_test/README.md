# Interactive Review Test

A Django web application.

## Requirements

- Python 3.10 or later
- pip

## Getting Started

### 1. Create a virtual environment

    python -m venv .venv

### 2. Activate the environment

Linux/macOS:

    source .venv/bin/activate

Windows:

    .venv\Scripts\activate

### 3. Install dependencies

    pip install -r requirements/development.txt

### 4. Configure environment variables

Copy `.env.example` to `.env` and configure your environment variables.

### 5. Run migrations

    python manage.py migrate

### 6. Create an administrator

    python manage.py createsuperuser

### 7. Start the development server

    python manage.py runserver

Open http://127.0.0.1:8000/ in your browser.

## Project Structure

- `apps/` - Django applications.
- `config/` - Project configuration and settings.
- `templates/` - HTML templates.
- `static/` - CSS, JavaScript, and images.
- `requirements/` - Dependency files.
- `tests/` - Project-level tests.

## Settings

- `config.settings.base` - Shared settings.
- `config.settings.development` - Development settings.
- `config.settings.production` - Production settings.

## Security

- Never commit your `.env` file.
- Keep your production secret key private.
- Configure HTTPS before production deployment.
- Set `DJANGO_ALLOWED_HOSTS` to your production domains.

## Author

Your Name
