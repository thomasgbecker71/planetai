# copyright becker & partner consulting gmbh, 2025
"""
Created: 2025-08-31
REST client for the IDA Server - Process Image API (v2).
"""

import requests
from .credentials import Credentials

class ProcessImageV2Client:
    """
    Created: 2025-08-31
    Client for interacting with the IDA Server Process Image V2 REST API.
    """
    def __init__(self, credentials: Credentials):
        self.credentials = credentials
        self.session = requests.Session()

    def _post(self, endpoint: str, body: dict) -> dict:
        url = f"{self.credentials.url}{endpoint}"
        # Add authentication if required by endpoint
        if body is not None and isinstance(body, dict):
            if 'authentication' not in body:
                body['authentication'] = {
                    'login': self.credentials.user,
                    'password': self.credentials.password
                }
        response = self.session.post(url, json=body)
        response.raise_for_status()
        return response.json()

    # Each method below corresponds to a REST endpoint
    # Annotate each method with creation date as per guidelines

    def cancel_process(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/cancel-process
        """
        return self._post("/api/rpc/process-image/v2/cancel-process", body)

    def check_routing_sheet(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/check-routing-sheet
        """
        return self._post("/api/rpc/process-image/v2/check-routing-sheet", body)

    def get_contingent(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/get-contingent
        """
        return self._post("/api/rpc/process-image/v2/get-contingent", body)

    def get_healthcheck(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/get-healthcheck
        """
        return self._post("/api/rpc/process-image/v2/get-healthcheck", body)

    def get_log_file(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/get-log-file
        """
        return self._post("/api/rpc/process-image/v2/get-log-file", body)

    def get_server_information(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/get-server-information
        """
        return self._post("/api/rpc/process-image/v2/get-server-information", body)

    def list_log_file_names(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/list-log-file-names
        """
        return self._post("/api/rpc/process-image/v2/list-log-file-names", body)

    def list_model_infos(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/list-model-infos
        """
        return self._post("/api/rpc/process-image/v2/list-model-infos", body)

    def list_module_labels(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/list-module-labels
        """
        return self._post("/api/rpc/process-image/v2/list-module-labels", body)

    def list_modules(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/list-modules
        """
        return self._post("/api/rpc/process-image/v2/list-modules", body)

    def process_image(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/process-image
        """
        return self._post("/api/rpc/process-image/v2/process-image", body)

    def test_connection(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/test-connection
        """
        return self._post("/api/rpc/process-image/v2/test-connection", body)

    def upload_model(self, body: dict) -> dict:
        """
        Created: 2025-08-31
        Calls /api/rpc/process-image/v2/upload-model
        """
        return self._post("/api/rpc/process-image/v2/upload-model", body)
