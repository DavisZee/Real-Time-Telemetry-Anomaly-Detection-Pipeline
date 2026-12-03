"""Test files for simulators"""
from telemetry.simulator import EndpointConfig, ServiceConfig

def test_endpoint_config_creation():
    ep1 = EndpointConfig(name="/login", median=50.0, normal_error_rate=0.001)
    print("test test sim")
    assert ep1.name == "/login"
    assert ep1.median == 50.0
    assert ep1.normal_error_rate == 0.001
    