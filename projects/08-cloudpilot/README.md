# Project 08: CloudPilot: Cloud Infrastructure as Code

Track: advanced | Level: advanced | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Create reproducible cloud infrastructure with clear state, access control and cost safeguards. Local simulation first; a real cloud account is optional and can cost money.

## Technology set

- OpenTofu (preferred) or Terraform
- Ansible
- cloud-init
- Packer optional
- S3-compatible state storage
- IAM, VPC, security groups
- LocalStack optional

## What you build

- Reproduce on a local VM or LocalStack
- Define modules
- Remote state only with safe storage
- IAM least privilege
- VPC, subnets, routes
- Security groups
- Instance bootstrap
- Drift plan
- Destroy workflow

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Format, validate, plan
- Policy checks
- Deployment smoke test
- Restricted ingress
- Drift detection
- Destroy confirmation and resource inventory

## Incident pack (opt-in, isolated lab only)

- Bad route or security group
- Unavailable instance
- Drift
- Expired credential
- Broken bootstrap
- Leaked test resource

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
