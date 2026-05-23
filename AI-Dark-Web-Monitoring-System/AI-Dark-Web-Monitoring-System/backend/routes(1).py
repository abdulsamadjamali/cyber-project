from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

try:
    from .ai_engine import analyze_threat
    from .database import list_recent_scans, save_scan
except ImportError:
    from ai_engine import analyze_threat
    from database import list_recent_scans, save_scan


router = APIRouter()


class ScanRequest(BaseModel):
    query: str = Field(..., min_length=2, max_length=5000, examples=["admin@example.com password leak"])


class ScanResponse(BaseModel):
    query: str
    risk_level: str
    risk_score: int
    reason: str
    indicators: list[dict[str, Any]]
    matches: dict[str, list[str]]
    saved_scan: dict[str, Any]


@router.get("/health")
def health() -> dict[str, Any]:
    return {
        "status": "ok",
        "service": "AI-Based Dark Web Monitoring System",
        "timestamp": datetime.now(UTC).isoformat(),
    }


@router.post("/scan", response_model=ScanResponse)
def scan(payload: ScanRequest) -> dict[str, Any]:
    query = payload.query.strip()

    if not query:
        raise HTTPException(status_code=400, detail="Query cannot be empty.")

    result = analyze_threat(query)
    saved_scan = save_scan(query, result)

    return {
        "query": query,
        **result,
        "saved_scan": saved_scan,
    }


@router.get("/alerts")
def alerts() -> dict[str, Any]:
    now = datetime.now(UTC)
    simulated_alerts = [
        {
            "id": "ALRT-9001",
            "title": "Credential leak terms detected",
            "severity": "HIGH",
            "source": "Paste intelligence feed",
            "created_at": (now - timedelta(minutes=12)).isoformat(),
        },
        {
            "id": "ALRT-8934",
            "title": "Corporate email domain mentioned in dump context",
            "severity": "MEDIUM",
            "source": "Forum monitoring feed",
            "created_at": (now - timedelta(hours=1, minutes=8)).isoformat(),
        },
        {
            "id": "ALRT-8872",
            "title": "Username enumeration pattern observed",
            "severity": "LOW",
            "source": "Open-source collection",
            "created_at": (now - timedelta(hours=4, minutes=21)).isoformat(),
        },
    ]

    recent_scans = list_recent_scans()
    scan_alerts = [
        {
            "id": f"SCAN-{scan['id']}",
            "title": f"{scan['risk_level']} risk scan: {scan['query'][:64]}",
            "severity": scan["risk_level"],
            "source": "Local AI threat engine",
            "created_at": scan["created_at"],
        }
        for scan in recent_scans
    ]

    return {"alerts": scan_alerts + simulated_alerts}
