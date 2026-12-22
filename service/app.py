"""HTTP entry point: uvicorn service.app:app"""
import base64
from contextlib import asynccontextmanager

from fastapi import FastAPI
from pydantic import BaseModel

from .model import StubModel
from .pipeline import Pipeline
from .schemas import Event
from .sink import AlertSink


class EventIn(BaseModel):
    stream_id: str
    event_id: str
    track_id: str
    ts: float
    frame_b64: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.pipeline = Pipeline(StubModel(), AlertSink())
    await app.state.pipeline.start()
    yield
    await app.state.pipeline.stop()


app = FastAPI(lifespan=lifespan)


@app.post("/events")
async def post_event(body: EventIn) -> dict:
    event = Event(body.stream_id, body.event_id, body.track_id, body.ts,
                  base64.b64decode(body.frame_b64))
    return await app.state.pipeline.submit(event)
