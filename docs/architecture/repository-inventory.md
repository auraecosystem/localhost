# Repository inventory (main snapshot)

**Snapshot:** Git tree `2e2f78f6564d5604f31eed22b8459ad3c52271e4`  
**Inventory method:** GitHub recursive Git tree API; the tree was not truncated.

## Measured shape

- 294 Git tree entries: 139 file blobs and 155 directory entries.
- 31 tracked files are empty or one byte long. These are not all necessarily accidental, but they need triage before anyone treats the corresponding paths as implemented.
- The only build/dependency manifest candidate found in the complete tree was `package-lock.json`; it is one byte (empty). There is no root `package.json`, no .NET solution/project file, no Cargo manifest, no Go module, no Python project manifest or requirements file, and no CMake/Make/Nix project manifest.
- The repository therefore has no reproducible, repository-wide dependency installation or build command at this snapshot.

## Work areas observed

| Area | Representative paths | Inventory assessment |
|---|---|---|
| Agent prototypes | `ADK.dev/my_agent/agent.go`, `my_agent/`, `src/app/search_agent.py`, `docs/ADK.md` | Separate language examples; no checked-in Go/Python project manifest discovered. |
| Grammar and parser research | `web4lang.g4`, `Parser/LALR/`, `.g4/`, `docs/web4.g4.md` | Grammar and design material; no parser-generation/build configuration discovered. |
| Browser/Web API experiments | `chrome/`, `public/web/`, `modules/`, `third_party/blink/`, `src/chromium/` | Scattered browser-related source snippets, not a complete Chromium checkout or independently buildable browser project. |
| Web content | `public/`, `pages/`, `index.html`, `localhost/`, `var/www/` | Static content and prototypes; deployment workflow is scoped to `public/`. |
| Host/service examples | `etc/`, `usr/`, `var/`, `sites-enabled/`, `bash/`, `pinggy.io/` | Machine/service configuration samples; not safe to apply to a host without review. |
| CI and repository tooling | `.github/workflows/`, `scripts/`, `tests/` | Repository-level validation exists; component builds are not yet defined. |

## Specific findings that affect integration

1. **The npm lockfile is not usable.** `package-lock.json` contains only a newline and there is no `package.json`. Do not run `npm ci` or infer a JavaScript app from this lockfile.
2. **The Web4 grammar is a prototype.** `web4lang.g4` covers declarations, assignments, expression statements and simple arithmetic primaries. It has no project manifest, parser-generation step, semantic/type system, module model or runtime implementation wired into CI. The extensive parser-pipeline article is design material, not proof that its illustrative Rust/WASM snippets are built here.
3. **Browser implementation claims need boundaries.** Paths under `third_party/blink/`, `src/chromium/` and `chrome/` are sparse excerpts. They are not a Chromium source checkout and cannot be compiled as a browser by themselves.
4. **Local machine configuration is present.** `Library/Application_Support/Claude/claude_desktop_config.json` points at `http://localhost:8080`; treat it as a local example, not a portable user configuration.
5. **Some service paths are transcripts or fixtures.** For example, `var/service/qmail-smtpd/run.sh` contains a pasted terminal/network transcript as well as a configuration line. It must not be treated as a production service launcher.
6. **One-byte placeholders are widespread.** The inventory script lists them from the actual checkout so maintainers can classify each as intentional placeholder, empty stub, or accidental artifact before deleting or implementing anything.
7. **Environment artifacts appear in source paths.** The tree includes `www/.venv/Scripts/activate.bat` and a `home/runner/work/actions-runner/actions-runner` subtree. These should be reviewed as possible accidental workspace captures, but this inventory does not delete them.

## Recommended dependency boundaries

- Keep Python agent examples separate until a `pyproject.toml` or explicit requirements file and a documented entrypoint exist.
- Keep Go agent examples separate until a `go.mod` and runnable package boundary exist.
- Treat Web4 grammar/parser as its own compiler workstream. Add grammar validation and generated-parser tests before adding downstream runtime bindings.
- Keep browser snippets as reference/patch experiments unless they are moved into a real Chromium checkout with matching upstream revision, GN build files and integration tests.
- Keep static-site content and deployment independent from experimental backend/service configuration.
- Add manifests only after confirming the intended component root and dependency versions; do not invent a monorepo-wide dependency graph.

## Reproducing the inventory

Run:

```bash
python3 scripts/inventory_repository.py
```

The script uses `git ls-files` when available and Python's standard library only. Its output is a fresh snapshot; this document is a point-in-time assessment and should be regenerated after significant tree changes.
