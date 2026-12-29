# Development guide

## Start with repository validation

Use Python 3.11+ (the validator uses the standard library):

```bash
python3 scripts/validate_repo.py
python3 -m unittest discover -s tests -v
```

These checks validate repository-level contracts only. They do not claim to build every experiment in this workspace.

## Work on an individual component

Before installing dependencies or running a project:

1. Read its README and inspect its manifest (`pyproject.toml`, `requirements.txt`, `go.mod`, `package.json`, `.csproj`, etc.).
2. Confirm the supported language/runtime version.
3. Create an isolated virtual environment or use the component's documented package manager.
4. Copy only the required variables from `.env.example`; never paste credentials into source files.
5. Run the component's own tests and document any external services it needs.

## Python ADK example

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install google-adk
```

On Windows PowerShell, activate with `.venv\\Scripts\\Activate.ps1`.

The sample agent may require a Google API key. Set it in the shell or an untracked local environment file. Do not commit the key.

## Go ADK example

Inspect `my_agent/` for its module metadata and verify the ADK package version before installing or running it. The source currently references Google's ADK and GenAI packages; a Go module manifest and a documented test command are required for a reproducible build.

## Branch and pull-request workflow

- Create a focused branch from the current default branch.
- Keep changes scoped and preserve unrelated experiments.
- Run repository validation and the relevant component tests.
- Open a pull request with scope, risks, test evidence, and any follow-up work.
- Do not merge automatically or bypass repository protections.

## Troubleshooting

If a command depends on a missing manifest, external service, credential, or undocumented tool, stop and record the missing prerequisite. Do not invent a substitute command and report it as a successful build.
