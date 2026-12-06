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
    monkeypatch.setenv("ACCOUNTING_TOKEN", "test-token")
    assert accounting.export([{"id": 1, "amount": 5, "kind": "credit"}]) == 1
    assert sent["authorization"].startswith("Bearer ")
    assert sent["entries"][0]["amount"] == 5


def test_the_token_comes_from_the_environment(monkeypatch):
    sent = {}

    def urlopen(request, timeout):
        sent["authorization"] = request.get_header("Authorization")
        return Answer()

    monkeypatch.setattr(accounting, "urlopen", urlopen)
    monkeypatch.setenv("ACCOUNTING_TOKEN", "from-env")
    accounting.export([])
    assert sent["authorization"] == "Bearer from-env"


def test_export_refuses_to_run_without_a_token(monkeypatch):
    import pytest
    monkeypatch.delenv("ACCOUNTING_TOKEN", raising=False)
    with pytest.raises(RuntimeError):
        accounting.export([])
