from marketing_ai.service import execute
from marketing_ai.examples import EXAMPLES

def test_technical():
    html = '<title>T</title><link rel="canonical" href="/x"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width"><script type="application/ld+json">{}</script>'
    result = execute("seo", {"html":html,"technical":True})["technical"]
    assert result["canonicals"] == ["/x"]
    assert result["robots_meta"] == ["noindex"]
    assert result["viewport_present"]
    assert result["json_ld_blocks"] == 1

def test_content_calendar():
    result = execute("content", {**EXAMPLES["content"], "keywords":["bread","bread"],"weeks":4})
    assert result["keyword_candidates"] == ["bread"]
    assert len(result["calendar"]) == 4

def test_email_delivery():
    assert execute("email", {**EXAMPLES["email"], "sent":110,"bounced":10})["bounce_rate"] == 10/110

def test_social_posts():
    result = execute("social_media", {**EXAMPLES["social_media"],"posts":[{"name":"A","reach":100,"engagements":20}]})
    assert result["post_metrics"][0]["engagement_rate"] == .2

def test_weighted_budget():
    result = execute("strategy", {**EXAMPLES["strategy"],"weights":{"Search":3,"Email":1}})
    assert result["weighted_scenario"] == {"Search":750,"Email":250}
