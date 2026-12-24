import pytest
from marketing_ai.service import execute
from marketing_ai.examples import EXAMPLES
from marketing_ai.normalization import ga4_analysis, search_analysis, business_analysis

def test_search_terms():
    result = execute("google_ads", {**EXAMPLES["google_ads"], "search_terms": [{"term":"unrelated", "spend":10, "conversions":0}]})
    assert result["search_term_review"][0]["spend"] == 10

def test_social_creative():
    data = EXAMPLES["meta_ads"]
    result = execute("meta_ads", {**data, "reach":1000, "creative_rows":[{"name":"A", **data}]})
    assert result["frequency"] == 2
    assert result["creative_metrics"][0]["roas"] == 3

def test_period():
    data = EXAMPLES["analytics"]
    assert execute("analytics", {**data, "previous":data})["period_change"]["sessions"] == 0

def test_ga4_normalization():
    report = {"source":"GA4", "report":{"metricHeaders":[{"name":k} for k in ("sessions","engagedSessions","keyEvents","totalRevenue")],
      "rows":[{"dimensionValues":[{"value":"20260101"}], "metricValues":[{"value":v} for v in ("10","5","2","100")]}], "rowCount":1}}
    assert ga4_analysis(report)["analysis"]["revenue_per_session"] == 10
    report["report"]["rowCount"] = 2
    with pytest.raises(ValueError):
        ga4_analysis(report)

def test_search_normalization():
    result = search_analysis({"source":"GSC","report":{"rows":[{"keys":["query","page"],"clicks":1,"impressions":200,"position":8}]}})
    assert result["opportunities"][0]["ctr"] == .005

def test_business_normalization():
    result = business_analysis({"source":"GBP","report":{"title":"Shop"}})
    assert "phone" in result["analysis"]["missing_fields"]
