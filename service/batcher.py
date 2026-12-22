"""Collects events from all streams into shared model calls."""
import asyncio

from . import config


class Batcher:
    def __init__(self, model):
        self.model = model
        self.queue: asyncio.Queue = asyncio.Queue()
        self._worker: asyncio.Task | None = None

    async def start(self) -> None:
        self._worker = asyncio.create_task(self._run())

    async def stop(self) -> None:
        if self._worker:
            self._worker.cancel()
            await asyncio.gather(self._worker, return_exceptions=True)

    async def infer(self, frame: bytes) -> float:
        fut = asyncio.get_running_loop().create_future()
        await self.queue.put((frame, fut))
        return await fut

    async def _collect(self) -> list:
        batch = [await self.queue.get()]
        while len(batch) < config.MAX_BATCH:
            try:
                item = await asyncio.wait_for(self.queue.get(), config.MAX_WAIT_S)
            except asyncio.TimeoutError:
                break
            batch.append(item)
        return batch

    async def _run(self) -> None:
        while True:
            batch = await self._collect()
            try:
                scores = await self.model.infer([frame for frame, _ in batch])
            except Exception as exc:
                for _, fut in batch:
                    if not fut.done():
                        fut.set_exception(exc)
                continue
            for (_, fut), score in zip(batch, scores):
                if not fut.done():
                    fut.set_result(score)
