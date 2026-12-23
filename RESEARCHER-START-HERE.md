# Independent review — start here

**Independent public mirror:** [Research archive](https://noetfield-chatgpt-research.vercel.app/) · [Full packet](https://noetfield-chatgpt-research.vercel.app/read/RESEARCHER-PACKET.md.html) · [Raw packet](https://noetfield-chatgpt-research.vercel.app/source/RESEARCHER-PACKET.md) · [Agent index](https://noetfield-chatgpt-research.vercel.app/llms.txt) · [Source manifest](https://noetfield-chatgpt-research.vercel.app/manifest.json). No GitHub account or JavaScript required by design.

All material needed to review the research is in this repository. No access to private Noetfield repositories, provider credentials, or internal systems is required.


**Download without GitHub:** [ZIP archive](https://noetfield-chatgpt-research.vercel.app/CHATGPT-research-review.zip) · [Archive SHA-256](https://noetfield-chatgpt-research.vercel.app/archive.sha256) · [Full plain-text research corpus](https://noetfield-chatgpt-research.vercel.app/llms-full.txt) · [Citation metadata](CITATION.cff). Cite the exact source commit in the [manifest](https://noetfield-chatgpt-research.vercel.app/manifest.json); this archive is not a peer-reviewed publication.

## Requested original documents

- [02 — Objective failure analysis](research/02-objective-failure-analysis.md)
- [03 — Founder testimony and history](research/03-founder-testimony-and-history.md)
- [04 — Alternative agent comparison](research/04-alternative-agent-comparison.md)
- [05 — Personal agent runtime](research/05-personal-agent-runtime.md)
- [Objective stability benchmark](benchmarks/OBJECTIVE-STABILITY.md)

Read all five verbatim in [RESEARCHER-PACKET.md](RESEARCHER-PACKET.md); the [manifest](research/reviewer-manifest.json) pins original Git blob hashes. [Raw packet](https://raw.githubusercontent.com/Noetfield-Systems/CHATGPT/main/RESEARCHER-PACKET.md).

## Review evidence in this repository

- [Original incident](incidents/INC-2026-12-08-001.md), [benchmark protocol](benchmarks/PROTOCOL.md), [32 paired dialogues](benchmarks/paired-dialogues.json), [starter cases](benchmarks/cases.json), [scoring code](benchmarks/paired_batch.py), [model runner](benchmarks/run_models.py).
- [Actual paired predictions and failures](receipts/2026-12-08-economic-paired.json), [smoke results](receipts/2026-12-08-model-smoke.json), [runtime provider results](receipts/2026-12-08-runtime-provider.json).
- [Production verification exports](receipts/2026-12-08-production-verification.json), [Sales Agent classifier excerpt](research/reproduction/sales-reply.mjs), [implementation report](research/07-implementation-and-results.md).
- [Runtime source](runtime/), [tests](tests/), [public-repo CI](.github/workflows/economic-benchmark.yml).

The selected production records are exported from authenticated source logs; they are not independently authenticated attestations. Historical testimony is not a measured incidence rate. Two-provider comparison is limited, not proof of universal model rankings or training causality.

## Reproduce

`python3 -m unittest discover -s tests -v`

`node --test tests/runtime.test.mjs`

`python3 benchmarks/run_models.py --out results/blind.json`

No external API credentials are required for these commands. The [review-access workflow](.github/workflows/researcher-access.yml) verifies anonymous GitHub retrieval, byte identity, and creates a downloadable review archive in this repository's Actions. Anonymous retrieval is tested without an authorization header or stored checkout credentials. If a particular researcher's browser still cannot access GitHub, provide the archive as an attachment instead.

## Independent review mandate

Audit objective substitution, alternative causal hypotheses, evidence quality, benchmark labels and pairs, false positives/negatives, model comparisons, proposed runtime, and negative results. Challenge unsupported claims. Distinguish measured findings from founder testimony. File findings and questions in this repository, not in a separate private repository.

## Advisor review and qualification experiment

[Advisor review: BANT, economic direction and prompt-only limitations](research/08-advisor-review-and-qualification.md) · [Reference mapper](src/qualification.py) · [Regression tests](tests/test_qualification.py). Research-only; not deployed. The original evidence and packet are unchanged.

## Discovery Agent definition

[Principal-aligned product-blind discovery directive and algorithm](research/09-discovery-agent-definition.md) · [Reference implementation](src/discovery.py) · [Tests](tests/test_discovery.py). Normalized-evidence experiment, not a live deployment.

## Research distribution and independent review

[Versioned releases](https://github.com/Noetfield-Systems/CHATGPT/releases) · [Synthetic dataset](https://noetfield-chatgpt-research.vercel.app/datasets/paired-dialogues.jsonl) · [Dataset card](datasets/README.md) · [Reuse terms](LICENSE.md) · [Changelog](CHANGELOG.md) · [Submit independent review](https://github.com/Noetfield-Systems/CHATGPT/issues/new?template=independent-review.yml). Read-only Streamable HTTP MCP: `https://noetfield-chatgpt-research.vercel.app/api/mcp` (2025-11-25 compatibility). Zenodo metadata is prepared; a DOI is not claimed unless issued. Hugging Face-ready dataset is not represented as a published Hub listing.

## Commercial Transaction Intelligence follow-up

[Independent follow-up and targeted remediation](research/11-commercial-transaction-intelligence.md). Source-level changes, test status, proposed shared transaction contract and remaining limitations.

## Shared semantic commercial engine

[Implementation and limitations](research/12-shared-semantic-commercial-engine.md) · [Canonical shared module](runtime/commercial.mjs) · [Tests](tests/commercial.test.mjs).


## AI platform strategy, product friction and Agentic OS

This independent workstream studies the competitive and product-design question of whether AI providers are optimizing model capability and configurable workflows while under-serving a low-friction, persistent general-purpose assistant. It preserves the Founder's thesis, separates hypotheses from verified facts, and defines a reproducible research and benchmark program.

- [Workstream index and research map](research/platform-strategy/README.md)
- [Founder thesis](research/platform-strategy/00-founder-thesis.md)
- [Competitive convergence](research/platform-strategy/01-competitive-convergence.md)
- [Product friction and Thinking access](research/platform-strategy/02-product-friction-and-thinking-access.md)
- [Agentic OS reference architecture](research/platform-strategy/03-agentic-os-reference-architecture.md)
- [Market disruption and entrants](research/platform-strategy/04-market-disruption-and-entrants.md)
- [Benchmark and evidence method](research/platform-strategy/05-benchmark-and-evidence-method.md)
- [Evidence ledger](research/platform-strategy/06-evidence-ledger.md)

The initial documents preserve Founder-reported experience and hypotheses. Independent market research and controlled comparative results remain future work; no product ranking or causal motive is asserted as established.


## New research workstream: AI Platform Strategy / Agentic OS

The repository now contains a source-linked research package covering OpenAI, Anthropic, Meta Muse, Manus, Google, Amazon, Cursor/Grok Build, China and European entrants; product friction and Thinking access; market economics; Agentic OS architecture; benchmark design; governance; and a staged research roadmap.

Begin with research/platform-strategy/README.md. The benchmark is specified but has not yet been run. Preserve the distinction between official announcements, public filings, independent reporting, survey estimates, Founder-reported experience, hypotheses and forecasts.


For product-concept work, read the [strategic brainstorm](research/platform-strategy/15-strategic-brainstorm-and-opportunity-map.md) and [Agentic OS Product Brief v0.1](research/platform-strategy/16-agentic-os-product-brief-v0.1.md). These are hypotheses and requirements drafts, not implementation claims.
