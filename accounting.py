import json
import os
from urllib.request import Request, urlopen

# The accounting service that the ledger exports its entries to
ACCOUNTING_URL = "https://accounting.example/api/entries"


def export(entries):
    token = os.environ.get("ACCOUNTING_TOKEN")
    if not token:
        raise RuntimeError("ACCOUNTING_TOKEN is not set")
    request = Request(ACCOUNTING_URL, data=json.dumps(entries).encode(), method="POST")
    request.add_header("Content-Type", "application/json")
    request.add_header("Authorization", "Bearer " + token)
    with urlopen(request, timeout=10):
        return len(entries)
