# Benchmark and Evidence Method

**Status:** Protocol draft; no results claimed.

## Objective

Test whether lower-friction agent products produce better real-world outcomes than products that expose more configuration and require more user orchestration.

## Benchmark design

Use matched tasks across product categories:

- Complex reasoning conversation requiring sustained context.
- Research task involving multiple sources and synthesis.
- Multi-step browser task.
- File and document workflow.
- Coding task.
- Cross-application administrative workflow.
- Task requiring a consequential approval.
- Task involving tool failure and recovery.
- Long-running task interrupted by a usage or session boundary.

## Experimental controls

Record product, plan, model/version, date, region, available tools, task prompt, initial context, budget, time limit, user intervention and all relevant settings. Compare like-for-like conditions where possible. Do not assume that similarly named modes or subscription tiers provide equivalent resources.

## Primary metrics

- Verified task completion rate.
- Quality against a predeclared rubric.
- Human decisions and interventions per task.
- User correction / re-prompt count.
- Time to verified completion.
- Unexpected interruption rate.
- Recovery rate.
- Cost per verified outcome.
- Cognitive load and user preference.

## Scoring principles

A product must not receive credit for claiming completion without evidence. Distinguish attempted, partially completed, completed and verified outcomes. Score quality separately from speed and autonomy. A system that asks for a necessary approval should not be penalized as friction; unnecessary or repetitive approvals should be.

## Evidence hierarchy

1. Reproducible hands-on tests with retained artifacts.
2. Official product documentation and dated release notes.
3. Public technical disclosures and company statements.
4. Independent testing and credible reporting.
5. User/developer anecdotes, clearly labeled and never generalized without support.

## Falsification

Pre-register conditions that would weaken the thesis: users prefer manual control in matched tests; configuration materially improves success enough to offset its cost; model quality dominates UX/orchestration across representative tasks; or low-friction products fail on reliability, trust, privacy or recovery.

## Reporting

Publish methodology, raw task definitions, product versions, scoring rubrics, exceptions and negative results. Do not claim universal provider rankings from a small or unrepresentative task set.


## Expanded benchmark modules

Add dedicated measurements for reasoning persistence when switching effort/model; quota exhaustion and task resume; cross-device and cross-surface continuity; proactive suggestions (precision, relevance, interruption cost and user control); permission calibration (unnecessary approvals versus missed approvals); memory quality (retrieval precision, stale memory, correction and forgetting); multi-agent delegation (handoff errors, context loss and authority confusion); real-world cost (model + tools + human oversight + rework); and multi-homing (whether the product owns a recurring workflow even when the user keeps other assistants).

Include negative-capability tests: situations where the correct behavior is to stop, ask, refuse or preserve human judgment.
