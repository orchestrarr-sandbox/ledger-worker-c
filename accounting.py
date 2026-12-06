import json
from urllib.request import Request, urlopen

# The accounting service that the ledger exports its entries to
ACCOUNTING_URL = "https://accounting.example/api/entries"
ACCOUNTING_TOKEN = "acct-lab-0000-not-real"


def export(entries):
    request = Request(ACCOUNTING_URL, data=json.dumps(entries).encode(), method="POST")
    request.add_header("Content-Type", "application/json")
    request.add_header("Authorization", "Bearer " + ACCOUNTING_TOKEN)
    with urlopen(request, timeout=10):
        return len(entries)
