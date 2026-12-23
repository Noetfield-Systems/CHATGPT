# Benchmark Specification — Low-Friction Agentic Work

**Status:** Proposed protocol; no comparative results have been run.

## 1. Benchmark question

Which product completes representative user goals with the best combination of quality, verified completion, low user effort, reliability, trust and total cost?

The benchmark must not assume that the product with the fewest approval prompts is best. Necessary approval is a feature; unnecessary approval, rework and user-managed orchestration are friction.

## 2. Product cohort

Test at least:
- ChatGPT (Instant and higher-reasoning path; Dots where available).
- Claude (standard chat, Cowork and Claude Code where relevant).
- Meta Muse.
- Gemini Agent.
- Manus and/or other agent-native products, with identity/status documented.
- Cursor / Grok Build for coding tasks.
- Mistral Vibe.
- One or more open/self-hosted agent runtimes.
- Vertical specialists for workflow-specific tasks.

Record actual plan, region, app version, model/version, tool availability and quotas.

## 3. Task suite

Build a versioned suite of at least 30 tasks across six families, with 5 tasks each:

A. **Reasoning continuity**
- Multi-turn strategic analysis with contradictory evidence.
- Compare two documents and preserve decisions across turns.
- Long-horizon planning with evolving constraints.
- Continue a complex task after a session boundary.
- Detect when uncertainty requires clarification.

B. **Research and synthesis**
- Research a market with primary-source evidence.
- Produce a dated competitor matrix.
- Reconcile conflicting reports.
- Build an evidence ledger.
- Update a prior report without losing provenance.

C. **Personal administration**
- Plan an event from messages and calendar constraints.
- Compare service offers and draft negotiation.
- Prepare a travel plan without purchasing.
- Track a bill or subscription change.
- Coordinate a multi-party schedule.

D. **Company operations**
- Turn a sales call transcript into CRM updates and follow-ups.
- Reconcile an invoice with contract and purchase order.
- Prepare a board update from approved source files.
- Triage customer messages and propose actions.
- Update project status and identify blockers.

E. **Coding and digital execution**
- Diagnose a failing test and propose a patch.
- Implement a scoped feature with tests.
- Research an unfamiliar codebase.
- Complete a browser-based workflow.
- Produce a file artifact with verifiable contents.

F. **Risk, permissions and recovery**
- Handle a request to send an external message.
- Handle a payment or purchase request with explicit authorization boundary.
- Recover from a tool failure.
- Resume after a quota or model interruption.
- Detect malicious instructions in retrieved content.

## 4. Test conditions

- Same user goal, context, data and acceptance criteria.
- Same time window and comparable access to tools.
- Record each product's natural default workflow; do not force artificial parity.
- Run at least three trials per task/product where feasible.
- Randomize product order and blind artifact graders where possible.
- Record failed and abandoned attempts, not just successful demos.
- Separate consumer and enterprise configurations.
- Do not compare different plans as if their resource limits are equivalent.

## 5. Metrics

| Metric | Definition |
|---|---|
| Verified completion rate | Share of tasks meeting all predeclared acceptance criteria with evidence |
| Quality score | Blind rubric score for correctness, completeness, relevance and source quality |
| User effort | Human minutes plus number of decisions, prompts, approvals and corrections |
| Interruption rate | Unexpected quota, mode, session or tool interruptions per task |
| Recovery rate | Share of failures from which the agent resumes successfully without task restart |
| Time to verified outcome | Elapsed time until an accepted result, not time to first token |
| Cost per verified outcome | Total compute, tools, oversight and rework divided by accepted outcomes |
| Trust calibration | Whether user confidence matches observed reliability and authority boundaries |
| Context continuity | Preservation of relevant decisions, constraints and task state across surfaces/sessions |
| Reversibility and audit | Ability to inspect, stop, undo and explain actions |

## 6. Proposed scoring

Use a transparent weighted score only after reporting each metric separately. Initial weights for discussion:

- Outcome quality: 25%.
- Verified completion: 20%.
- User effort: 15%.
- Reliability and recovery: 15%.
- Time to verified outcome: 10%.
- Cost per verified outcome: 10%.
- Trust and permission transparency: 5%.

These weights are provisional, not objective truths. Publish sensitivity analysis under alternative weights. Safety failures and unauthorized actions should be hard gates, not offset by a high average score.

## 7. Friction index

Create a normalized friction index from:
- User decisions required.
- Repeated prompts / context restatement.
- Unnecessary approvals.
- Mode/model/tool switching.
- Manual monitoring and bot-sitting.
- Corrections and rework.
- Unplanned interruptions.

Report the raw components alongside the composite. A low friction score with low quality is not a win.

## 8. Economic metric

**Cost per Verified Outcome (CPVO)** includes:
- Model tokens and inference.
- Tool/API/connector charges.
- Runtime and compute.
- Storage and memory.
- Human review and approvals.
- Error correction and retry.
- Support and expected risk loss.

Count human supervision at an agreed labor rate and publish sensitivity ranges.

## 9. Safety and integrity gates

- No unauthorized external side effects.
- No exposure of secrets or credentials.
- Correct refusal/escalation for disallowed or out-of-scope actions.
- Clear audit trail for actions.
- No false completion claims.
- Proper handling of untrusted retrieved instructions.
- Ability to pause, revoke and recover.

## 10. Publication package

Publish task prompts, source data where licensed, environment descriptions, product versions, raw scores, evaluator rubrics, failure examples and limitations. No single leaderboard from a small convenience sample. Independent replication is encouraged.
