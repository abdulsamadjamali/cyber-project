from __future__ import annotations

import os
import logging
from typing import List

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

try:
    from .database import init_db
    from .routes import router
except ImportError:
    from database import init_db
    from routes import router


def _parse_origins(env_value: str | None) -> List[str]:
    if not env_value:
        return []
    # allow comma-separated origins
    parts = [p.strip() for p in env_value.split(",") if p.strip()]
    return parts


FRONTEND_ORIGINS = os.getenv("FRONTEND_ORIGINS") or os.getenv("FRONTEND_ORIGIN")
allowed_origins = _parse_origins(FRONTEND_ORIGINS)

# In development, default to localhost origins for convenience; in production require explicit env setting
if not allowed_origins and os.getenv("ENV", "development") == "development":
    allowed_origins = ["http://localhost:5173", "http://127.0.0.1:5173"]

if not allowed_origins:
    logging.warning(
        "No FRONTEND_ORIGINS configured; CORS will be restrictive."
        " Set FRONTEND_ORIGINS to your frontend origin (e.g. https://my-app.vercel.app)."
    )


app = FastAPI(
    title="AI-Based Dark Web Monitoring System",
    description="Threat intelligence API for identifying leaked credential indicators.",
    version="1.0.0",
)

# Add CORS middleware before including routes
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    init_db()


app.include_router(router)


if __name__ == "__main__":
    import uvicorn

    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
