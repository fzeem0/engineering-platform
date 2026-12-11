# Project 09: SecretVault: Secure Delivery Pipeline

Track: advanced | Level: advanced | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Build a supply-chain security workflow for source, images, secrets and runtime controls. Use fake credentials only.

## Technology set

- OpenBao or Vault
- SOPS
- Gitleaks
- Trivy
- Semgrep CE
- Cosign
- Syft
- Grype
- Falco
- OPA or Conftest
- Docker or Kubernetes

## What you build

- Scan source and dependencies
- Block secrets in commits
- Generate an SBOM
- Sign the image
- Verify the signature
- Policy gate
- Secret injection
- Least privilege runtime
- Audit

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Seeded test secret detected
- Vulnerable test image blocked
- SBOM produced
- Signature verification passes
- Policy denies unsafe manifest
- No secret in logs

## Incident pack (opt-in, isolated lab only)

- Expired test credential
- Dummy secret committed on purpose
- Vulnerable test image
- Wrong RBAC
- Failed signature verification

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
