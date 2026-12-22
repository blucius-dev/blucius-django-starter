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



def prompt_database(default: str, options: list[str]) -> str:
    """Prompt the user to select a database."""

    choices = {
        str(index): database
        for index, database in enumerate(options, start=1)
    }

    print("\nSelect your database:")

    for number, database in choices.items():
        label = database.capitalize()

        if database == default:
            label += " (default)"

        print(f"  {number}. {label}")

    default_number = next(
        number for number, database in choices.items()
        if database == default
    )

    while True:
        choice = input(
            f"\nEnter your choice [{default_number}]: "
        ).strip()

        if not choice:
            return default

        if choice in choices:
            return choices[choice]

        print("Invalid choice. Please select a listed number.")



def prompt_text(label: str, default: str) -> str:
    """Prompt for text while allowing the configured default."""
    while True:
        value = input(f"{label} [{default}]: ").strip()
        if not value:
            return default
        return value



def create_project(name: str, config: dict, output_dir: Path) -> Path:
    """Validate project details and generate the Django project."""

    name = validate_project_name(name)
    slug = generate_slug(name)

    context = {
        "project_name": name,
        "project_slug": slug,
        "project_description": config["project"]["description"],
        "author_name": config["project"]["author"],
        "database_engine": config["database"]["default"],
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
        "--no-input",
        action="store_true",
        help="Use configuration defaults without interactive prompts.",
    )

    new_parser.add_argument(
        "--config",
        type=Path,
        default=None,
        help="Path to the generator configuration file.",
    )

    new_parser.add_argument(
        "--output-dir",
        type=Path,
        default=get_default_output_dir(),
        help="Directory where the project will be created.",
    )

    args = parser.parse_args(argv)

    try:
        name = args.name

        if not name:
            if args.no_input:
                raise ValueError(
                    "Project name is required when using --no-input."
                )

            name = input("Enter your project name: ").strip()

        if not name:
            raise ValueError("Project name cannot be empty.")

        config_path = args.config or DEFAULT_CONFIG
        config = load_config(config_path)

        interactive = not args.no_input and args.config is None

        if interactive:
            config["project"]["description"] = prompt_text(
                "Project description",
                config["project"]["description"],
            )
            config["project"]["author"] = prompt_text(
                "Author name",
                config["project"]["author"],
            )
            config["database"]["default"] = prompt_database(
                config["database"]["default"],
                config["database"]["options"],
            )

        destination = create_project(
            name=name,
            config=config,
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


def get_default_output_dir() -> Path:
    """Determine the default directory for generated projects."""

    package_root = Path(__file__).resolve().parent.parent

    is_source_repository = (
        (package_root / "pyproject.toml").is_file()
        and (package_root / "generator" / "resources" / "template").is_dir()
    )

    if is_source_repository:
        return package_root.parent

    return Path.cwd()


if __name__ == "__main__":
    raise SystemExit(main())
