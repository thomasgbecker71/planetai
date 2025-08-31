# copyright becker & partner consulting gmbh, 2025
"""
Created: 2025-08-31
Unit tests for ProcessImageV2Client.
"""

import pytest
import sys
import os
SRC_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '../src'))
sys.path.insert(0, SRC_PATH)
import importlib.util
spec1 = importlib.util.spec_from_file_location("credentials", os.path.join(SRC_PATH, "credentials.py"))
credentials = importlib.util.module_from_spec(spec1)
spec1.loader.exec_module(credentials)
spec2 = importlib.util.spec_from_file_location("process_image_v2_client", os.path.join(SRC_PATH, "process_image_v2_client.py"))
process_image_v2_client = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(process_image_v2_client)

class DummyResponse:
    def __init__(self, json_data):
        self._json = json_data
    def json(self):
        return self._json
    def raise_for_status(self):
        pass

class DummySession:
    def __init__(self):
        self.last_url = None
        self.last_json = None
    def post(self, url, json):
        self.last_url = url
        self.last_json = json
        return DummyResponse({"status": "ok", "url": url, "json": json})

@pytest.fixture
def client(monkeypatch):
    creds = credentials.Credentials("http://localhost:8000", "user", "pass")
    client = process_image_v2_client.ProcessImageV2Client(creds)
    client.session = DummySession()
    return client

def test_cancel_process(client):
    resp = client.cancel_process({"processMarker": "abc"})
    assert resp["status"] == "ok"
    assert "/cancel-process" in resp["url"]

def test_check_routing_sheet(client):
    resp = client.check_routing_sheet({"routingSheet": "sheet"})
    assert resp["status"] == "ok"
    assert "/check-routing-sheet" in resp["url"]

def test_get_contingent(client):
    resp = client.get_contingent({"featureID": 1})
    assert resp["status"] == "ok"
    assert "/get-contingent" in resp["url"]

def test_get_healthcheck(client):
    resp = client.get_healthcheck({})
    assert resp["status"] == "ok"
    assert "/get-healthcheck" in resp["url"]

def test_get_log_file(client):
    resp = client.get_log_file({"fileName": "log.txt"})
    assert resp["status"] == "ok"
    assert "/get-log-file" in resp["url"]

def test_get_server_information(client):
    resp = client.get_server_information({})
    assert resp["status"] == "ok"
    assert "/get-server-information" in resp["url"]

def test_list_log_file_names(client):
    resp = client.list_log_file_names({})
    assert resp["status"] == "ok"
    assert "/list-log-file-names" in resp["url"]

def test_list_model_infos(client):
    resp = client.list_model_infos({})
    assert resp["status"] == "ok"
    assert "/list-model-infos" in resp["url"]

def test_list_module_labels(client):
    resp = client.list_module_labels({})
    assert resp["status"] == "ok"
    assert "/list-module-labels" in resp["url"]

def test_list_modules(client):
    resp = client.list_modules({})
    assert resp["status"] == "ok"
    assert "/list-modules" in resp["url"]

def test_process_image(client):
    body = {
        "imageBytes": "...",
        "routingSheetLabelList": {"moduleLabel": ["label1", "label2"]},
        "processOptions": {
            "fileId": "file-123",
            "processMarker": "marker-456",
            "fileOrigin": "origin.txt",
            "pageCountMax": 10,
            "pageIdxsToProcess": [0, 2, 4]
        }
    }
    resp = client.process_image(body)
    assert resp["status"] == "ok"
    assert "/process-image" in resp["url"]

def test_test_connection(client):
    resp = client.test_connection({})
    assert resp["status"] == "ok"
    assert "/test-connection" in resp["url"]

def test_upload_model(client):
    resp = client.upload_model({"modelBytes": "..."})
    assert resp["status"] == "ok"
    assert "/upload-model" in resp["url"]
