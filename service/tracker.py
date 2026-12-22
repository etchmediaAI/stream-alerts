"""Per-object state: decides when a track has enough hits to alert."""
from dataclasses import dataclass, field

from . import config
from .schemas import Event


@dataclass
class Track:
    last_ts: float
    last_seen: float
    hits: int = 0
    alerted: bool = False
    history: list[Event] = field(default_factory=list)


class Tracker:
    def __init__(self, clock):
        self.clock = clock
        self.tracks: dict[str, Track] = {}

    def update(self, event: Event, score: float) -> bool:
        """Record one scored event. True means this track should alert now."""
        track = self.tracks.get(event.track_id)
        if track is None or event.ts < track.last_ts:
            # Clock went backwards: the camera restarted, so this is a new object.
            track = Track(last_ts=event.ts, last_seen=self.clock())
            self.tracks[event.track_id] = track
        track.last_ts = event.ts
        track.last_seen = self.clock()
        track.history.append(event)
        if score >= config.SCORE_THRESHOLD:
            track.hits += 1
        return track.hits >= config.HITS_TO_ALERT and not track.alerted

    def mark_alerted(self, event: Event) -> None:
        self.tracks[event.track_id].alerted = True
