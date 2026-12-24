"""Optional deterministic planning and comparison helpers."""
from .content import brief
from .campaigns import email, _number, _ratio
from .expansion import social_media, strategy

def content_plan(topic, audience, goal="education", keywords=None, weeks=None):
    result = brief(topic, audience, goal)
    if keywords is not None:
        if not isinstance(keywords, list) or len(keywords) > 100 or any(not isinstance(k, str) or not k.strip() or len(k)>200 for k in keywords):
            raise ValueError("Invalid keywords")
        result["keyword_candidates"] = list(dict.fromkeys(k.strip() for k in keywords))
    if weeks is not None:
        if type(weeks) is not int or not 1 <= weeks <= 12:
            raise ValueError("Weeks must be 1–12")
        formats = ["Educational guide", "FAQ", "Worked example", "Comparison"]
        result["calendar"] = [{"week": i+1, "format": formats[i%4], "topic": topic,
                               "audience": audience, "goal": goal} for i in range(weeks)]
    return result

def email_analysis(delivered, unique_opens, unique_clicks, unsubscribes, sent=None, bounced=None):
    result = email(delivered, unique_opens, unique_clicks, unsubscribes)
    if sent is not None:
        sent = _number(sent)
        if delivered > sent:
            raise ValueError("Deliveries cannot exceed sent")
        result["delivery_rate"] = _ratio(delivered, sent)
        if bounced is not None:
            bounced = _number(bounced)
            if bounced + delivered > sent:
                raise ValueError("Bounce and delivery totals exceed sent")
            result["bounce_rate"] = _ratio(bounced, sent)
    elif bounced is not None:
        raise ValueError("Sent required for bounce rate")
    return result

def social_analysis(reach, impressions, engagements, followers_start, followers_end, posts=None):
    result = social_media(reach, impressions, engagements, followers_start, followers_end)
    if posts is not None:
        if not isinstance(posts, list) or len(posts) > 500:
            raise ValueError("Invalid post list")
        result["post_metrics"] = []
        for post in posts:
            if not isinstance(post, dict) or not isinstance(post.get("name"), str):
                raise ValueError("Invalid post")
            result["post_metrics"].append({"name": post["name"], "engagement_rate": _ratio(_number(post["engagements"]), _number(post["reach"]))})
    return result

def strategy_scenarios(goal, audience, budget, channels, weights=None):
    result = strategy(goal, audience, budget, channels)
    if weights is not None:
        names = result["illustrative_equal_allocation"]
        if not isinstance(weights, dict) or set(weights) != set(names):
            raise ValueError("Provide weights for every channel")
        weights = {k: _number(v) for k,v in weights.items()}
        total = sum(weights.values())
        if not total or not __import__("math").isfinite(total):
            raise ValueError("Invalid total weight")
        result["weighted_scenario"] = {k: budget * (v/total) for k,v in weights.items()}
        result["scenario_limitations"] = "User-supplied priorities; not a forecast or optimized allocation."
    return result
