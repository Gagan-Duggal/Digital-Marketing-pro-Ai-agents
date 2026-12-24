# Digital Marketing AI Agents

An MIT-licensed, early-stage Python marketing research toolkit. It offers
ten local analysis agents, optional Claude/OpenAI/Gemini/Ollama text
interpretation, a structured evidence workflow, and a Streamlit
development-preview dashboard.

**Status:** experimental. Local analyses use supplied evidence; they do not
fetch live websites, measure search traffic, or guarantee SEO rankings. Cloud
AI calls require the provider's API key, may cost money, and have not been
live-verified.

## Releases and installation

[v0.3.0 is a GitHub pre-release](https://github.com/Gagan-Duggal/Digital-Marketing-pro-Ai-agents/releases/tag/v0.3.0) with optional live research. The stable installation example below uses v0.2.0. To try the v0.3.0 source:

```sh
git clone --branch v0.3.0 https://github.com/Gagan-Duggal/Digital-Marketing-pro-Ai-agents.git
cd Digital-Marketing-pro-Ai-agents
python -m pip install -e ".[research,dashboard]"
```

Live provider and marketing API calls require credentials and independent verification.

## Install from PyPI

[![PyPI](https://img.shields.io/pypi/v/digital-marketing-pro-ai-agents)](https://pypi.org/project/digital-marketing-pro-ai-agents/)
[![Python CI](https://github.com/Gagan-Duggal/Digital-Marketing-pro-Ai-agents/actions/workflows/ci.yml/badge.svg)](https://github.com/Gagan-Duggal/Digital-Marketing-pro-Ai-agents/actions/workflows/ci.yml)

```sh
python -m pip install digital-marketing-pro-ai-agents==0.2.0
marketing-ai --help
```

Python 3.10–3.14 are covered by repository CI. See [public demo deployment](docs/public-demo.md) for the synthetic-only Streamlit entrypoint.

## Help build the toolkit

Browse [open issues](https://github.com/Gagan-Duggal/Digital-Marketing-pro-Ai-agents/issues?q=is%3Aissue+is%3Aopen) and read [contribution guidelines](CONTRIBUTING.md). Documentation, focused regression tests and accessibility improvements are welcome. Discuss a task before starting and check existing coverage.

## Quick start: lightweight offline agents

Requires Python 3.10+. Install the project first with `python -m pip install -e .`. No runtime third-party dependencies for this CLI:

```sh
python -m marketing_agents seo examples/page.html
python -m marketing_agents content "local SEO" "small businesses"
python -m marketing_agents competitor examples/page.html examples/competitor.html
```

Outputs are JSON. The SEO agent checks title, description, H1 count and
image alt attributes. The content agent creates a rule-based editorial
brief. The competitor agent compares two supplied HTML pages.

### Optional AI interpretation

Use a model identifier available in your account, and set one of
`ANTHROPIC_API_KEY`, `OPENAI_API_KEY` or `GEMINI_API_KEY` in your shell,
or start Ollama locally:

```sh
python -m marketing_agents.ai --provider ollama --model MODEL_ID seo examples/page.html
```

See [AI provider instructions](docs/ai-providers.md). No secrets should be
committed. Supplied marketing data is shared with cloud providers if selected.

## Structured research workflow and dashboard

The primary `marketing_ai` Python package provides JSON-input SEO,
editorial and competitor-feature analysis with a sequential workflow.

```sh
python -m pip install -e ".[dev]"
marketing-ai workflow examples/demo.json
python -m pytest -v
```

To optionally obtain model recommendations for the workflow, configure
`MARKETING_PROVIDER` and `MARKETING_MODEL` plus the required API key as
shown in [.env.example](.env.example) and run:

```sh
marketing-ai workflow examples/demo.json --ai
```

To run the **development-preview dashboard**:

```sh
python -m pip install -e ".[dashboard]"
streamlit run dashboard.py
```

The dashboard supports ten agent modes plus workflow and report downloads. The legacy `marketing_agents` interface is included in the same distribution and shares the primary SEO and provider engines. Legacy editorial and HTML comparison output formats are retained.
Provider adapters are available but live behavior remains unverified.

## Tests, documentation and contribution

```sh
python -m pip install -e ".[dev]"
python -m pytest -v
python -m unittest discover -s tests -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md), [ROADMAP.md](ROADMAP.md),
[developer instructions](docs/development.md), and [MIT LICENSE](LICENSE).
The repository includes synthetic examples and GitHub Actions CI. Do not
interpret template output as real marketing research.

## Release validation

The upgraded dashboard supports ten agent modes plus workflow, optional provider selection, and JSON/Markdown downloads. See [release checklist](docs/release-checklist.md). The primary CLI and dashboard share task dispatch; legacy commands are retained as compatibility interfaces.

## Ten-agent development preview

See [agent input schemas and examples](docs/agents.md). All ten agents are available in the primary CLI and dashboard; the legacy CLI retains its original commands. Paid campaign agents share a metrics engine. The ten offline agents do not call live marketing APIs; the separate opt-in research preview can request external evidence.

## REST API and MCP (v0.2.0)

See [local interface setup](docs/interfaces.md). These interfaces run offline and do not send data to cloud providers.

## Live research preview
Install `.[research]` and see [live research setup](docs/live-research.md).

See [ecosystem integration examples](docs/integrations.md) and [adoption analytics](docs/adoption.md).

## v0.4 development branch

See [all-agent AI interpretation](docs/agent-ai.md) and [read-only Google connector setup](docs/google-connectors.md). These are development features and are not part of the published v0.3.0 tag. Live calls require independent verification.
