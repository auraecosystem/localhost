# localhost — Aura development workspace

**localhost** is the local-first engineering workspace for experiments and integration across the Aura Ecosystem. It currently contains AI-agent prototypes, language and parser experiments, browser/Web APIs, documentation, infrastructure examples, and automation.

This repository is an integration workspace—not yet one unified runtime. Components remain independently runnable until their dependencies, interfaces, and test contracts are documented.

## Project map

| Area | Current locations | Responsibility |
|---|---|---|
| AI agents | `ADK.dev/`, `my_agent/`, `src/app/`, `src/main.py` | Agent Development Kit and search-agent experiments |
| Languages and parsers | `Parser/`, `web4lang.g4`, `docs/web4.g4`, `Xmllexers.cpp` | Grammar, lexer, parser and compiler research |
| Browser and web platform | `chrome/`, `public/web/`, `src/chromium/`, `modules/` | Browser integration and web-install experiments |
| Applications | `app/`, `public/`, `pages/` | UI and application prototypes |
| Infrastructure | `etc/`, `backend/`, `sites-enabled/`, `pinggy.io/` | Local services, networking and hosting experiments |
| Documentation | `docs/`, `profile/`, `localhost/` | Technical guides and portal content |
| Automation | `.github/workflows/`, `scripts/` | CI, validation and repository maintenance |

See [the architecture overview](docs/architecture/overview.md) for boundaries and the [development guide](docs/development/README.md) for safe setup.

## Quick start

Requirements depend on the component being explored. The repository does not currently define one universal dependency install or application entrypoint.

```bash
git clone https://github.com/auraecosystem/localhost.git
cd localhost
python3 scripts/validate_repo.py
```

For the Google ADK Python example, use a virtual environment and follow [docs/ADK.md](docs/ADK.md). For the Go ADK example, inspect `my_agent/` and its module/dependency metadata before running it. For browser experiments, begin with the relevant README or source folder rather than assuming the root is a deployable application.

## Configuration and secrets

- Copy `.env.example` to a local, untracked `.env` only when a component needs environment variables.
- Never commit API keys, access tokens, OAuth client secrets, private keys, or real user data.
- `Config.toml` is a non-secret local model-routing example. Keep credentials in environment variables.
- Treat values such as `sk_test_*`, `whsec_*`, and emulator credentials as test fixtures only; do not reuse them outside isolated local tests.

## Validation

```bash
python3 scripts/validate_repo.py
python3 -m unittest discover -s tests -v
```

GitHub Actions runs these checks on pushes and pull requests. Component-specific builds should be added only when their project manifests and reproducible commands are present.

## Repository principles

1. Preserve existing experiments; do not silently delete or relocate them.
2. Give each independently runnable component its own manifest, README, dependencies, and tests.
3. Keep credentials and machine-specific state out of version control.
4. Use least-privilege CI permissions and hosted runners for untrusted pull-request code.
5. Make integration claims only after an executable contract and test exist.

## Status

This is an evolving engineering workspace. A directory's presence is not proof that its feature is complete, production-ready, or connected to another component. Check the component documentation and CI results before depending on it.
