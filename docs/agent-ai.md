# All-agent AI interpretation

All ten individual analyses, the original workflow and the portfolio task support optional AI advice. Offline results remain deterministic. Portfolio accepts a JSON mapping from agent names to their individual input objects (see marketing_ai.examples.EXAMPLES); omitted agents are explicitly listed. It does not automatically discover data or infer attribution.

Use marketing-ai TASK INPUT.json --ai for free text or add --structured for validated JSON recommendations. Invalid model JSON fails explicitly. The structure is validated, not the truth of the model's claims. No external action or budget change is executed. The REST and MCP interfaces remain offline; the dashboard and CLI require opt-in for model requests. Live model calls are not verified by mocked tests.

## Channel-specific diagnostic inputs

Google Ads optionally accepts search_terms rows with term, spend, conversions. Meta Ads optionally accepts reach and creative_rows (name plus standard campaign metrics). Analytics optionally accepts previous with the same four totals. Omitting these fields preserves the original outputs. These are descriptive comparisons, not automatic optimization or causal inference.

Optional SEO technical=true adds static canonical, robots, viewport, link and JSON-LD presence checks. Content accepts keywords and weeks (1–12) for a draft calendar. Email accepts sent and bounced. Social accepts posts with name, reach and engagements. Strategy accepts weights keyed by channels. All are supplied-data analyses, not live measurement or forecasting.
