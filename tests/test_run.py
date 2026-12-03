"""Test file for all tests in run.py"""

from src.telemetry.run import main


def test_run_main():
    assert main() == -1