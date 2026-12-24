# Read-only Google integrations (development preview)

Use short-lived OAuth access tokens in environment variables, never command arguments or committed files. The operator is responsible for obtaining and refreshing tokens and granting access to the correct property. GA4 uses analytics.readonly; Search Console uses webmasters.readonly; Business Profile requires business.manage (the toolkit only issues GET for business information). No OAuth browser flow or refresh implementation is provided.

Examples (synthetic IDs):
```sh
marketing-connect --consent ga4 123456 2026-01-01 2026-01-31
marketing-connect --consent search-console sc-domain:example.com 2026-01-01 2026-01-31
marketing-connect --consent business-profile 123 456
```

Reports contain raw evidence. Add --analyze before the source name to include GA4 analytics, Search Console query/page opportunities, or Business Profile completeness checks. Normalization is bounded and does not establish live accuracy. Search Console returns at most 250 rows; GA4 returns daily rows up to 3660; no pagination. Business Profile reads location details only. Account association, rankings, reviews, advertising account data and live credentials are not verified. Mocked request tests are not live verification. Do not expose these tools on a public unauthenticated service.
