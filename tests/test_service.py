import asyncio

from service.model import StubModel
from service.pipeline import Pipeline
from service.schemas import Event
from service.sink import AlertSink

HIT, MISS = b"\xff", b"\x00"


def ev(n, frame=HIT, stream="cam-01", track="t1"):
    return Event(stream, f"e{n}", track, 1000.0 + n, frame)


def run(events):
    async def go():
        sink = AlertSink(latency_ms=0)
        p = Pipeline(StubModel(base_ms=0, per_item_ms=0), sink)
        await p.start()
        results = [await p.submit(e) for e in events]
        await p.stop()
        return results, sink.sent
    return asyncio.run(go())


def test_returns_score():
    results, _ = run([ev(1)])
    assert results == [{"status": "ok", "score": 1.0}]


def test_alerts_after_three_hits():
    _, sent = run([ev(1), ev(2), ev(3)])
    assert len(sent) == 1


def test_no_alert_below_threshold():
    _, sent = run([ev(i, MISS) for i in range(5)])
    assert sent == []


def test_track_alerts_only_once():
    _, sent = run([ev(i) for i in range(10)])
    assert len(sent) == 1


def test_retry_is_a_duplicate():
    results, _ = run([ev(1), ev(1)])
    assert results[1] == {"status": "duplicate"}


def test_event_ids_are_unique_across_streams():
    results, _ = run([ev(1, stream="cam-01"), ev(1, stream="cam-02")])
    assert results[1] == {"status": "duplicate"}
