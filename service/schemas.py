from dataclasses import dataclass


@dataclass(frozen=True)
class Event:
    stream_id: str   # camera, e.g. "cam-03"
    event_id: str    # assigned by the camera
    track_id: str    # object being followed, assigned by the camera
    ts: float        # capture time on the camera, epoch seconds
    frame: bytes     # encoded crop


@dataclass(frozen=True)
class Alert:
    stream_id: str
    track_id: str
    event_id: str
    ts: float
