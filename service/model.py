"""Stand-in for the GPU model. Treat as a vendor library: do not change it."""
import asyncio


class StubModel:
    """One device, one call at a time. Cost = fixed overhead + a bit per item."""

    def __init__(self, base_ms: float = 20.0, per_item_ms: float = 1.0):
        self.base_ms = base_ms
        self.per_item_ms = per_item_ms
        self.batch_sizes: list[int] = []
        self._device = asyncio.Lock()

    async def infer(self, frames: list[bytes]) -> list[float]:
        async with self._device:
            self.batch_sizes.append(len(frames))
            await asyncio.sleep((self.base_ms + self.per_item_ms * len(frames)) / 1000)
            return [f[0] / 255 if f else 0.0 for f in frames]
