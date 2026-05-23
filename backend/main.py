from __future__ import annotations

import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

try:
    from .database import init_db
    from .routes import router
except ImportError:
    from database import init_db
    from routes import router


FRONTEND_ORIGIN = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")

app = FastAPI(
    title="AI-Based Dark Web Monitoring System",
    description="Threat intelligence API for identifying leaked credential indicators.",
    version="1.0.0",
)

allowed_origins = [FRONTEND_ORIGIN]
if FRONTEND_ORIGIN.startswith("http://localhost") or FRONTEND_ORIGIN.startswith("http://127"):
    allowed_origins.extend(["http://localhost:5173", "http://127.0.0.1:5173"])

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
