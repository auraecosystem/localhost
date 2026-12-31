"""Tests for the dependency-free repository inventory helper."""
import unittest

from scripts.inventory_repository import summarize_paths


class InventorySummaryTests(unittest.TestCase):
    def test_detects_root_entries_and_manifests(self):
        result = summarize_paths([
            "src/main.py",
            "package.json",
            "docs/README.md",
            "Cargo.toml",
        ])
        self.assertEqual(result["tracked_file_count"], 4)
        self.assertEqual(result["manifest_candidates"], ["Cargo.toml", "package.json"])
        self.assertEqual(result["root_entries"], ["Cargo.toml", "docs", "package.json", "src"])

    def test_counts_empty_or_one_byte_files(self):
        result = summarize_paths(["a.py", "b.lock"], ["b.lock"])
        self.assertEqual(result["empty_or_one_byte_count"], 1)
        self.assertEqual(result["empty_or_one_byte_files"], ["b.lock"])

    def test_normalizes_duplicate_paths_without_corrupting_dotfiles(self):
        result = summarize_paths(["src\\main.py", "./src/main.py", ".env.example", ".codex/agent.md"])
        self.assertEqual(result["tracked_file_count"], 3)
        self.assertIn(".env.example", result["root_entries"])
        self.assertIn(".codex", result["root_entries"])


if __name__ == "__main__":
    unittest.main()
