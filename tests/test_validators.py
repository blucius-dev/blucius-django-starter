import unittest

from generator.validators import (
    validate_project_name,
    validate_project_slug,
    validate_database,
    validate_config,
)


class TestProjectName(unittest.TestCase):

    def test_valid_name(self):
        self.assertEqual(
            validate_project_name(" My Django Project "),
            "My Django Project",
        )

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            validate_project_name(" ")

    def test_name_too_long(self):
        with self.assertRaises(ValueError):
            validate_project_name("a" * 101)

    def test_name_without_letters_or_numbers(self):
        with self.assertRaises(ValueError):
            validate_project_name("---")


class TestProjectSlug(unittest.TestCase):

    def test_valid_slug(self):
        self.assertEqual(
            validate_project_slug("my_django_project"),
            "my_django_project",
        )

    def test_invalid_slug(self):
        with self.assertRaises(ValueError):
            validate_project_slug("my-project")

    def test_python_keyword(self):
        with self.assertRaises(ValueError):
            validate_project_slug("class")


class TestDatabase(unittest.TestCase):

    def test_valid_database(self):
        self.assertEqual(
            validate_database(
                " SQLITE ",
                ["sqlite", "postgresql", "mysql"],
            ),
            "sqlite",
        )

    def test_unsupported_database(self):
        with self.assertRaises(ValueError):
            validate_database("oracle", ["sqlite", "mysql"])

    def test_empty_options(self):
        with self.assertRaises(ValueError):
            validate_database("sqlite", [])


class TestConfiguration(unittest.TestCase):

    def setUp(self):
        self.config = {
            "project": {
                "name": "My Django Project",
                "slug": "my_django_project",
                "description": "A Django web application.",
                "author": "Your Name",
            },
            "database": {
                "default": "sqlite",
                "options": ["sqlite", "postgresql", "mysql"],
            },
            "features": {
                "accounts": True,
                "docker": False,
                "api": False,
                "celery": False,
            },
        }

    def test_valid_configuration(self):
        self.assertIsNone(validate_config(self.config))

    def test_missing_section(self):
        config = self.config.copy()
        del config["features"]

        with self.assertRaises(ValueError):
            validate_config(config)

    def test_missing_project_field(self):
        config = {
            **self.config,
            "project": {
                "name": "My Django Project",
                "slug": "my_django_project",
                "author": "Your Name",
            },
        }

        with self.assertRaises(ValueError):
            validate_config(config)

    def test_duplicate_database_options(self):
        config = {
            **self.config,
            "database": {
                "default": "sqlite",
                "options": ["sqlite", "sqlite"],
            },
        }

        with self.assertRaises(ValueError):
            validate_config(config)

    def test_non_boolean_feature(self):
        config = {
            **self.config,
            "features": {
                "accounts": "true",
            },
        }

        with self.assertRaises(ValueError):
            validate_config(config)


if __name__ == "__main__":
    unittest.main()
