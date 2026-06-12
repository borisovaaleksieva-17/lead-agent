# Lead Gen Agent

An AI-powered lead generation assistant for publisher ad monetization. The agent uses [Google ADK](https://google.github.io/adk-docs/) with Gemini to research domains, evaluate compliance, analyze ad stacks, and draft outreach — all through a conversational interface.

## What it does

Given a publisher domain (or sales question), the agent can:

- Enrich lead profiles with traffic, category, and engagement data
- Screen sites for quality and compliance risks
- Inspect ads.txt, Prebid.js, and programmatic setup
- Compare positioning against common monetization platforms
- Draft concise, data-driven sales emails
- Search the web or a local knowledge base for supporting context

The agent orchestrates multiple specialized tools and sub-agents. Results are cached in an in-memory session store so follow-up questions can reuse earlier lookups.

## Architecture

```
User
  └── Lead Gen Agent (Gemini + ADK)
        ├── Data enrichment tools (Similarweb, Sincera, optional BigQuery)
        ├── Quality & compliance tools (Deepsee, SSP rules)
        ├── Technical analysis tools (ads.txt, Prebid.js, sellers.json)
        ├── Research & knowledge tools (Google Search, local KB, optional Vertex RAG)
        └── Sub-agents
              ├── Email writer
              └── Contact research
```

## Tools

### Traffic and firmographics

**`get_similarweb_lead_enrichment_data`**
Fetches traffic, rankings, category, geography, and engagement metrics for a domain via the Similarweb Lead Enrichment API. Supports global or country-specific views.

### Ad stack and programmatic analysis

**`get_sincera_publisher_profile`**
Returns a technical ad stack profile for a domain from the Sincera API — ad server, SSPs, programmatic partners, refresh behavior, and related metrics.

**`find_prebid_version_tool`**
Uses headless Chrome to load a site and detect the Prebid.js version from browser console output.

**`analyze_ads_txt`**
Fetches and parses a domain’s `ads.txt` file. Reports whether the file exists, the declared `managerdomain`, reseller count, and a sample of reseller domains.

**`my_sellers_json_tool`**
Fetches and returns the raw contents of a `sellers.json` URL for manual inspection.

### Quality and compliance

**`check_high_risk_signals`**
Screens a domain for high-risk monetization signals via Deepsee (e.g. high ad density, piracy, poor UX, malware risk, MFA patterns).

**`check_templated_content_signals`**
Runs a deeper Deepsee content-quality analysis (authorship, AI-generated content indicators, low-quality text rates, and related signals).

**`get_ssp_restrictions`**
Returns configured SSP eligibility rules: minimum traffic thresholds, geo requirements, and content category restrictions. Used to build compliance summaries.

**`jounce_data`**
Optional BigQuery lookup against a configured enrichment table. Returns primary seller, media risk, and supply chain risk fields when `JOUNCE_BQ_PROJECT` and `JOUNCE_BQ_TABLE` are set.

### Competitive positioning

**`get_competitive_intelligence`**
Looks up approved positioning notes for a named monetization competitor. Returns generic weaknesses and suggested talking points from a configurable template in `config.py`.

### Knowledge and search

**`internal_data_tool`**
Keyword search over a local text knowledge base (`sample_knowledge.txt`). Useful for product positioning notes and outreach guidance.

**`knowledge_base_search`**
Semantic search against an optional Vertex AI RAG corpus when `RAG_CORPUS` is configured.

**`google_search_grounding`**
Sub-agent backed by Google Search grounding for questions that need fresh public web information.

### Sub-agents

**`email_writer_agent`**
Specialist sub-agent for drafting short, data-driven sales outreach emails. Uses enrichment, competitive intel, search, and the local knowledge base.

**`research_sub_agent`**
Specialist sub-agent for building structured contact profiles (location, education, prior roles, online presence, interests) from web search.

## Prerequisites

- Python 3.9+
- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install-sdk) (for Vertex AI and optional GCP integrations)
- Chrome / Selenium support (for the Prebid version tool)
- API keys for third-party services you plan to enable

## Setup

1. **Create a virtual environment**

```bash
cd src/lead-gen-agent
python3 -m venv .venv
source .venv/bin/activate
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

3. **Configure environment variables**

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

| Variable | Required | Description |
|---|---|---|
| `GOOGLE_GENAI_USE_VERTEXAI` | Yes | Set to `1` to use Vertex AI |
| `GOOGLE_CLOUD_PROJECT` | Yes | Your GCP project ID |
| `GOOGLE_CLOUD_LOCATION` | Yes | GCP region (e.g. `us-central1`) |
| `SIMILARWEB_API_KEY` | For traffic tool | Similarweb API key |
| `DEEPSEE_API_KEY` | For risk tools | Deepsee API key |
| `SINCERA_API_KEY` | For ad stack tool | Sincera API key |
| `RAG_CORPUS` | Optional | Vertex AI RAG corpus resource ID |
| `JOUNCE_BQ_PROJECT` | Optional | BigQuery project for enrichment |
| `JOUNCE_BQ_TABLE` | Optional | BigQuery table (`project.dataset.table`) |

4. **Authenticate with Google Cloud**

```bash
gcloud auth application-default login
```

## Running locally

From the repository root:

```bash
adk web ./src/lead-gen-agent
```

Open the URL printed in the terminal. Press `Ctrl+C` to stop the server.

Alternatively, run the FastAPI app directly:

```bash
cd src/lead-gen-agent
python main.py
```

## Example prompts

- "Give me traffic info for example.com"
- "What are the top 5 countries by traffic for example.com?"
- "Run high-risk and templated content checks for example.com"
- "Analyze the ads.txt for example.com"
- "What Prebid version is example.com running?"
- "Generate a compliance report for example.com"
- "Draft a short outreach email for example.com"
- "Research Jane Doe at Example Media"

## Project layout

```
.
├── src/
│   ├── Dockerfile
│   └── lead-gen-agent/
│       ├── agent/              # Agent definition, prompts, config, tools
│       ├── sample_knowledge.txt  # Local knowledge base (replace with your own)
│       ├── main.py             # FastAPI entrypoint
│       └── requirements.txt
├── tooling/infra/terraform/    # Optional Cloud Run deployment templates
└── .github/workflows/          # Optional CI/CD templates
```

## Customization

- **`agent/config.py`** — SSP rules, competitive positioning templates, API constants
- **`agent/prompts.py`** — Main agent instructions and tool guidance
- **`sample_knowledge.txt`** — Local knowledge snippets for the internal data tool
- **`agent/tools/email_agent.py`** — Email sub-agent playbook and tone

Replace placeholder messaging with your own approved content before using in production outreach.

## Deployment

Terraform and GitHub Actions configs under `tooling/` and `.github/` are templates. Update project IDs, container registry paths, domains, and GitHub secrets before deploying to your own infrastructure.

## Security

- Never commit `.env` files or API keys
- Rotate any credentials that were previously stored locally
- Optional integrations (BigQuery, Vertex RAG, Secret Manager) should use your own GCP resources
- Review `sample_knowledge.txt` and competitive templates before making the repository public

## License

Add your license here.
