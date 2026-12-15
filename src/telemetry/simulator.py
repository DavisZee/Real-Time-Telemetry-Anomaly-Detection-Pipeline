"""Generates simulated events"""
import math
import random
from dataclasses import dataclass

from telemetry.schemas import Event


LATENCY_SIGMA = 0.5 # spread of latencies; biger = slower outliers

@dataclass
class EndpointConfig:
    name: str
    median: float               # typical latency in ms
    normal_error_rate: float    # probability of a 500 event when healthy

@dataclass
class ServiceConfig:
    weight: int                 # relative share of total traffic
    endpoints: list[EndpointConfig]


@dataclass(frozen=True)
class BurstSpec:
    """a period where one service fails far more than normal."""
    service: str
    start: float
    end: float
    error_rate: float = 1.0

SERVICES = {
    "payments": ServiceConfig(
        weight=3,
        endpoints=[
            EndpointConfig("/charge", median=120, normal_error_rate=0.01),
            EndpointConfig("/refund", median=200, normal_error_rate=0.005),
        ],
    ),
    "search": ServiceConfig(
        weight=5,
        endpoints=[EndpointConfig("/query", median=45, normal_error_rate=0.002)],
    ),
    "inventory": ServiceConfig(
        weight=2,
        endpoints=[EndpointConfig("/stock", median=30, normal_error_rate=0.001)],
    ),
}


def _active_burst(bursts, service: str, ts: float) -> BurstSpec | None:
    """Return the burst affecting this service at time ts, if any."""
    for b in bursts:
        if b.service == service and b.start <= ts < b.end:
            return b
    return None


def generate_events(
        n: int,
        *,
        start_time: float = 0.0,
        rate_per_sec: float = 10.0,
        seed: int | None = None,
        bursts: tuple[BurstSpec, ...] = (),
) -> list[Event]:
    """generate n events in increasing timestamp order."""
    if n < 0 or rate_per_sec <= 0:
        raise ValueError("n must be. >= 0 and rate_per_sec > 0")

    rng = random.Random(seed) # own generator, so a seed makes output repeatable
    names = list(SERVICES)
    weights = [SERVICES[name].weight for name in names]

    events: list[Event] = []
    ts = start_time
    for _ in range(n):
        ts += rng.expovariate(rate_per_sec)                 # when
        service = rng.choices(names, weights=weights)[0]    # which service
        endpoint = rng.choice(SERVICES[service].endpoints)  # which endpoint

        burst = _active_burst(bursts, service, ts)          # healthy or failing
        error_rate = burst.error_rate if burst else endpoint.normal_error_rate
        status = 500 if rng.random() < error_rate else 200

        latency = rng.lognormvariate(math.log(endpoint.median), LATENCY_SIGMA) # how slow
        events.append(Event(ts, service, endpoint.name, status, latency))
    return events


"""________________________old code___________________________________________"""
"""services = {"payments": 3, "search": 5, "inventory": 2}

endpoints = {
    "payments": [
        {"name": "/charge", "median": 120, "normal_error_rate": 0.01},
        {"name": "/refund", "median": 200, "normal_error_rate": 0.005},
    ],
    "search": [
        {"name": "/query", "median": 45, "normal_error_rate": 0.002},
    ],
    "inventory": [
        {"name": "/stock", "median": 30, "normal_error_rate": 0.001},
    ],
}"""
