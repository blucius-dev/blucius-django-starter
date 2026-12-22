import json
import tempfile
import unittest

from pathlib import Path

from generator.builder import (
    load_config,
    generate_secret_key,
    replace_placeholders,
    render_filename,
    build_project,
)


class TestConfigurationLoading(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.config_path = Path(self.temp_dir.name) / "config.json"

        self.config = {
            "project": {
                "name": "Test Project",
                "slug": "test_project",
                "description": "A test application.",
                "author": "Blucius",
            },
            "database": {
                "default": "sqlite",
                "options": ["sqlite", "postgresql", "mysql"],
            },
            "features": {
                "accounts": True,
            },
        }

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_valid_config(self):
        self.config_path.write_text(json.dumps(self.config))

        result = load_config(self.config_path)

        self.assertEqual(result, self.config)

    def test_missing_config_file(self):
        with self.assertRaises(FileNotFoundError):
            load_config(Path(self.temp_dir.name) / "missing.json")

    def test_invalid_json(self):
        self.config_path.write_text("{invalid json}")

        with self.assertRaises(ValueError):
            load_config(self.config_path)


class TestSecretGeneration(unittest.TestCase):

    def test_secret_key_is_generated(self):
        secret = generate_secret_key()

        self.assertIsInstance(secret, str)
        self.assertTrue(secret)
        self.assertEqual(len(secret), 67)

    def test_secret_keys_are_unique(self):
        first = generate_secret_key()
        second = generate_secret_key()

        self.assertNotEqual(first, second)


class TestPlaceholderReplacement(unittest.TestCase):

    def test_replace_placeholder(self):
        result = replace_placeholders(
            "Project: __PROJECT_NAME__",
            {"project_name": "Blucius"},
        )

        self.assertEqual(result, "Project: Blucius")

    def test_preserve_unmatched_placeholder(self):
        result = replace_placeholders(
            "Hello {{ user.username }}",
            {},
        )

        self.assertEqual(result, "Hello {{ user.username }}")

    def test_render_filename(self):
        result = render_filename(
            "__PROJECT_SLUG__.py",
            {"project_slug": "my_project"},
        )

        self.assertEqual(result, "my_project.py")


class TestProjectBuilding(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

        self.template_dir = self.root / "template"
        self.template_dir.mkdir()

        (self.template_dir / "README.md").write_text(
            "# __PROJECT_NAME__\n"
        )

        (self.template_dir / ".env.example").write_text(
            "DJANGO_SECRET_KEY=\n"
            "DJANGO_SETTINGS_MODULE=config.settings.development\n"
            "DB_ENGINE=sqlite\n"
        )

        requirements_dir = self.template_dir / "requirements"
        requirements_dir.mkdir()
        (requirements_dir / "base.txt").write_text(
            "Django>=5.2,<5.3\n"
        )

        (self.template_dir / "binary.dat").write_bytes(
            b"\x00\x01\x02\xff"
        )

        self.destination = self.root / "generated_project"

        self.context = {
            "project_name": "Blucius Test",
            "project_slug": "blucius_test",
        }

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_build_project(self):
        result = build_project(
            self.template_dir,
            self.destination,
            self.context,
        )

        self.assertEqual(result, self.destination)
        self.assertTrue(self.destination.is_dir())

    def test_sqlite_database_configuration(self):
        self.context["database_engine"] = "sqlite"

        build_project(self.template_dir, self.destination, self.context)

        env = (self.destination / ".env").read_text()
        requirements = (
            self.destination / "requirements" / "base.txt"
        ).read_text()

        self.assertIn("DB_ENGINE=sqlite", env)
        self.assertNotIn("psycopg", requirements)
        self.assertNotIn("mysqlclient", requirements)

    def test_postgresql_database_configuration(self):
        self.context["database_engine"] = "postgresql"

        build_project(self.template_dir, self.destination, self.context)

        env = (self.destination / ".env").read_text()
        requirements = (
            self.destination / "requirements" / "base.txt"
        ).read_text()

        self.assertIn("DB_ENGINE=postgresql", env)
        self.assertIn("psycopg[binary]", requirements)

    def test_mysql_database_configuration(self):
        self.context["database_engine"] = "mysql"

        build_project(self.template_dir, self.destination, self.context)

        env = (self.destination / ".env").read_text()
        requirements = (
            self.destination / "requirements" / "base.txt"
        ).read_text()

        self.assertIn("DB_ENGINE=mysql", env)
        self.assertIn("mysqlclient", requirements)

    def test_replace_placeholders_in_generated_files(self):
        build_project(
            self.template_dir,
            self.destination,
            self.context,
        )

        readme = (self.destination / "README.md").read_text()

        self.assertEqual(readme, "# Blucius Test\n")

    def test_preserve_binary_files(self):
        build_project(
            self.template_dir,
            self.destination,
            self.context,
        )

        result = (self.destination / "binary.dat").read_bytes()

        self.assertEqual(result, b"\x00\x01\x02\xff")

    def test_generate_environment_file(self):
        build_project(
            self.template_dir,
            self.destination,
            self.context,
        )

        env_file = self.destination / ".env"
        example_file = self.destination / ".env.example"

        self.assertTrue(env_file.is_file())

        env_lines = env_file.read_text().splitlines()
        secret_lines = [
            line.split("=", 1)[1]
            for line in env_lines
            if line.startswith("DJANGO_SECRET_KEY=")
        ]

        self.assertEqual(len(secret_lines), 1)
        self.assertTrue(secret_lines[0])

        self.assertEqual(
            example_file.read_text().splitlines()[0],
            "DJANGO_SECRET_KEY=",
        )

    def test_existing_destination_is_protected(self):
        self.destination.mkdir()

        with self.assertRaises(FileExistsError):
            build_project(
                self.template_dir,
                self.destination,
                self.context,
            )

    def test_destination_inside_template_is_rejected(self):
        destination = self.template_dir / "generated"

        with self.assertRaises(ValueError):
            build_project(
                self.template_dir,
                destination,
                self.context,
            )


if __name__ == "__main__":
    unittest.main()
