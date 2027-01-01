"""
Pytest configuration and fixtures for the Garrulus Dataset Organiser tests.
"""

import pytest
from pathlib import Path

# Get the project root directory for checked-in parser sample files.
PROJECT_ROOT = Path(__file__).parent.parent


@pytest.fixture(scope="function")
def clean_test_db(tmp_path, monkeypatch):
    """
    Run a CLI test with an isolated SQLite database in pytest's temporary folder.

    The CLI creates CampaignDB with a relative default path, so changing the
    working directory ensures both this fixture and subprocess CLI calls use
    the temporary database instead of the tracked campaign_db.db in the repo.
    """
    monkeypatch.chdir(tmp_path)

    from campaign_db import CampaignDB

    db = CampaignDB()
    success, campaign_id = db.add_campaign(
        "Test Campaign",
        "Test Description",
        "Test Location",
    )
    if not success:
        raise RuntimeError(f"Could not create test campaign: {campaign_id}")

    flight_data = {
        "id": "TEST-FLIGHT-001",
        "campaign_id": campaign_id,
        "flight_type": "mavic2",
        "flight_number": "001",
        "pilot": "Test Pilot",
        "date": "2024-01-01",
        "location": "Test Location",
        "takeoff_time": "10:00:00",
    }
    success, result = db.add_flight(flight_data)
    if not success:
        raise RuntimeError(f"Could not create test flight: {result}")

    yield


@pytest.fixture(scope="function")
def test_files_dir():
    """Fixture to provide the path to optional parser sample files."""
    return PROJECT_ROOT / "test_files"
