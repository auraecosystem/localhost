#!/usr/bin/env python3
"""Inventory tracked repository files without third-party dependencies."""
from __future__ import annotations

import json
import subprocess
from collections import Counter
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_NAMES = {
    "package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock",
    "Cargo.toml", "Cargo.lock", "go.mod", "go.sum", "pyproject.toml",
    "requirements.txt", "Pipfile", "poetry.lock", "Gemfile", "Gemfile.lock",
    "composer.json", "composer.lock", "CMakeLists.txt", "meson.build",
    "Makefile", "flake.nix", "default.nix", "Dockerfile", "compose.yaml",
    "compose.yml", "justfile",
}


def tracked_paths(root: Path = ROOT) -> list[str]:
    """Return Git-tracked paths; fall back to a source-tree walk outside Git."""
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z"],
            check=True, capture_output=True,
        )
        return sorted(p for p in result.stdout.decode().split("\0") if p)
    except (OSError, subprocess.CalledProcessError):
        paths = []
        for path in root.rglob("*"):
            if not path.is_file() or ".git" in path.parts:
                continue
            paths.append(path.relative_to(root).as_posix())
        return sorted(paths)


def summarize_paths(paths: Iterable[str], empty_paths: Iterable[str] = ()) -> dict:
    """Build a deterministic summary from repository-relative paths."""
    normalized = []
    for item in paths:
        path = item.replace("\\", "/")
        if path.startswith("./"):
            path = path[2:]
        normalized.append(path)
    normalized = sorted(set(normalized))
    extensions = Counter()
    manifests = []
    root_entries = set()
    for path in normalized:
        parts = path.split("/")
        root_entries.add(parts[0])
        name = parts[-1]
        suffix = Path(name).suffix.lower() or "[no extension]"
        extensions[suffix] += 1
        if name in MANIFEST_NAMES or name.endswith((".csproj", ".fsproj", ".vbproj", ".sln", ".slnx")):
            manifests.append(path)
    empty = sorted(set(empty_paths))
    return {
        "tracked_file_count": len(normalized),
        "root_entries": sorted(root_entries),
        "manifest_candidates": sorted(manifests),
        "empty_or_one_byte_files": empty,
        "empty_or_one_byte_count": len(empty),
        "extension_counts": dict(sorted(extensions.items(), key=lambda item: (-item[1], item[0]))),
    }


def main() -> int:
    paths = tracked_paths()
    empty = [p for p in paths if (ROOT / p).is_file() and (ROOT / p).stat().st_size <= 1]
    print(json.dumps(summarize_paths(paths, empty), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
