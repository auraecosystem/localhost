#!/usr/bin/env python3
"""Validate repository-level invariants without installing project dependencies."""
from __future__ import annotations

import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        ERRORS.append(message)


def main() -> int:
    config_path = ROOT / "Config.toml"
    require(config_path.is_file(), "Config.toml must exist")
    if config_path.is_file():
        try:
            config = tomllib.loads(config_path.read_text(encoding="utf-8"))
            require(isinstance(config.get("agent"), dict), "Config.toml must define [agent]")
            require(bool(config.get("agent", {}).get("default_model")), "[agent].default_model must be set")
            require(isinstance(config.get("providers"), dict), "Config.toml must define [providers]")
        except (tomllib.TOMLDecodeError, OSError) as exc:
            ERRORS.append(f"Config.toml is invalid: {exc}")

    for path in (
        "README.md",
        "docs/architecture/overview.md",
        "docs/development/README.md",
        "docs/operations/security.md",
        ".env.example",
        ".gitignore",
    ):
        require((ROOT / path).is_file(), f"Required project file is missing: {path}")

    ignore_path = ROOT / ".gitignore"
    if ignore_path.is_file():
        ignore = ignore_path.read_text(encoding="utf-8")
        require(".env" in ignore, ".gitignore must exclude local .env files")
        require("!.env.example" in ignore, ".gitignore must allow the safe .env.example")

    example = ROOT / ".env.example"
    if example.is_file():
        content = example.read_text(encoding="utf-8")
        require("sk_test_" not in content, ".env.example must not contain test credentials")
        require("YOUR_API_KEY" not in content, ".env.example should use empty placeholders")

    if ERRORS:
        for error in ERRORS:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
