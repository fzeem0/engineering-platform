"""Deterministic acceptance checks.

A check is a small declarative HTTP probe. This module never runs shell
commands from a check file: only HTTP(S) GET requests to a target that the
learner supplies. Results are facts (status, body match, header match), not
opinions.
"""

from __future__ import annotations

import ipaddress
import re
import socket
import time
from dataclasses import dataclass
from urllib.parse import urljoin, urlsplit

import httpx

ALLOWED_SCHEMES = {"http", "https"}
BLOCKED_HOSTS = {"169.254.169.254", "metadata.google.internal", "metadata"}
DEFAULT_TIMEOUT = 5.0
MAX_TIMEOUT = 15.0
MAX_BODY_CHARS = 64 * 1024


class TargetError(ValueError):
    """The learner target is not a valid, allowed HTTP(S) URL."""


@dataclass(frozen=True)
class CheckResult:
    check_id: str
    status: str  # pass | fail | error | skipped
    detail: str
    duration_ms: int


def _ms(started: float) -> int:
    return int((time.perf_counter() - started) * 1000)


def _resolve(host: str) -> list[str]:
    try:
        infos = socket.getaddrinfo(host, None)
    except OSError as exc:
        raise TargetError(f"Cannot resolve host {host!r}") from exc
    return sorted({info[4][0] for info in infos})


def _check_scheme_and_host(url: str) -> str:
    parts = urlsplit(url.strip())
    if parts.scheme not in ALLOWED_SCHEMES:
        raise TargetError("Target must be an http or https URL")
    host = (parts.hostname or "").lower()
    if not host:
        raise TargetError("Target URL has no host")
    if host in BLOCKED_HOSTS:
        raise TargetError("Cloud metadata endpoints are blocked")
    return host


def validate_target(url: str) -> str:
    """Reject anything that is not a plain HTTP(S) URL to an allowed address."""
    host = _check_scheme_and_host(url)
    for address in _resolve(host):
        ip = ipaddress.ip_address(address)
        if ip.is_link_local or ip.is_multicast or ip.is_unspecified:
            raise TargetError(f"Address {address} is not allowed")
    return url.strip()


def _new_client(timeout: float) -> httpx.Client:
    return httpx.Client(follow_redirects=True, timeout=timeout)


def run_http_check(check_id: str, spec: dict, target_url: str) -> CheckResult:
    request = (spec or {}).get("request") or {}
    path = str(request.get("path", "/"))
    url = urljoin(target_url.rstrip("/") + "/", path.lstrip("/"))
    _check_scheme_and_host(url)  # defence in depth; no DNS lookup here

    timeout = min(float(request.get("timeout_seconds", DEFAULT_TIMEOUT)), MAX_TIMEOUT)
    expect_status = request.get("expect_status")
    expect_body = request.get("expect_body_contains")
    expect_header = request.get("expect_header") or {}

    started = time.perf_counter()
    client = _new_client(timeout)
    try:
        response = client.get(url, headers={"user-agent": "engineering-platform-verifier/0.1"})
    except httpx.HTTPError as exc:
        return CheckResult(check_id, "error", f"Request failed: {type(exc).__name__}", _ms(started))
    finally:
        client.close()

    body = response.text[:MAX_BODY_CHARS]
    if expect_status is not None and response.status_code != int(expect_status):
        return CheckResult(
            check_id,
            "fail",
            f"Expected status {expect_status}, got {response.status_code}",
            _ms(started),
        )
    if expect_body and str(expect_body) not in body:
        return CheckResult(check_id, "fail", f"Body did not contain {expect_body!r}", _ms(started))
    for name, pattern in expect_header.items():
        value = response.headers.get(str(name), "")
        if not re.search(str(pattern), value, re.IGNORECASE):
            return CheckResult(
                check_id,
                "fail",
                f"Header {name!r} was {value!r}, expected match {pattern!r}",
                _ms(started),
            )
    return CheckResult(
        check_id,
        "pass",
        f"Status {response.status_code}, {len(response.content)} bytes in {_ms(started)} ms",
        _ms(started),
    )


def run_checks(checks: list[dict], target_url: str) -> list[CheckResult]:
    """Run every check that has a runnable definition; skip the rest honestly."""
    results: list[CheckResult] = []
    for check in checks:
        check_id = str(check.get("id"))
        spec = check.get("spec") or {}
        if not check.get("implemented") or spec.get("kind") != "http":
            results.append(CheckResult(check_id, "skipped", "No runnable definition yet", 0))
            continue
        try:
            results.append(run_http_check(check_id, spec, target_url))
        except Exception as exc:  # noqa: BLE001 - a broken check must not stop the batch
            results.append(
                CheckResult(check_id, "error", f"Check crashed: {type(exc).__name__}", 0)
            )
    return results
