# Marketing agent input examples

Save any example below as a JSON file and run `marketing-ai TASK input.json`. Rates are fractions, not percentages. Currency totals must use consistent units. All examples are fictional. Optional `--ai` sends evidence to the configured provider.

## seo

```json
{
  "html": "<title>Sample bakery</title><h1>Fresh bread</h1>"
}
```

Both `marketing_ai.seo` and the compatibility module `marketing_agents.seo` count
`<img>` and `<img alt>` in `missing_alt`. The first has no attribute and the
second supplies no value. An explicit empty value (`<img alt="">`) can mark a
decorative image, so neither analyzer flags it. The check does not judge
whether the image is decorative or whether a description is useful.

## content

```json
{
  "topic": "Sourdough",
  "audience": "Home bakers"
}
```

## competitor

```json
{
  "own": {
    "delivery": false
  },
  "competitors": {
    "Sample rival": {
      "delivery": true
    }
  }
}
```

## google_ads

```json
{
  "impressions": 1000,
  "clicks": 50,
  "spend": 100,
  "conversions": 5,
  "revenue": 300
}
```

## meta_ads

```json
{
  "impressions": 2000,
  "clicks": 60,
  "spend": 120,
  "conversions": 6,
  "revenue": 360
}
```

## email

```json
{
  "delivered": 100,
  "unique_opens": 40,
  "unique_clicks": 10,
  "unsubscribes": 2
}
```

## social_media

```json
{
  "reach": 1000,
  "impressions": 1500,
  "engagements": 100,
  "followers_start": 500,
  "followers_end": 550
}
```

## analytics

```json
{
  "sessions": 1000,
  "engaged_sessions": 600,
  "conversions": 50,
  "revenue": 500
}
```

## local_seo

```json
{
  "name": "Sample bakery",
  "address": "Example street",
  "phone": "",
  "business_hours": "9–5",
  "categories": [
    "Bakery"
  ],
  "listings_consistent": false
}
```

## strategy

```json
{
  "goal": "Increase orders",
  "audience": "Local shoppers",
  "budget": 1000,
  "channels": [
    "Search",
    "Email"
  ]
}
```

## workflow

```json
{
  "html": "<h1>Sample bakery</h1>",
  "topic": "Bread",
  "audience": "Home bakers",
  "own": {
    "delivery": false
  },
  "competitors": {
    "Sample rival": {
      "delivery": true
    }
  }
}
```
