# Project 15: OmniCloud: Multi-Cloud Production Platform

Track: advanced | Level: advanced | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Integrate cloud-native patterns across providers without claiming a local simulation is a real multi-cloud deployment. Real accounts are optional and cost money.

## Technology set

- AWS and Azure optional
- Kubernetes
- OpenTofu or Terraform
- Crossplane
- Istio
- Vault or OpenBao
- Argo CD
- OpenTelemetry
- ExternalDNS
- cert-manager

## What you build

- Start with a local cluster and provider abstractions
- Reusable IaC
- Identity boundaries
- Cluster deployment
- Service mesh
- GitOps
- Secret synchronization
- Telemetry
- Cost and teardown controls

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Provider-neutral module tests
- Cluster health
- GitOps sync
- Mesh mTLS
- Trace flow
- Secret rotation test
- Resource inventory and cleanup

## Incident pack (opt-in, isolated lab only)

- Simulated provider API outage
- Broken inter-cluster route
- Expired test secret
- Service mesh policy error
- IaC drift

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
