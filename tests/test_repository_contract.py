"""Repository contract tests using only the Python standard library."""
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RepositoryContractTests(unittest.TestCase):
    def test_config_is_valid_toml(self):
        config = tomllib.loads((ROOT / "Config.toml").read_text(encoding="utf-8"))
        self.assertIn("default_model", config["agent"])
        self.assertIsInstance(config["providers"], dict)

    def test_local_secrets_are_ignored(self):
        ignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
        self.assertIn(".env", ignore)
        self.assertIn("!.env.example", ignore)

    def test_architecture_and_security_docs_exist(self):
        for relative in (
            "docs/architecture/overview.md",
            "docs/development/README.md",
            "docs/operations/security.md",
        ):
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())

    def test_example_environment_has_no_populated_credentials(self):
        content = (ROOT / ".env.example").read_text(encoding="utf-8")
        self.assertNotIn("sk_test_", content)
        self.assertIn("GOOGLE_API_KEY=", content)


if __name__ == "__main__":
    unittest.main()
