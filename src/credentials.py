# copyright becker & partner consulting gmbh, 2025
"""
Created: 2025-08-31
Encapsulates credentials for the IDA Server API.
"""

class Credentials:
    """
    Created: 2025-08-31
    Stores the target URL, user, and password for API authentication.
    """
    def __init__(self, url: str, user: str, password: str):
        self.url = url
        self.user = user
        self.password = password
