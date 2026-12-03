"""Generates simulated events"""
from dataclasses import dataclass

@dataclass
class EndpointConfig:
    name: str
    median: float
    normal_error_rate: float

@dataclass
class ServiceConfig:
    weight: int
    endpoints: list[EndpointConfig]

services = {
    "payments": ServiceConfig(
        weight=3,
        endpoints=[
            EndpointConfig("/charge", median=120, normal_error_rate=0.01),
            EndpointConfig("/refund", median=200, normal_error_rate=0.005),
        ],
    ),
}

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
