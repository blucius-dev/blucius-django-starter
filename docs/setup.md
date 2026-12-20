# Blucius Django Starter — Setup Guide

## 1. Introduction

This guide explains how to set up and use Blucius Django Starter.

Blucius Django Starter is a custom Python-based tool for generating Django projects from a reusable starter template.

## 2. Requirements

- Python 3.10 or later.
- Git.
- pip.

## 3. Get the Source Code

Clone the repository:

```bash
git clone https://github.com/blucius-dev/blucius-django-starter.git
```

Enter the project directory:

```bash
cd blucius-django-starter
```

## 4. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it.

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

## 5. Install the Generator

Install the package in editable mode:

```bash
pip install -e .
```

This command will be available after installing the project package.

## 6. Generate a Django Project

Create a project:

```bash
blucius-django new "My First Project"
```

Choose a custom output directory:

```bash
blucius-django new "My First Project" --output-dir ./projects
```

Use a custom configuration file:

```bash
blucius-django new "My First Project" --config ./blucius-django.json
```

## 7. Set Up the Generated Project

Enter the generated project directory:

```bash
cd my_first_project
```

Create a virtual environment:

```bash
python -m venv .venv
```

Install development dependencies:

```bash
pip install -r requirements/development.txt
```

Configure environment variables by copying `.env.example` to `.env`.

Run database migrations:

```bash
python manage.py migrate
```

Create an administrator:

```bash
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

## 8. Development

The generator is designed to be extended with additional features while keeping its core implementation simple.

The main source code is located in:

- `generator/cli.py`
- `generator/builder.py`
- `generator/validators.py`

## 9. Testing

Run the generator test suite using:

```bash
python -m unittest discover -s tests
```

## 10. Contributing

Contributions, bug reports, and suggestions are welcome.

Please keep changes consistent with the project's architecture and design principles.
