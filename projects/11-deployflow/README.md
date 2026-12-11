# Project 11: DeployFlow: GitOps Deployment Platform

Track: advanced | Level: advanced | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Use Git as the desired-state source for Kubernetes deployment and controlled promotion and rollback.

## Technology set

- Kubernetes
- Argo CD
- Helm
- Kustomize
- GitHub Actions or Jenkins
- Harbor or local registry
- Trivy
- Cosign

## What you build

- Build pipeline
- Image tags and digests
- Registry
- GitOps repository
- Argo CD sync
- Development and staging overlays
- Secret handling
- Policy checks
- Rollout and rollback
- Drift reconciliation

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Pipeline succeeds
- Image pushed
- Argo sync healthy
- Desired and live state match
- Rollback restores previous version
- Drift is reconciled

## Incident pack (opt-in, isolated lab only)

- Bad manifest
- Image pull failure
- Failed rollout
- Configuration drift
- Registry unavailable
- Missing secret reference

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
