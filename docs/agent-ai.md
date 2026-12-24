# All-agent AI interpretation

All ten individual analyses, the original workflow and the portfolio task support optional AI advice. Offline results remain deterministic. Portfolio accepts a JSON mapping from agent names to their individual input objects (see marketing_ai.examples.EXAMPLES); omitted agents are explicitly listed. It does not automatically discover data or infer attribution.

Use marketing-ai TASK INPUT.json --ai for free text or add --structured for validated JSON recommendations. Invalid model JSON fails explicitly. The structure is validated, not the truth of the model's claims. No external action or budget change is executed. The REST and MCP interfaces remain offline; the dashboard and CLI require opt-in for model requests. Live model calls are not verified by mocked tests.
