# stream-alerts

Receives detection events from cameras, scores them on one shared GPU, and
sends one alert when a tracked object gets 3 hits.

    camera -> gateway -> POST /events -> batcher -> model -> tracker -> alert

## Run

    python3 -m venv .venv && . .venv/bin/activate
    pip install -r requirements.txt
    python -m pytest -q
    uvicorn service.app:app

## Design notes

- **Batching.** Batches hold up to 32 events. An event never waits more than
  `MAX_WAIT_S` (10 ms) before its batch is sent to the model.
- **IDs.** `event_id` and `track_id` are UUIDs, unique across all cameras.
- **Memory.** The tracker drops a track after 60 s without events, so memory is
  constant.
- **Ordering.** The gateway delivers each camera's events in order.
- **Retries.** The gateway retries an event on a 5xx, or if it gets no answer
  within 100 ms. Retries carry the same `event_id`.
