# Blucius Django Starter — Architecture

## 1. Overview

Blucius Django Starter is a custom Django project generator built with Python.

Its purpose is to help developers create clean, reusable, and maintainable Django projects without manually setting up the same project structure every time.

The generator uses Python's standard library at runtime. It uses `importlib.resources` to access its bundled configuration and Django template, including when installed as a package.

## 2. Architecture Principles

The project follows these principles:

- Simplicity: Avoid unnecessary complexity and dependencies.
- Modularity: Keep responsibilities separated.
- Reusability: Provide a consistent Django starter template.
- Maintainability: Make the code easy to understand and extend.
- Flexibility: Allow projects to be configured before generation.

## 3. Main Components

### Generator Engine

The `generator/` directory contains the custom project generation engine.

- `cli.py`: Handles terminal commands, arguments, and user interaction.
- `builder.py`: Copies the Django template and replaces project placeholders.
- `validators.py`: Validates project configuration and user input.

### Django Template

The `generator/resources/template/` directory contains the reusable Django project structure.

It includes:

- `apps/`: Django applications.
- `config/`: Django settings and project configuration.
- `templates/`: HTML templates.
- `static/`: CSS, JavaScript, and images.
- `requirements/`: Dependency definitions.
- `tests/`: Project-level tests.

## 4. Django Application Structure

The starter includes two initial applications.

### Accounts

Responsible for user-related functionality:

- Custom user model.
- Registration.
- Login and logout.
- User administration.

### Core

Contains shared functionality and the default homepage.

Additional applications can be added when a project requires them.

## 5. Django Settings

Settings are separated by environment:

- `base.py`: Shared configuration.
- `development.py`: Local development settings.
- `production.py`: Production settings.

This separation makes it easier to manage environment-specific configuration.

## 6. Project Generation Flow

The generator follows this process:

1. The user runs a CLI command.
2. The CLI collects project information.
3. The CLI loads and validates the configuration.
4. The CLI prepares the project context.
5. The builder generates the project.
6. The Django template is copied.
7. Custom placeholders are replaced.
8. The generated project is placed in the destination directory.

## 7. Configuration

The `generator/resources/blucius-django.json` file stores the default project configuration.

It defines project information, database preferences, and optional features.

## 8. Design Philosophy

Blucius Django Starter follows a modular monolithic Django architecture.

It avoids unnecessary abstractions and microservices.

The goal is to provide a strong foundation for solo developers and growing applications without making the initial project difficult to understand.
