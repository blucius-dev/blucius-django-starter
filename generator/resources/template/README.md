
# __PROJECT_NAME__

__PROJECT_DESCRIPTION__

## Requirements

- Python 3.10 or later
- pip

## Getting Started

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the environment

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements/development.txt
```

### 4. Configure environment variables

The project generator automatically creates a `.env` file containing a generated Django secret key.

Open `.env` and configure the following variables as needed:

- `DJANGO_SECRET_KEY` - Your Django secret key. Keep it private.
- `DJANGO_SETTINGS_MODULE` - Selects the settings configuration. The default is `config.settings.development`.
- `DJANGO_ALLOWED_HOSTS` - A comma-separated list of allowed domain names for production.

Use `.env.example` as a reference for the available variables.

### 5. Run database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the following addresses in your browser:

- Website: http://127.0.0.1:8000/
- Admin dashboard: http://127.0.0.1:8000/admin/

## Running Tests

Run the project's automated tests with:

```bash
python manage.py test
```

## Project Structure

```text
├── apps/
│   ├── accounts/
│   └── core/
├── config/
│   └── settings/
├── requirements/
├── static/
│   ├── css/
│   ├── images/
│   └── js/
├── templates/
│   ├── accounts/
│   ├── core/
│   └── includes/
├── tests/
├── .env
├── .env.example
└── manage.py
```

## Settings

The project uses separate settings modules:

- `config.settings.base` - Shared settings.
- `config.settings.development` - Local development settings.
- `config.settings.production` - Production settings.

## Security

- Never commit your `.env` file.
- Keep your Django secret key private.
- Configure `DJANGO_ALLOWED_HOSTS` for your production domains.
- Use HTTPS in production.
- Review your production settings before deployment.

The development server is intended for local development, not production hosting.

## Author

__AUTHOR_NAME__
