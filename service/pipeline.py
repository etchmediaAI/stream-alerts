"""Ingest -> batch inference -> tracking -> alert."""
import time

from .batcher import Batcher
from .schemas import Alert, Event
from .tracker import Tracker


class Pipeline:
    def __init__(self, model, sink, clock=time.time):
        self.batcher = Batcher(model)
        self.tracker = Tracker(clock)
        self.sink = sink
        self.clock = clock
        self.seen: set[str] = set()

    async def start(self) -> None:
        await self.batcher.start()

    async def stop(self) -> None:
        await self.batcher.stop()

    async def submit(self, event: Event) -> dict:
        """Process one event. Raises if it could not be processed; callers retry."""
        if event.event_id in self.seen:
            return {"status": "duplicate"}

        score = await self.batcher.infer(event.frame)

        if self.tracker.update(event, score):
            await self.sink.send(
                Alert(event.stream_id, event.track_id, event.event_id, event.ts)
            )
            self.tracker.mark_alerted(event)

        self.seen.add(event.event_id)
        return {"status": "ok", "score": score}
