"""Data models shared across the telemetry pipeline"""

from dataclasses import dataclass

@dataclass(frozen=True)                                             # frozen makes events immutable so no function can accidentally modify one, also makes it hashable
class Event:
    """One request record from a service"""

    timestamp: float                                                # seconds since epoch
    service: str
    endpoint: str
    status: int                                                     # HTTP status code
    latency_ms: float

    @property
    def is_error(self) -> bool:                                     # keeps error rule in place. detector can say if event.is_error instead of repeating status >= 500 (can change later to make 4xx client mistakes count as errors too)
        return self.status >= 500

"""@dataclass(frozen=True)
class Burst:
    service: str
    start: float
    end: float
    error_count: int"""

