Blucius Django Starter

A lightweight, reusable Django project generator designed to help developers create clean, structured Django projects quickly.

Blucius Django Starter provides a customizable project foundation with a custom user model, organized settings, reusable templates, static assets, and sensible development defaults.

Features

- Custom Python-based project generator.
- Interactive and command-line project creation.
- Custom Django user model with unique email addresses.
- Organized Django project architecture.
- Separate development and production settings.
- Automatic ".env" generation with a secure Django secret key.
- Configurable project details and database selection.
- Built-in homepage and authentication templates.
- Organized static files.
- Automated generator tests.

Requirements

- Python 3.10 or later.
- pip.
- Git (for cloning the repository).

Installation

Clone the repository:

git clone https://github.com/blucius-dev/blucius-django-starter.git
cd blucius-django-starter

Install the generator:

pip install .

For development, install in editable mode:

pip install -e .

Usage

Create a new Django project interactively:

blucius-django new

Alternatively, provide a project name:

blucius-django new "My Django Project"

Specify a custom output directory:

blucius-django new "My Django Project" --output-dir ./projects

Use a custom configuration file:

blucius-django new "My Django Project" --config ./blucius-django.json

View available commands and options:

blucius-django --help
blucius-django new --help

Generated Project Setup

Navigate into the generated project directory:

cd my_django_project

Create a virtual environment:

python -m venv .venv

Activate it.

Linux/macOS:

source .venv/bin/activate

Windows:

.venv\Scripts\activate

Install development requirements:

pip install -r requirements/development.txt

Apply database migrations:

python manage.py migrate

Create an administrator account:

python manage.py createsuperuser

Start the development server:

python manage.py runserver

Open the application:

- Homepage: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

The generator automatically creates a ".env" file containing a generated Django secret key. Edit it when additional environment configuration is needed.

For additional setup instructions, see the README included in the generated project.

Configuration

The default configuration is bundled with the generator at:

"generator/resources/blucius-django.json"

You can provide a custom JSON configuration file when generating a project.

Configuration includes:

- Project information and description.
- Database selection.
- Feature settings.

Project Architecture

blucius-django-starter/
├── .github/
│   └── workflows/
├── docs/
├── generator/
│   ├── cli.py
│   ├── builder.py
│   ├── validators.py
│   └── resources/
│       ├── blucius-django.json
│       └── template/
├── tests/
├── LICENSE
├── README.md
└── pyproject.toml

Running Tests

Run the generator test suite:

python -m unittest discover -s tests -v

To run tests in a generated Django project:

python manage.py test

Documentation

Additional documentation is available in the "docs/" directory:

- "docs/architecture.md" — project architecture and design.
- "docs/setup.md" — installation and setup guide.

License

This project is licensed under the MIT License. See "LICENSE" (LICENSE) for details.

---

Developed by Blessings Lucius.
