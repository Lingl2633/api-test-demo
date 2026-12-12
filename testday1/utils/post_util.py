import logging
import requests

logger = logging.getLogger(__name__)


class RequestMinclient:
    def __init__(self,base_url: str,timeout: int = 10):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()

    def request(self, method: str, path: str, **kwargs):
        url = self.base_url + path
        logger.info("→ %s %s params=%s json=%s",
                    method.upper(), url,
                    kwargs.get("params"), kwargs.get("json"))
        resp = self.session.request(method, url, timeout=self.timeout, **kwargs)
        logger.info("← %s %s body=%s", resp.status_code, url, resp.text[:200])
        return resp

    def get(self, path: str, auth: tuple = None, headers: dict = None):
        return self.request("GET", path, auth=auth, headers=headers)

    def post(self, path: str, data: dict, headers: dict = None):
        return self.request("POST", path, json=data, headers=headers)

    def put(self, path: str, data: dict):
        return self.request("PUT", path, json=data)

    def delete(self, path: str):
        return self.request("DELETE", path)

    def close(self):
        self.session.close()

