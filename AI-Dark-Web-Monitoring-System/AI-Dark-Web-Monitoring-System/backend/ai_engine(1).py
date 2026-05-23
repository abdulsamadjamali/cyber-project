from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any


EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
DOMAIN_RE = re.compile(r"\b(?:[a-z0-9-]+\.)+[a-z]{2,}\b", re.IGNORECASE)
USERNAME_RE = re.compile(r"(?i)\b(?:user(?:name)?|login|account)\s*[:=]\s*([a-z0-9_.-]{3,})\b")
PASSWORD_RE = re.compile(r"(?i)\b(?:password|passwd|pwd|credential|secret|hash)\b")


@dataclass(frozen=True)
class ThreatSignal:
    label: str
    weight: int
    description: str


KEYWORD_SIGNALS: dict[str, ThreatSignal] = {
    "password": ThreatSignal("Credential Exposure", 35, "Password-related terms were detected."),
    "passwd": ThreatSignal("Credential Exposure", 35, "Password-related terms were detected."),
    "pwd": ThreatSignal("Credential Exposure", 30, "Password shorthand was detected."),
    "credential": ThreatSignal("Credential Exposure", 30, "Credential-related language was detected."),
    "leak": ThreatSignal("Leak Indicator", 25, "Leak-related terms were detected."),
    "leaked": ThreatSignal("Leak Indicator", 25, "Leak-related terms were detected."),
    "database dump": ThreatSignal("Database Dump", 40, "Database dump language was detected."),
    "dump": ThreatSignal("Dump Indicator", 20, "Dump-related terms were detected."),
    "combo": ThreatSignal("Combo List", 25, "Combo-list language was detected."),
    "email": ThreatSignal("Email Exposure", 15, "Email-related terms were detected."),
    "username": ThreatSignal("Account Identifier", 10, "Username-related terms were detected."),
    "admin": ThreatSignal("Privileged Account", 15, "Privileged account language was detected."),
}


def _dedupe_signals(signals: list[ThreatSignal]) -> list[dict[str, Any]]:
    seen: set[tuple[str, str]] = set()
    unique: list[dict[str, Any]] = []

    for signal in signals:
        key = (signal.label, signal.description)
        if key in seen:
            continue
        seen.add(key)
        unique.append(
            {
                "label": signal.label,
                "weight": signal.weight,
                "description": signal.description,
            }
        )

    return unique


def analyze_threat(text: str) -> dict[str, Any]:
    normalized = " ".join(text.strip().split())
    lowered = normalized.lower()
    signals: list[ThreatSignal] = []
    score = 0

    for keyword, signal in KEYWORD_SIGNALS.items():
        if keyword in lowered:
            signals.append(signal)
            score += signal.weight

    emails = EMAIL_RE.findall(normalized)
    domains = DOMAIN_RE.findall(normalized)
    usernames = USERNAME_RE.findall(normalized)
    has_password_indicator = bool(PASSWORD_RE.search(normalized))

    if emails:
        signals.append(ThreatSignal("Email Pattern", 20, f"{len(emails)} email address pattern(s) found."))
        score += 20

    if usernames:
        signals.append(ThreatSignal("Username Pattern", 15, f"{len(usernames)} username indicator(s) found."))
        score += 15

    if domains:
        signals.append(ThreatSignal("Domain Pattern", 10, f"{len(domains)} domain indicator(s) found."))
        score += 10

    if emails and has_password_indicator:
        signals.append(
            ThreatSignal(
                "Email and Password Pairing",
                30,
                "Email patterns appeared alongside credential language.",
            )
        )
        score += 30

    if "database dump" in lowered or ("dump" in lowered and has_password_indicator):
        signals.append(
            ThreatSignal(
                "Likely Breach Artifact",
                30,
                "Dump language combined with credential indicators suggests breach data.",
            )
        )
        score += 30

    score = min(score, 100)

    if score >= 70:
        risk_level = "HIGH"
        reason = "Multiple high-confidence leak and credential indicators were detected."
    elif score >= 35:
        risk_level = "MEDIUM"
        reason = "Some sensitive-data indicators were detected and should be investigated."
    else:
        risk_level = "LOW"
        reason = "No strong leak pattern was detected, but continued monitoring is recommended."

    return {
        "risk_level": risk_level,
        "risk_score": score,
        "reason": reason,
        "indicators": _dedupe_signals(signals),
        "matches": {
            "emails": sorted(set(emails)),
            "domains": sorted(set(domains)),
            "usernames": sorted(set(usernames)),
        },
    }
