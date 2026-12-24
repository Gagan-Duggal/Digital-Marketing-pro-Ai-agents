"""Convert explicitly scoped source reports into agent evidence."""
import math
from .service import execute

def _metric(value):
    try:
        number = float(value)
    except (ValueError, TypeError, OverflowError):
        raise ValueError("Invalid source metric") from None
    if not math.isfinite(number) or number < 0:
        raise ValueError("Invalid source metric")
    return number

def ga4_analysis(report: dict) -> dict:
    raw = report["report"]
    names = [h["name"] for h in raw["metricHeaders"]]
    required = ["sessions", "engagedSessions", "keyEvents", "totalRevenue"]
    if len(names) != len(set(names)) or not set(required).issubset(names):
        raise ValueError("Missing GA4 metrics")
    rows = raw.get("rows", [])
    metadata = raw.get("metadata", {})
    if int(raw.get("rowCount", len(rows))) != len(rows):
        raise ValueError("Incomplete GA4 report")
    totals = dict.fromkeys(required, 0.0)
    daily = []
    for row in rows:
        values = row["metricValues"]
        if len(values) != len(names):
            raise ValueError("Invalid GA4 row")
        mapped = dict(zip(names, [_metric(v["value"]) for v in values]))
        for name in required:
            totals[name] += mapped[name]
        daily.append({"date": row["dimensionValues"][0]["value"], **{k: mapped[k] for k in required}})
    inputs = {"sessions": totals["sessions"], "engaged_sessions": totals["engagedSessions"],
              "conversions": totals["keyEvents"], "revenue": totals["totalRevenue"]}
    return {"source": report["source"], "analysis": execute("analytics", inputs),
            "agent_input": inputs, "daily": daily, "currency": metadata.get("currencyCode"),
            "metadata": metadata, "limitations": ["Empty rows are not evidence of zero real activity.",
            "Thresholding, sampling and source coverage may affect totals."]}

def search_analysis(report: dict) -> dict:
    rows = report["report"].get("rows", [])
    result = []
    for row in rows:
        keys = row["keys"]
        if len(keys) != 2:
            raise ValueError("Expected query and page")
        clicks, impressions = _metric(row["clicks"]), _metric(row["impressions"])
        result.append({"query": keys[0], "page": keys[1], "clicks": clicks,
                       "impressions": impressions, "ctr": clicks / impressions if impressions else None,
                       "position": _metric(row["position"])})
    return {"source": report["source"], "rows": result,
            "opportunities": sorted((r for r in result if r["impressions"] >= 100 and r["ctr"] is not None and r["ctr"] < .02), key=lambda r: -r["impressions"])[:20],
            "limitations": ["Illustrative threshold: at least 100 impressions and CTR below 2%.",
                            "Top query/page rows only; not a complete site audit."]}

def business_analysis(report: dict) -> dict:
    raw = report["report"]
    address = raw.get("storefrontAddress", {})
    categories = raw.get("categories", {})
    names = [c.get("displayName") for c in [categories.get("primaryCategory", {}), *categories.get("additionalCategories", [])] if c.get("displayName")]
    inputs = {"name": raw.get("title", ""), "address": ", ".join(address.get("addressLines", [])),
              "phone": raw.get("phoneNumbers", {}).get("primaryPhone", ""),
              "business_hours": str(raw.get("regularHours", "")), "categories": names,
              "listings_consistent": False}
    result = execute("local_seo", inputs)
    return {"source": report["source"], "analysis": result,
            "limitations": ["Consistency is unknown until other listings are checked; review action is not proof of inconsistency.",
                            "Service-area businesses may legitimately omit a public address."]}
