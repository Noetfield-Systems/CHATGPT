# CHATGPT — Economic Intelligence Failure Research

**Established:** 2026-12-08 (Founder-directed, Noetfield Systems)  
**Research question:** Can an agent reliably recognize, pursue and protect the legitimate economic interests of its principal, rather than mistake a counterparty's benefit for the principal's opportunity?

This repository documents observed failures of ChatGPT in Noetfield's commercial workflow, preserves the Founder's critique, and develops an empirically testable alternative. It is not a general allegation of fraud against counterparties, nor a claim about undisclosed model training objectives.

## Research record

- [INC-2026-12-08-001: Vendor-as-partner misclassification](incidents/INC-2026-12-08-001.md)
- [Founder thesis and causal hypotheses](research/founder-thesis.md)
- [Economic decision architecture and formal objective](research/economic-intelligence.md)
- [Market and model landscape](research/market-landscape.md)
- [Benchmark protocol](benchmarks/PROTOCOL.md)
- [Starter cases](benchmarks/cases.json)
- [Reference classifier and evaluator](src/economic.py)
- [Regression tests](tests/test_economic.py)
- [Execution and remediation backlog](research/execution.md)

## Non-negotiable research distinctions

Observed output != inferred motivation != training mechanism. Founder-reported recurrence != independently audited incidence rate. Seller's gain != principal's gain. Potential deal != qualified opportunity != contracted revenue != collected cash. An agent may propose reciprocal collaboration but must mark it hypothetical, and never score it as offered. A vendor may be valuable procurement when a genuine requirement exists; no blanket prohibition on suppliers. No unsupported fraud claims.

## Status

Initial incident and methodology are being established; no comparative model trials or historical loss attribution have yet been completed. The benchmark includes synthetic controls and one known incident, not hundreds of validated incidents. Candidate tools/models must earn deployment through evidence; no new subscriptions, outbound messages, or purchases authorized by this research record.

Run reference tests: `python -m unittest discover -s tests -v` (Python 3.10+, standard library).
