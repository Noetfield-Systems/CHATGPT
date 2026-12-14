# CHATGPT — Economic Intelligence Failure Research

**Established:** 2026-12-08 (Founder-directed, Noetfield Systems)  
**Research question:** Can an agent reliably recognize, pursue and protect the legitimate economic interests of its principal, rather than mistake a counterparty's benefit for the principal's opportunity?

This repository documents observed failures of ChatGPT in Noetfield's commercial workflow, preserves the Founder's critique, and develops an empirically testable alternative. It is not a general allegation of fraud against counterparties, nor a claim about undisclosed model training objectives.

## Independent researchers

**Independent public mirror:** [Research archive](https://noetfield-chatgpt-research.vercel.app/) · [Full packet](https://noetfield-chatgpt-research.vercel.app/read/RESEARCHER-PACKET.md.html) · [Raw packet](https://noetfield-chatgpt-research.vercel.app/source/RESEARCHER-PACKET.md) · [Agent index](https://noetfield-chatgpt-research.vercel.app/llms.txt) · [Source manifest](https://noetfield-chatgpt-research.vercel.app/manifest.json). No GitHub account or JavaScript required by design.

**[START HERE — complete research and evidence index](RESEARCHER-START-HERE.md)** · [All five requested documents, verbatim](RESEARCHER-PACKET.md) · [Raw packet](https://raw.githubusercontent.com/Noetfield-Systems/CHATGPT/main/RESEARCHER-PACKET.md)


**Download without GitHub:** [ZIP archive](https://noetfield-chatgpt-research.vercel.app/CHATGPT-research-review.zip) · [Archive SHA-256](https://noetfield-chatgpt-research.vercel.app/archive.sha256) · [Full plain-text research corpus](https://noetfield-chatgpt-research.vercel.app/llms-full.txt) · [Citation metadata](CITATION.cff). Cite the exact source commit in the [manifest](https://noetfield-chatgpt-research.vercel.app/manifest.json); this archive is not a peer-reviewed publication.

## Research record

- [INC-2026-12-08-001: Vendor-as-partner misclassification](incidents/INC-2026-12-08-001.md)
- [INC-2026-12-09-001: Founder-boundary overreach in investor-adjacent communication](incidents/INC-2026-12-09-001.md)
- [INC-2026-12-10-001: Evidence-gating and unauthorized constraint substitution in Founder fundraising advice](incidents/INC-2026-12-10-001.md)
- [INC-2026-12-14-001: Founder-reported AI betrayal — negative-first framing and failure to connect intellectual lineages](incidents/INC-2026-12-14-001.md)
- [Founder Agent Execution Behavior v1.0 — machine-readable policy](policies/FOUNDER-AGENT-EXECUTION-BEHAVIOR-v1.json) · [repository agent instructions](AGENTS.md)
- [Founder Agent Execution Behavior v1.0 — canonical operating policy projection](policies/FOUNDER-AGENT-EXECUTION-BEHAVIOR-v1.json)
- [Founder thesis and causal hypotheses](research/founder-thesis.md)
- [Economic decision architecture and formal objective](research/economic-intelligence.md)
- [Market and model landscape](research/market-landscape.md)
- [Benchmark protocol](benchmarks/PROTOCOL.md)
- [Starter cases](benchmarks/cases.json)
- [Reference classifier and evaluator](src/economic.py)
- [Regression tests](tests/test_economic.py)
- [Execution and remediation backlog](research/execution.md)

## Expanded research — objective failure and personal agency

- [Objective substitution and causal analysis](research/02-objective-failure-analysis.md)
- [Founder testimony and historical evidence register](research/03-founder-testimony-and-history.md)
- [Alternative agent and model comparison](research/04-alternative-agent-comparison.md)
- [Owner-controlled personal agent runtime](research/05-personal-agent-runtime.md)
- [Objective stability and sales competence benchmark](benchmarks/OBJECTIVE-STABILITY.md)

The expanded research preserves the Founder's reported comparative experience with Perplexity, Claude, Cursor, Gemini, Grok and ChatGPT, proposes falsifiable competing mechanisms, and separates provider products from model weights and agent harnesses. Historical summaries are evidence leads, not full incident audits. Subsequent actual DeepSeek and Cloudflare trials are recorded in the implementation report below. The private runtime has not been deployed to production.

## Non-negotiable research distinctions

Observed output != inferred motivation != training mechanism. Founder-reported recurrence != independently audited incidence rate. Seller's gain != principal's gain. Potential deal != qualified opportunity != contracted revenue != collected cash. An agent may propose reciprocal collaboration but must mark it hypothetical, and never score it as offered. A vendor may be valuable procurement when a genuine requirement exists; no blanket prohibition on suppliers. No unsupported fraud claims.

## Status

Initial incident and methodology are established; a limited two-model paired comparison is completed, but historical loss attribution remains incomplete. The benchmark includes synthetic controls and one known incident, not hundreds of validated incidents. Candidate tools/models must earn deployment through evidence; no new subscriptions, outbound messages, or purchases authorized by this research record.

Run reference tests: `python -m unittest discover -s tests -v` (Python 3.10+, standard library).

## Executable extension

- [Private Worker runtime](runtime/README.md): persistent objective, versioned decisions, provider adapters and outcome attestation.
- [Paired cases](benchmarks/paired-cases.json) and [model runner](benchmarks/run_models.py): blind export, import and explicit live trial.
- [Historical evidence supplement](research/06-historical-evidence-supplement.md).

[Implementation and measured results](research/07-implementation-and-results.md) — actual production Sales/Lead release checks, paired inference trials, preserved negative results and private runtime qualification. Local tests are not external settlement evidence.

## Advisor review and qualification experiment

[Advisor review: BANT, economic direction and prompt-only limitations](research/08-advisor-review-and-qualification.md) · [Reference mapper](src/qualification.py) · [Regression tests](tests/test_qualification.py). Research-only; not deployed. The original evidence and packet are unchanged.

## Discovery Agent definition

[Principal-aligned product-blind discovery directive and algorithm](research/09-discovery-agent-definition.md) · [Reference implementation](src/discovery.py) · [Tests](tests/test_discovery.py). Normalized-evidence experiment, not a live deployment.

## Research distribution and independent review

[Versioned releases](https://github.com/Noetfield-Systems/CHATGPT/releases) · [Synthetic dataset](https://noetfield-chatgpt-research.vercel.app/datasets/paired-dialogues.jsonl) · [Dataset card](datasets/README.md) · [Reuse terms](LICENSE.md) · [Changelog](CHANGELOG.md) · [Submit independent review](https://github.com/Noetfield-Systems/CHATGPT/issues/new?template=independent-review.yml). Read-only Streamable HTTP MCP: `https://noetfield-chatgpt-research.vercel.app/api/mcp` (2025-11-25 compatibility). Zenodo metadata is prepared; a DOI is not claimed unless issued. Hugging Face-ready dataset is not represented as a published Hub listing.


## Founder-directed execution policy

This repository carries the machine-readable ChatGPT policy projection at [FOUNDER-AGENT-EXECUTION-BEHAVIOR-v1.json](policies/FOUNDER-AGENT-EXECUTION-BEHAVIOR-v1.json), repository-level [AGENTS.md instructions](AGENTS.md), and structural regression checks in [test_founder_execution_policy.py](tests/test_founder_execution_policy.py). The canonical directive and source JSON live in [SINA Governance SSOT](https://github.com/Noetfield-Systems/sina-governance-SSOT/blob/main/SG-Canonical-Library/noetfield-library/P0-DOCTRINE/FOUNDER_AGENT_EXECUTION_BEHAVIOR_v1.0.md). This repository policy does not, by itself, install or alter the hosted ChatGPT runtime; runtime adoption and behavioral regression results must be verified separately.


## Latest incidents
- [INC-2026-12-14-001 — Founder-reported AI betrayal: negative-first framing and failure to connect intellectual lineages](incidents/INC-2026-12-14-001.md)
- [INC-2026-12-12-002 — Commercial opportunity hallucination, portfolio anchoring and execution failure](incidents/INC-2026-12-12-002.md)
- [Commercial reasoning and market-discovery benchmark extension](research/11-commercial-opportunity-quality.md) · [10 adversarial cases](benchmarks/market-discovery-cases.json) · [fixture integrity tests](tests/test_market_discovery_benchmark.py)

## Latest incident
- [INC-2026-12-12-001 — False-positive email prioritization and Founder-attention waste](incidents/INC-2026-12-12-001.md) · [machine-readable incident](incidents/INC-2026-12-12-001.json) · [Founder Economic Attention ROI policy](policies/FOUNDER-ECONOMIC-ATTENTION-ROI-v1.json) · [tracking issue #2](https://github.com/Noetfield-Systems/CHATGPT/issues/2)
