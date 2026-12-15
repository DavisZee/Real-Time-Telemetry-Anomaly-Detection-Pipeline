"""Test files for simulators"""
import statistics

from src.telemetry.simulator import EndpointConfig, ServiceConfig, SERVICES, BurstSpec, generate_events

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

    


