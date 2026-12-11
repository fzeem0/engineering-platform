# Project 06: MicroStack: Kubernetes Microservices

Track: advanced | Level: advanced | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Deploy a multi-service application on Kubernetes with safe rollout, service discovery and policy controls.

## Technology set

- Kubernetes (kind or k3d)
- containerd
- Helm
- Kustomize
- Nginx Ingress or Traefik
- CoreDNS
- PostgreSQL
- Redis
- Prometheus
- Grafana
- NetworkPolicy
- Metrics Server

## What you build

- Build images
- Manifests
- Namespaces
- ConfigMaps and Secrets
- Deployments, Services, Ingress
- Probes
- Requests and limits
- Autoscaling basics
- Helm packaging
- Network policies
- Rollout and rollback

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Pods ready
- Service-to-service test
- Ingress route
- Probes
- Limits
- Rollout
- Helm install and upgrade
- NetworkPolicy tests

## Incident pack (opt-in, isolated lab only)

- CrashLoopBackOff
- Pending due to resource requests
- Readiness failure
- DNS failure
- Blocked network policy
- Image pull failure
- Node resource pressure

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
