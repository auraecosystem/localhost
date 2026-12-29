# Security and operations baseline

## Secrets and local configuration

- Never commit credentials, private keys, OAuth client secrets, personal access tokens, session cookies, or production data.
- Keep `.env`, `.env.*` (except explicitly safe example files), local IDE state, virtual environments, and build outputs untracked.
- Rotate any credential that has been committed or shared outside its intended secret store. Removing it from the latest commit does not invalidate copies in Git history.
- Use environment variables for local development and GitHub Actions secrets or an external secret manager for CI/deployment.

## Test fixtures

Strings such as `sk_test_*`, `whsec_test`, and emulator client credentials are examples, not secure credentials. Keep them confined to isolated test environments and never point fixtures at production services.

## Network exposure

- Bind local development services to loopback unless remote access is explicitly required.
- Treat tunnels, emulator endpoints, and debug dashboards as externally reachable when a tunnel or proxy is enabled.
- Do not expose admin APIs, local model endpoints, or unauthenticated emulators to the public internet.

## GitHub Actions

- Use GitHub-hosted runners for builds that execute pull-request code from contributors.
- Use minimal workflow permissions and grant write permissions only to the deployment job that needs them.
- Deploy only a dedicated static output directory; never publish the repository root.
- Pin third-party actions to reviewed immutable commit SHAs for high-assurance workflows.
- Protect deployment environments and restrict who can approve production deployments.

## Incident response

If a secret is exposed:
1. Revoke or rotate it at the issuing provider immediately.
2. Inspect provider audit logs for unexpected use.
3. Remove the secret from active files and CI configuration.
4. Assess Git history, forks, logs, artifacts, and cached copies.
5. Document the incident and add a regression check.

This document is a baseline, not a claim that every historical sample in the repository has already been remediated.
