"""Generate a reproducible editorial brief from supplied inputs."""


def brief(topic: str, audience: str, goal: str = "education") -> dict:
    if not all(isinstance(x, str) and x.strip() and len(x) <= 2000 for x in (topic, audience, goal)):
        raise ValueError("Topic, audience and goal are required")
    return {"topic": topic, "audience": audience, "goal": goal,
            "working_title": f"{topic}: a guide for {audience}",
            "outline": [f"Why {topic} matters to {audience}",
                        "Key concepts and practical steps",
                        "Worked example and common mistakes",
                        "Next steps and call to action"],
            "research_needed": ["Verify factual claims", "Collect audience questions",
                                "Validate search demand with real data"],
            "mode": "template"}
