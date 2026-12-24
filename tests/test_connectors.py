from unittest.mock import patch
import pytest
from marketing_ai.connectors import ga4, search_console, business_profile
from marketing_ai.providers import ProviderError

@pytest.fixture(autouse=True)
def env(monkeypatch):
    monkeypatch.delenv("MARKETING_OFFLINE_ONLY", raising=False)
    for key in ("GA4_ACCESS_TOKEN", "SEARCH_CONSOLE_ACCESS_TOKEN", "BUSINESS_PROFILE_ACCESS_TOKEN"):
        monkeypatch.setenv(key, "mock-token")

@patch("marketing_ai.connectors.request_json", return_value={"rows": []})
def test_ga4(request):
    result = ga4("123", "2026-01-01", "2026-01-31")
    assert result["report"] == {"rows": []}
    assert request.call_args.args[0].endswith("/123:runReport")
    assert request.call_args.kwargs["headers"]["Authorization"] == "Bearer mock-token"

@patch("marketing_ai.connectors.request_json", return_value={"rows": []})
def test_search_console(request):
    search_console("sc-domain:example.com", "2026-01-01", "2026-01-31")
    assert "sc-domain%3Aexample.com" in request.call_args.args[0]

@patch("marketing_ai.connectors.request_json", return_value={"title": "Example"})
def test_business_profile(request):
    assert business_profile("12", "34")["report"]["title"] == "Example"
    assert request.call_args.args[0].endswith("/locations/34")

def test_invalid_and_offline(monkeypatch):
    with pytest.raises(ValueError):
        ga4("123", "2026-02-01", "2026-01-01")
    with pytest.raises(ValueError):
        search_console("file:///etc/passwd", "2026-01-01", "2026-01-31")
    monkeypatch.delenv("GA4_ACCESS_TOKEN")
    with pytest.raises(ProviderError):
        ga4("123", "2026-01-01", "2026-01-31")
    monkeypatch.setenv("MARKETING_OFFLINE_ONLY", "1")
    with pytest.raises(ValueError):
        business_profile("12", "34")
