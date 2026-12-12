import keyword
import re


def validate_project_name(name: str) -> str:
    """Validate and normalize a project name."""

    if not isinstance(name, str):
        raise ValueError("Project name must be text.")

    name = name.strip()

    if not name:
        raise ValueError("Project name cannot be empty.")

    if len(name) > 100:
        raise ValueError("Project name cannot exceed 100 characters.")

    if not re.search(r"[a-zA-Z0-9]", name):
        raise ValueError("Project name must contain letters or numbers.")

    return name


def validate_project_slug(slug: str) -> str:
    """Validate a project slug as a Python identifier."""

    if not isinstance(slug, str):
        raise ValueError("Project slug must be text.")

    slug = slug.strip()

    if not slug:
        raise ValueError("Project slug cannot be empty.")

    if not slug.isidentifier():
        raise ValueError(
            "Project slug must be a valid Python identifier."
        )

    if keyword.iskeyword(slug):
        raise ValueError(
            f"Project slug cannot be a Python keyword: {slug}."
        )

    return slug
    

def validate_database(database: str, options: list[str]) -> str:
    """Validate and normalize the selected database engine."""

    if not isinstance(database, str):
        raise ValueError("Database must be text.")

    if not isinstance(options, list) or not options:
        raise ValueError("Database options must be a non-empty list.")

    if not all(
        isinstance(option, str) and option.strip()
        for option in options
    ):
        raise ValueError(
            "Every database option must be a non-empty string."
        )

    database = database.strip().lower()
    supported_options = [option.strip().lower() for option in options]

    if database not in supported_options:
        raise ValueError(f"Unsupported database: {database}.")

    return database
        
        
def validate_config(config: dict) -> None:
    """Validate the complete generator configuration."""

    if not isinstance(config, dict):
        raise ValueError("Configuration must be a dictionary.")

    required_sections = {"project", "database", "features"}

    missing_sections = required_sections - config.keys()

    if missing_sections:
        raise ValueError(
            f"Missing configuration sections: {', '.join(sorted(missing_sections))}."
        )

    project = config["project"]
    database = config["database"]
    features = config["features"]

    if not isinstance(project, dict):
        raise ValueError("Project configuration must be a dictionary.")

    required_project_fields = {
        "name",
        "slug",
        "description",
        "author",
    }

    missing_fields = required_project_fields - project.keys()

    if missing_fields:
        raise ValueError(
            f"Missing project fields: {', '.join(sorted(missing_fields))}."
        )

    validate_project_name(project["name"])
    validate_project_slug(project["slug"])

    for field in ("description", "author"):
        value = project[field]

        if not isinstance(value, str) or not value.strip():
            raise ValueError(
                f"Project {field} must be a non-empty string."
            )

    if not isinstance(database, dict):
        raise ValueError("Database configuration must be a dictionary.")

    options = database.get("options")

    if not isinstance(options, list) or not options:
        raise ValueError("Database options must be a non-empty list.")

    if not all(isinstance(option, str) and option.strip() for option in options):
        raise ValueError("Every database option must be a non-empty string.")

    if len(options) != len(set(options)):
        raise ValueError("Database options must not contain duplicates.")

    validate_database(database.get("default"), options)

    if not isinstance(features, dict):
        raise ValueError("Features configuration must be a dictionary.")

    for feature, enabled in features.items():
        if not isinstance(feature, str) or not feature.strip():
            raise ValueError("Feature names must be non-empty strings.")

        if not isinstance(enabled, bool):
            raise ValueError(
                f"Feature '{feature}' must have a Boolean value."
            )
                    