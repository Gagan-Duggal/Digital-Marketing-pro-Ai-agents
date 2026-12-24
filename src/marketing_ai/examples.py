"""Synthetic input examples for every task."""
EXAMPLES = {
    "seo": {
        "html": "<title>Sample bakery</title><h1>Fresh bread</h1>"
    },
    "content": {
        "topic": "Sourdough",
        "audience": "Home bakers"
    },
    "competitor": {
        "own": {
            "delivery": False
        },
        "competitors": {
            "Sample rival": {
                "delivery": True
            }
        }
    },
    "google_ads": {
        "impressions": 1000,
        "clicks": 50,
        "spend": 100,
        "conversions": 5,
        "revenue": 300
    },
    "meta_ads": {
        "impressions": 2000,
        "clicks": 60,
        "spend": 120,
        "conversions": 6,
        "revenue": 360
    },
    "email": {
        "delivered": 100,
        "unique_opens": 40,
        "unique_clicks": 10,
        "unsubscribes": 2
    },
    "social_media": {
        "reach": 1000,
        "impressions": 1500,
        "engagements": 100,
        "followers_start": 500,
        "followers_end": 550
    },
    "analytics": {
        "sessions": 1000,
        "engaged_sessions": 600,
        "conversions": 50,
        "revenue": 500
    },
    "local_seo": {
        "name": "Sample bakery",
        "address": "Example street",
        "phone": "",
        "business_hours": "9–5",
        "categories": [
            "Bakery"
        ],
        "listings_consistent": False
    },
    "strategy": {
        "goal": "Increase orders",
        "audience": "Local shoppers",
        "budget": 1000,
        "channels": [
            "Search",
            "Email"
        ]
    },
    "workflow": {
        "html": "<h1>Sample bakery</h1>",
        "topic": "Bread",
        "audience": "Home bakers",
        "own": {
            "delivery": False
        },
        "competitors": {
            "Sample rival": {
                "delivery": True
            }
        }
    }
}

EXAMPLES["portfolio"] = {k: v for k, v in EXAMPLES.items() if k != "workflow"}
