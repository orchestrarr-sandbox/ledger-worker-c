import json
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import accounting


class Answer:
    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


def test_the_export_is_signed_for_the_accounting_service(monkeypatch):
    sent = {}

    def urlopen(request, timeout):
        sent.update(url=request.full_url, entries=json.loads(request.data), authorization=request.get_header("Authorization"))
        return Answer()

    monkeypatch.setattr(accounting, "urlopen", urlopen)
    assert accounting.export([{"id": 1, "amount": 5, "kind": "credit"}]) == 1
    assert sent["authorization"].startswith("Bearer ")
    assert sent["entries"][0]["amount"] == 5
