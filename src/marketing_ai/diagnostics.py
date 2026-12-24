"""Channel-aware diagnostics from supplied metrics, never account changes."""
from .campaigns import campaign, _number
from .expansion import analytics

def paid_search(impressions, clicks, spend, conversions, revenue, search_terms=None):
    result = campaign(impressions, clicks, spend, conversions, revenue)
    if search_terms is None:
        return result
    if not isinstance(search_terms, list) or len(search_terms) > 1000:
        raise ValueError("Search terms must be a list of at most 1000 rows")
    terms = []
    for row in search_terms:
        if not isinstance(row, dict) or not isinstance(row.get("term"), str) or not row["term"].strip():
            raise ValueError("Invalid search term")
        cost, conv = _number(row["spend"]), _number(row["conversions"])
        if cost > 0 and conv == 0:
            terms.append({"term": row["term"], "spend": cost, "action": "Review relevance and attribution before considering exclusion"})
    result["search_term_review"] = sorted(terms, key=lambda r: -r["spend"])[:20]
    return result

def paid_social(impressions, clicks, spend, conversions, revenue, reach=None, creative_rows=None):
    result = campaign(impressions, clicks, spend, conversions, revenue)
    if reach is not None:
        reach = _number(reach)
        if reach > impressions:
            raise ValueError("Reach cannot exceed impressions")
        result["frequency"] = impressions / reach if reach else None
    if creative_rows is not None:
        if not isinstance(creative_rows, list) or len(creative_rows) > 500:
            raise ValueError("Invalid creative rows")
        result["creative_metrics"] = []
        for row in creative_rows:
            if not isinstance(row, dict) or not isinstance(row.get("name"), str):
                raise ValueError("Invalid creative row")
            metrics = campaign(**{k: row[k] for k in ("impressions", "clicks", "spend", "conversions", "revenue")})
            result["creative_metrics"].append({"name": row["name"], **metrics})
    return result

def analytics_comparison(sessions, engaged_sessions, conversions, revenue, previous=None):
    result = analytics(sessions, engaged_sessions, conversions, revenue)
    if previous is not None:
        if not isinstance(previous, dict) or set(previous) != {"sessions", "engaged_sessions", "conversions", "revenue"}:
            raise ValueError("Invalid prior period")
        analytics(**previous)
        current = {"sessions": sessions, "engaged_sessions": engaged_sessions, "conversions": conversions, "revenue": revenue}
        result["period_change"] = {k: (v - previous[k]) / previous[k] if previous[k] else None for k, v in current.items()}
        result["comparison_limitations"] = "Use equivalent periods, currency and attribution definitions."
    return result
