"""Shared task dispatch for CLI and dashboard."""
from .seo import analyze
from .content import brief
from .competitor import compare
from .workflow import run
from .campaigns import email
from .diagnostics import paid_search, paid_social, analytics_comparison
from .expansion import social_media, analytics, local_seo, strategy

HANDLERS = {"seo": analyze, "content": brief, "competitor": compare,
            "google_ads": paid_search, "meta_ads": paid_social, "email": email,
            "social_media": social_media, "analytics": analytics_comparison,
            "local_seo": local_seo, "strategy": strategy}
TASKS = (*HANDLERS, "workflow", "portfolio")

def execute(task, data):
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    import json
    try:
        if len(json.dumps(data, allow_nan=False)) > 2_000_000:
            raise ValueError("Input exceeds size limit")
    except (TypeError, OverflowError, RecursionError):
        raise ValueError("Invalid JSON input") from None
    if task == "portfolio":
        if not data or not set(data).issubset(HANDLERS):
            raise ValueError("Portfolio requires one or more known individual agent inputs")
        results = {name: execute(name, inputs) for name, inputs in data.items()}
        return {"agents": results, "missing_agents": sorted(set(HANDLERS) - set(results)),
                "limitations": "Independent evidence analyses; no causal attribution or automatic actions."}
    if task == "workflow":
        return run(data)
    if task not in HANDLERS:
        raise ValueError("Unknown task")
    try:
        return HANDLERS[task](**data)
    except (TypeError, AttributeError, KeyError, OverflowError):
        raise ValueError("Invalid agent input; consult the example") from None
