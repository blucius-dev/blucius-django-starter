import json
import secrets
import shutil
import tempfile

from pathlib import Path
from .validators import validate_config


def load_config(config_path: Path) -> dict:
    """Load and validate the generator configuration."""

    config_path = Path(config_path)

    if not config_path.is_file():
        raise FileNotFoundError(
            f"Configuration file not found: {config_path}"
        )

    try:
        config = json.loads(
            config_path.read_text(encoding="utf-8")
        )
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON configuration: {error}"
        ) from error

    validate_config(config)

    return config


def generate_secret_key() -> str:
    """Generate a cryptographically secure secret key."""

    return secrets.token_urlsafe(50)



def replace_placeholders(content: str, context: dict) -> str:
    """Replace custom placeholders in template content."""

    for placeholder, value in context.items():
        token = f"__{placeholder.upper()}__"
        content = content.replace(token, str(value))

    return content



def render_filename(filename: str, context: dict) -> str:
    """Replace custom placeholders in a filename."""

    return replace_placeholders(filename, context)


def create_environment_file(
    project_dir: Path,
    secret_key: str,
    database_engine: str,
) -> None:
    """Create a secure .env file from .env.example."""

    example_file = project_dir / ".env.example"
    environment_file = project_dir / ".env"

    if not example_file.is_file():
        return

    content = example_file.read_text(encoding="utf-8")
    lines = content.splitlines()

    for key, value in (
        ("DJANGO_SECRET_KEY", secret_key),
        ("DB_ENGINE", database_engine),
    ):
        matching_lines = [
            index
            for index, line in enumerate(lines)
            if line.startswith(f"{key}=")
        ]

        if key == "DJANGO_SECRET_KEY" and len(matching_lines) != 1:
            raise ValueError(
                ".env.example must contain exactly one DJANGO_SECRET_KEY entry."
            )

        if len(matching_lines) > 1:
            raise ValueError(
                f".env.example must not contain duplicate {key} entries."
            )

        if matching_lines:
            lines[matching_lines[0]] = f"{key}={value}"

    environment_file.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )



def configure_database_requirements(
    project_dir: Path,
    database_engine: str,
) -> None:
    """Add the driver required by the selected database."""

    drivers = {
        "postgresql": "psycopg[binary]>=3.2,<4",
        "mysql": "mysqlclient>=2.2,<3",
    }

    requirement = drivers.get(database_engine)

    if requirement is None:
        if database_engine == "sqlite":
            return
        raise ValueError(
            f"Unsupported database engine: {database_engine}"
        )

    requirements_file = project_dir / "requirements" / "base.txt"

    if not requirements_file.is_file():
        raise FileNotFoundError(
            f"Requirements file not found: {requirements_file}"
        )

    content = requirements_file.read_text(encoding="utf-8")
    lines = content.splitlines()

    if requirement not in lines:
        lines.append(requirement)

    requirements_file.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )


def build_project(
    template_dir: Path,
    destination: Path,
    context: dict,
) -> Path:
    """Generate a project safely from the template directory."""

    template_dir = Path(template_dir).resolve()
    destination = Path(destination).expanduser().resolve()

    if not template_dir.is_dir():
        raise FileNotFoundError(
            f"Template directory not found: {template_dir}"
        )

    if destination.exists():
        raise FileExistsError(
            f"Destination already exists: {destination}"
        )

    if destination == template_dir or template_dir in destination.parents:
        raise ValueError(
            "Destination cannot be inside the template directory."
        )

    if not isinstance(context, dict):
        raise ValueError("Project context must be a dictionary.")

    context = dict(context)
    context["secret_key"] = generate_secret_key()

    destination.parent.mkdir(parents=True, exist_ok=True)

    temporary_dir = Path(
        tempfile.mkdtemp(
            prefix=".blucius-",
            dir=destination.parent,
        )
    )

    staging_dir = temporary_dir / "project"
    staging_dir.mkdir()

    try:
        for source in sorted(template_dir.rglob("*")):

            if source.is_symlink():
                raise ValueError(
                    f"Symbolic links are not supported: {source}"
                )

            relative_path = source.relative_to(template_dir)

            rendered_parts = [
                render_filename(part, context)
                for part in relative_path.parts
            ]

            if any(
                part in ("", ".", "..")
                or "/" in part
                or "\\" in part
                for part in rendered_parts
            ):
                raise ValueError(
                    f"Invalid rendered path: {relative_path}"
                )

            target = staging_dir.joinpath(*rendered_parts)

            if not target.resolve().is_relative_to(staging_dir):
                raise ValueError(
                    f"Unsafe destination path: {target}"
                )

            if source.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue

            target.parent.mkdir(parents=True, exist_ok=True)

            if target.exists():
                raise FileExistsError(
                    f"Duplicate generated path: {target}"
                )

            content = source.read_bytes()

            if b"\0" not in content:
                try:
                    text_content = content.decode("utf-8")
                except UnicodeDecodeError:
                    target.write_bytes(content)
                else:
                    rendered_content = replace_placeholders(
                        text_content,
                        context,
                    )
                    target.write_text(
                        rendered_content,
                        encoding="utf-8",
                    )
            else:
                target.write_bytes(content)

        if destination.exists():
            raise FileExistsError(
                f"Destination already exists: {destination}"
            )

        create_environment_file(
            staging_dir,
            context["secret_key"],
            context.get("database_engine", "sqlite"),
        )

        configure_database_requirements(
            staging_dir,
            context.get("database_engine", "sqlite"),
        )

        staging_dir.rename(destination)

        return destination

    finally:
        shutil.rmtree(temporary_dir, ignore_errors=True)
