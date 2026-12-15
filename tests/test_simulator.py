"""Test files for simulators"""
import statistics

from telemetry.simulator import EndpointConfig, ServiceConfig, SERVICES, BurstSpec, generate_events

def test_endpoint_config_creation():
    ep1 = EndpointConfig(name="/login", median=50.0, normal_error_rate=0.001)
    print("test test sim")
    assert ep1.name == "/login"
    assert ep1.median == 50.0
    assert ep1.normal_error_rate == 0.001

def test_returns_requested_count():
    assert len(generate_events(100, seed=1)) == 100

def test_zero_events():
    assert generate_events(0, seed=1) == []

def test_timestamps_never_decrease():
    ts = [e.timestamp for e in generate_events(500, seed=1)]
    assert ts == sorted(ts)

def test_same_seed_gives_same_events():
    assert generate_events(200, seed=42) == generate_events(200, seed=42)

def test_different_seeds_different_events():
    assert generate_events(200, seed=1) != generate_events(200, seed= 3)

def test_median_latency_is_close_to_config():
    events = generate_events(20000, seed=5)
    charge = [e.latency_ms for e in events if e.endpoint == "/charge"]
    assert 100 < statistics.median(charge) < 140 # configured median is 120

def test_burst_forces_errors_only_for_that_service_and_window():
    burst = BurstSpec("payments", start=50, end=100, error_rate=1.0)
    events = generate_events(3000, seed=7, bursts=(burst,))

    inside = [e for e in events if e.service == "payments" and 50 <= e.timestamp < 100]
    assert inside, "test setup should produce payments events in the window"
    assert all(e.is_error for e in inside)

    others = [e for e in events if e.service != "payments" and 50 <= e.timestamp < 100]
    assert sum(e.is_error for e in others) / len(others) < 0.05

def test_negative_count_rejected():
    import pytest
    with pytest.raises(ValueError):
        generate_events(-1)