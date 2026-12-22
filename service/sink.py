"""Where alerts go (pager / chat webhook in production)."""
import asyncio

from .schemas import Alert


class AlertSink:
    """Delivery is a network call: it takes time and it can raise."""

    def __init__(self, latency_ms: float = 15.0):
        self.latency_ms = latency_ms
        self.sent: list[Alert] = []

    async def send(self, alert: Alert) -> None:
        await asyncio.sleep(self.latency_ms / 1000)
        self.sent.append(alert)
