import contextlib
import io
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

from generator.cli import generate_slug, main, get_default_output_dir


class TestSlugGeneration(unittest.TestCase):

    def test_generate_slug(self):
        self.assertEqual(
            generate_slug("My Django Project"),
            "my_django_project",
        )

    def test_generate_slug_starting_with_number(self):
        self.assertEqual(
            generate_slug("2026 Website"),
            "project_2026_website",
        )

    def test_generate_slug_with_special_characters(self):
        self.assertEqual(
            generate_slug("My-Website!"),
            "my_website",
        )


class TestCLI(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.output_dir = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_help_command(self):
        with self.assertRaises(SystemExit) as result:
            main(["--help"])

        self.assertEqual(result.exception.code, 0)

    def test_new_help_command(self):
        with self.assertRaises(SystemExit) as result:
            main(["new", "--help"])

        self.assertEqual(result.exception.code, 0)

    def test_successful_project_generation(self):
        output = io.StringIO()

        with contextlib.redirect_stdout(output):
            result = main([
                "new",
                "--no-input",
                "CLI Test Project",
                "--output-dir",
                str(self.output_dir),
            ])

        self.assertEqual(result, 0)
        self.assertTrue(
            (self.output_dir / "cli_test_project").is_dir()
        )
        self.assertIn("Project created successfully!", output.getvalue())

    def test_existing_destination(self):
        (self.output_dir / "existing_project").mkdir()

        error_output = io.StringIO()

        with contextlib.redirect_stderr(error_output):
            result = main([
                "new",
                "--no-input",
                "Existing Project",
                "--output-dir",
                str(self.output_dir),
            ])

        self.assertEqual(result, 1)
        self.assertIn("Destination already exists", error_output.getvalue())

    def test_missing_configuration(self):
        missing_config = self.output_dir / "missing.json"
        error_output = io.StringIO()

        with contextlib.redirect_stderr(error_output):
            result = main([
                "new",
                "--no-input",
                "Missing Config Project",
                "--config",
                str(missing_config),
                "--output-dir",
                str(self.output_dir),
            ])

        self.assertEqual(result, 1)
        self.assertIn("Configuration file not found", error_output.getvalue())

    def test_interactive_project_name(self):
        output = io.StringIO()

        with patch("builtins.input", side_effect=["Interactive Test", "", "", ""]):
            with contextlib.redirect_stdout(output):
                result = main([
                    "new",
                    "--output-dir",
                    str(self.output_dir),
                ])

        self.assertEqual(result, 0)
        self.assertTrue(
            (self.output_dir / "interactive_test").is_dir()
        )


class TestDefaultOutputDirectory(unittest.TestCase):

    def test_source_repository_uses_parent_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "blucius-django-starter"
            (root / "generator" / "resources" / "template").mkdir(parents=True)
            (root / "pyproject.toml").touch()

            fake_file = root / "generator" / "cli.py"
            with patch("generator.cli.__file__", str(fake_file)):
                self.assertEqual(get_default_output_dir(), root.parent)

    def test_installed_package_uses_current_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            package_root = Path(temp) / "site-packages"
            package_root.mkdir()
            expected = Path(temp) / "working-directory"

            fake_file = package_root / "generator" / "cli.py"
            with patch("generator.cli.__file__", str(fake_file)):
                with patch("generator.cli.Path.cwd", return_value=expected):
                    self.assertEqual(get_default_output_dir(), expected)


if __name__ == "__main__":
    unittest.main()
