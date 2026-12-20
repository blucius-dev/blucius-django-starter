"""Command-line interface for Blucius Django Starter."""

import argparse
import re
import sys
import shlex

from pathlib import Path
from .builder import build_project, load_config
from .validators import validate_project_name, validate_project_slug
from importlib.resources import files

RESOURCE_DIR = files("generator.resources")
DEFAULT_CONFIG = Path(str(RESOURCE_DIR / "blucius-django.json"))
TEMPLATE_DIR = Path(str(RESOURCE_DIR / "template"))


def generate_slug(name: str) -> str:
    """Convert a project name into a valid Python package name."""

    slug = re.sub(r"[^a-zA-Z0-9]+", "_", name.lower()).strip("_")

    if not slug or not slug[0].isalpha() or slug.isidentifier() is False:
        slug = f"project_{slug}"

    return validate_project_slug(slug)


def create_project(name: str, config_path: Path, output_dir: Path) -> Path:
    """Validate project details and generate the Django project."""

    name = validate_project_name(name)
    config = load_config(config_path)

    slug = generate_slug(name)

    context = {
        "project_name": name,
        "project_slug": slug,
        "project_description": config["project"]["description"],
        "author_name": config["project"]["author"],
    }

    destination = Path(output_dir).expanduser().resolve() / slug

    return build_project(
        template_dir=TEMPLATE_DIR,
        destination=destination,
        context=context,
    )


def main(argv=None) -> int:
    """Run the command-line interface."""

    parser = argparse.ArgumentParser(
        prog="blucius-django",
        description="Generate Django projects with Blucius Django Starter.",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    new_parser = subparsers.add_parser(
        "new",
        help="Create a new Django project.",
    )

    new_parser.add_argument(
        "name",
        nargs="?",
        help="Name of the new Django project.",
    )

    new_parser.add_argument(
        "--config",
        type=Path,
        default=DEFAULT_CONFIG,
        help="Path to the generator configuration file.",
    )

    new_parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path.cwd(),
        help="Directory where the project will be created.",
    )

    args = parser.parse_args(argv)

    try:
        name = args.name

        if not name:
            name = input("Enter your project name: ").strip()

        if not name:
            raise ValueError("Project name cannot be empty.")

        destination = create_project(
            name=name,
            config_path=args.config,
            output_dir=args.output_dir,
        )

        print("\nProject created successfully!")
        print(f"Project location: {destination}")
        print("\nNext steps:")
        print(f"  cd {shlex.quote(str(destination))}")
        print("  python -m venv .venv")
        print("  pip install -r requirements/development.txt")
        print("  python manage.py migrate")
        print("  python manage.py runserver")

        return 0

    except (ValueError, FileNotFoundError, FileExistsError, OSError) as error:
        print(f"\nError: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
