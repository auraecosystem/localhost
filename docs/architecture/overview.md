# Architecture overview

## Purpose

The localhost repository is a multi-project engineering workspace for the Aura Ecosystem. Its role is to host and document experiments that may later become independent packages or integrated services.

It is not currently a single application with one runtime, dependency graph, or release lifecycle. The architecture therefore uses bounded work areas and requires explicit contracts before components are coupled.

## Current domains

### AI and agent prototypes
- `ADK.dev/` and `docs/ADK.md`: Google Agent Development Kit material.
- `my_agent/`: Go ADK example.
- `src/app/` and `src/main.py`: Python search-agent and emulator experiments.
- `Library/Application_Support/Claude/`: local-client configuration sample; do not commit personal configuration or credentials.

### Language and compiler research
- `Parser/LALR/`: parser grammar experiments.
- `web4lang.g4` and `docs/web4.g4`: Web4 grammar material.
- `Xmllexers.cpp` and `modules/`: lexer and language-adjacent experiments.

The current Web4 grammar is a small arithmetic-expression prototype. It does not yet define a complete language specification, semantic analysis, type system, module system, bytecode, or runtime.

### Browser and web platform
- `chrome/`, `src/chromium/`, and `public/web/`: browser-source and Web API experiments.
- `modules/navigator.install()/`: web-install related experiments.
- `public/` and `pages/`: web-facing assets and prototypes.

These paths do not imply a complete Chromium fork or a production browser implementation.

### Infrastructure and operations
- `etc/`, `backend/`, `sites-enabled/`, `pinggy.io/`, and `bash/`: configuration and local-service experiments.
- `.github/workflows/`: CI and deployment automation.

Infrastructure samples must be reviewed before use on a network-facing or production host.

## Dependency and integration rules

1. A component owns its dependency manifest and setup instructions.
2. Cross-domain imports must use documented public interfaces, not incidental file paths.
3. Secrets are supplied at runtime through environment variables or a secret manager.
4. Network services bind to loopback by default in local development.
5. Build and test commands must be reproducible from a clean checkout.
6. Experimental or simulated behavior must be labeled as such.

## Suggested evolution

| Phase | Outcome | Exit condition |
|---|---|---|
| 1. Inventory | Map owners, manifests, entrypoints and status | Every active component has a short README |
| 2. Isolation | Separate dependency and configuration boundaries | Clean install per component |
| 3. Contracts | Define APIs, schemas and CLI interfaces | Contract tests pass |
| 4. Integration | Connect selected agents, parsers and tools | End-to-end tests pass |
| 5. Release | Version packages and publish artifacts | Reproducible release pipeline |

Do not move or delete legacy files as part of this roadmap without a path-by-path migration plan.
