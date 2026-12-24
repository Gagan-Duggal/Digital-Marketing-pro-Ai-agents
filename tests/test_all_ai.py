import json
import pytest
from marketing_ai.ai import TASKS as AI_TASKS, interpret
from marketing_ai.service import TASKS, execute
from marketing_ai.examples import EXAMPLES
from marketing_ai.structured import recommendations
from marketing_ai.providers import ProviderError

class Fake:
    def __init__(self, output="Advice"):
        self.output = output
        self.prompt = ""
    def generate(self, prompt):
        self.prompt = prompt
        return self.output

@pytest.mark.parametrize("task", TASKS)
def test_ai_dispatch(task, monkeypatch):
    monkeypatch.delenv("MARKETING_OFFLINE_ONLY", raising=False)
    provider = Fake()
    assert interpret(task, execute(task, EXAMPLES[task]), provider) == "Advice"
    assert AI_TASKS[task] in provider.prompt

def test_registry():
    assert set(AI_TASKS) == set(TASKS)
    result = execute("portfolio", EXAMPLES["portfolio"])
    assert len(result["agents"]) == 10
    assert not result["missing_agents"]

def test_structured(monkeypatch):
    monkeypatch.delenv("MARKETING_OFFLINE_ONLY", raising=False)
    data = {"summary": "Review", "actions": [{"title": "Test", "rationale": "Evidence", "measurement": "CTR", "priority": "high"}], "limitations": ["Synthetic"]}
    assert recommendations("google_ads", {}, Fake(json.dumps(data))) == data
    with pytest.raises(ProviderError):
        recommendations("google_ads", {}, Fake("not json"))

def test_offline(monkeypatch):
    monkeypatch.setenv("MARKETING_OFFLINE_ONLY", "1")
    with pytest.raises(ValueError):
        interpret("seo", {}, Fake())
    with pytest.raises(ValueError):
        recommendations("seo", {}, Fake())

@pytest.mark.parametrize("data", [{}, {"unknown": {}}, {"seo": []}])
def test_invalid_portfolio(data):
    with pytest.raises(ValueError):
        execute("portfolio", data)
