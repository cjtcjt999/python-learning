import time
from functools import wraps
from typing import Any

import requests


def timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            end = time.perf_counter()
            print(f"{func.__name__} 请求耗时：{end - start:.4f} 秒")

    return wrapper


class APIClient:
    def __init__(
        self,
        base_url: str,
        timeout: float = 10,
    ):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

        self.session = requests.Session()

        self.session.headers.update(
            {
                "Accept": "application/json",
            }
        )

    @timer
    def request(
        self,
        method: str,
        path: str,
        params: dict | None = None,
        json: dict | None = None,
    ) -> Any:
        url = f"{self.base_url}/{path.lstrip('/')}"

        response = self.session.request(
            method=method,
            url=url,
            params=params,
            json=json,
            timeout=self.timeout,
        )

        response.raise_for_status()

        if response.status_code == 204 or not response.content:
            return None

        return response.json()

    def get(
        self,
        path: str,
        params: dict | None = None,
    ) -> Any:
        return self.request(
            "GET",
            path,
            params=params,
        )

    def post(
        self,
        path: str,
        data: dict,
    ) -> Any:
        return self.request(
            "POST",
            path,
            json=data,
        )

    def put(self, path: str, data: dict) -> Any:
        return self.request(
            "PUT",
            path,
            json=data,
        )

    def patch(self, path: str, data: dict) -> Any:
        return self.request(
            "PATCH",
            path,
            json=data,
        )

    def delete(self, path: str) -> Any:
        return self.request(
            "DELETE",
            path,
        )

    def close(self) -> None:
        self.session.close()
