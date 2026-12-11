# Project 13: EdgeNet: DNS and Edge Networking

Track: advanced | Level: advanced | Verifier version: 0.1.0
Status: specification ready. Starter app: planned.

## Purpose

Build an authoritative and recursive DNS lab with a secure network edge, then run controlled routing experiments.

## Technology set

- BIND9
- CoreDNS
- Unbound
- dnsmasq
- WireGuard
- Envoy or HAProxy
- nftables
- tcpdump
- Wireshark or TShark
- MTR
- OpenSSL
- DNSSEC tooling

## What you build

- Private lab zones
- Authoritative and recursive resolvers
- Forward and reverse records
- DNSSEC validation in the lab
- IPv4 and IPv6
- VPN
- Firewall
- Edge proxy
- Packet capture and troubleshooting

## Verification checks

Deterministic checks, code not prompts. Each check returns status, message, evidence,
timestamp and verifier version.

- Correct A, AAAA and PTR
- Recursive resolution
- DNSSEC validation
- VPN connectivity
- TLS chain
- Route and firewall tests

## Incident pack (opt-in, isolated lab only)

- Wrong DNS record
- Resolver unavailable
- TTL and cache confusion
- Firewall block
- Packet loss or latency
- Expired test certificate
- Broken VPN route

## Folders

- `starter/` supplied application source. Read it, do not change it without a reason.
- `infra/` your infrastructure work for this project.
- `verify/` the checks that decide pass or fail.

## Cleanup

Stop and remove every resource this project creates, then confirm nothing is left
running. Record the cleanup command in your own notes.
