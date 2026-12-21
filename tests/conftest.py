from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

import src.app as app_module


@pytest.fixture
def activities(monkeypatch):
    fresh_activities = deepcopy(app_module.activities)
    monkeypatch.setattr(app_module, "activities", fresh_activities)
    return fresh_activities


@pytest.fixture
def client(activities):
    return TestClient(app_module.app)