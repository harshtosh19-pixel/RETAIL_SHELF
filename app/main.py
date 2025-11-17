"""Minimal FastAPI app for retail-shelf
Run with:
  pip install -r requirements.txt
  uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
"""
from fastapi import FastAPI
import os

from app.vertex_client import VertexClient
from app.ticketer import Ticketer

app = FastAPI(title="retail-shelf")

vc = VertexClient()
ticketer = Ticketer()


@app.get("/")
async def root():
    """Health/check endpoint"""
    return {"service": "retail-shelf", "status": "ok", "next_ticket": ticketer.next_ticket()}


@app.post("/predict")
async def predict(payload: dict):
    """Placeholder prediction endpoint. Expects JSON payload.
    Returns a mocked response from VertexClient.
    """
    # In a real app you would validate payload and pass to VertexClient
    result = vc.predict(payload)
    return {"prediction": result}
