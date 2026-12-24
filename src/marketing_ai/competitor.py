"""Compare user-provided feature evidence; never invent market data."""


def compare(own: dict[str, bool], competitors: dict[str, dict[str, bool]]) -> dict:
    if not isinstance(own, dict) or not isinstance(competitors, dict) or not own or not competitors or len(competitors) > 100:
        raise ValueError("Provide own features and at least one competitor")
    for features in [own, *competitors.values()]:
        if not isinstance(features, dict) or len(features) > 1000 or any(not isinstance(k, str) or not k.strip() or type(v) is not bool for k, v in features.items()):
            raise ValueError("Feature values must be booleans")
    if any(not isinstance(k, str) or not k.strip() for k in competitors):
        raise ValueError('Invalid competitor name')
    rows = {}
    for name, features in competitors.items():
        rows[name] = {
            "gaps": sorted(k for k, v in own.items() if not v and features.get(k) is True),
            "advantages": sorted(k for k, v in own.items() if v and features.get(k) is False),
            "unknown": sorted(own.keys() ^ features.keys()),
        }
    return {"comparisons": rows, "source": "user-supplied feature evidence"}
