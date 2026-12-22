"""Run against the local Compose service."""
import json
import os
from urllib.request import Request, urlopen

from dotenv import load_dotenv

load_dotenv()
port = os.getenv("APP_PORT", "8001")


def request(path, method="GET"):
    req = Request(f"http://127.0.0.1:{port}{path}", method=method)
    with urlopen(req, timeout=5) as response:
        return json.load(response)


assert request("/health")["status"] == "ok"
item = request("/")
assert item["quote"] and item["author"]
print("OK: Random Quote")
