import logging
from typing import Any, Dict, Optional
import requests

from utils.config import API_BASE_URL

logger = logging.getLogger("shopsphere.qa")


class APIClient:
    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.token: Optional[str] = None

    def set_token(self, token: Optional[str]) -> None:
        self.token = token
        if token:
            self.session.headers.update({"Authorization": f"Bearer {token}"})
        else:
            self.session.headers.pop("Authorization", None)

    def _request(self, method: str, path: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{path}"
        resp = self.session.request(method, url, timeout=15, **kwargs)
        logger.info("%s %s -> %s", method, path, resp.status_code)
        return resp

    def get(self, path: str, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        return self._request("GET", path, params=params)

    def post(self, path: str, json: Optional[Dict[str, Any]] = None) -> requests.Response:
        return self._request("POST", path, json=json)

    def put(self, path: str, json: Optional[Dict[str, Any]] = None) -> requests.Response:
        return self._request("PUT", path, json=json)

    def delete(self, path: str) -> requests.Response:
        return self._request("DELETE", path)

    def login(self, email: str, password: str) -> requests.Response:
        resp = self.post("/api/auth/login", json={"email": email, "password": password})
        if resp.status_code == 200:
            self.set_token(resp.json()["access_token"])
        return resp
