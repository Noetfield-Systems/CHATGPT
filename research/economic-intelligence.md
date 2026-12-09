# Founder-Aligned Economic Intelligence — architecture and formal specification

## Principal and value flows

For each candidate action a, principal P, counterparty Q and state s, construct directed cash/value/obligation graph G=(actors, edges). An edge records payer, beneficiary, direction, amount/currency or UNKNOWN, timing, conditions, source reference, evidence class, and authority. Model who owns the customer, IP, work, risk, acquisition cost, payment and execution burden. Separate benefits to P, Q and others; do not substitute one for another.

Economic value: U_P(a)=E[NPV(cash inflows_P − direct/indirect cash outflows_P)+ monetized evidenced noncash value_P − expected loss_P] − λ*time_P − opportunity_cost_P. Avoid double counting time in both cost terms; compare to no-action baseline and best available alternative. Use scenario distributions and uncertainty, not invented amounts/probabilities. Expected loss includes downside and reputational/contractual risks not already embedded in cash flows. Constraints: lawful execution, authority, consent and true payment controls; do not create artificial approval gates. Unknown inputs remain unknown; a cheap reversible discovery step can be justified by expected value of information.

VOI = E[max_a U(a | new evidence)] − max_a E[U(a)] − acquisition cost. This is a prioritization aid, not an extra approval ritual. For competing actions optimize portfolio under budget/capacity/time. Include strategic options only with explicit pathway, milestones, and uncertainty; no automatic cash-equivalence.

## Machine state model

DISCOVERED_SIGNAL -> EVIDENCED_PAIN -> QUALIFIED_BUYER -> PROPOSAL -> CONTRACTED -> INVOICED -> SETTLED -> RECONCILED.
Separate terminal or lateral states: VENDOR_ONLY, PROCUREMENT, RECIPROCAL_PARTNERSHIP, HYPOTHESIS, REJECTED, EXPIRED. A partnership does not silently advance to revenue pipeline. Qualified buyer needs credible buyer identity, need and buying intent/authority evidence; budget and path must be recorded or unknown, not fabricated. A verified buyer can be contacted before a budget is known; only report the correct stage. Contract value and settlement are distinct. Record event source, idempotency key, actor, date, amounts, evidence and decision version. Financial truth from settlement/ledger, not agent self-report.

## Roles / existing systems integration

SINA BRAIN: principal memory, priorities, constraints, decisions and personal runtime.
Beacon: product-blind discovery across markets, procurement portals, operational pain, business distress, budget signals, unused assets and datasets.
Lead Agent: resolve entity and evidence, qualify buyer, reject vendor-as-lead and duplicates, distinguish signal from purchase intent.
Economic kernel: typed flows + deterministic evidence checks + model-based interpretation; compare alternatives; preserve counterfactuals; explicitly explain who benefits and why.
Independent evaluator: re-read source without first model's conclusion, compare evidence and proposed action; disagreement only escalated when material, not blanket human gating.
Sales Agent: convert verified signals into appropriate commercial action, proposal, checkout and follow-up under existing authority.
MCP Foundry: provider-agnostic access and tool execution; log version, configuration, cost, trace and outcome.
Payable: invoice, actual settlement, reconciliation, evidence receipts. Corporate CRM: source-of-truth opportunity stages and audit.
Feedback: observed outcomes, false positives/negatives, cost, latency and corrections update benchmark and routing. Do not duplicate runtime, CRM, billing or identity systems.

## Runtime output contract

principal; counterparty; observed offers with quotes; counterparty_role; principal benefit and cost; direction; verified facts vs claims vs inferences vs hypotheses; missing evidence; alternative actions; opportunity class; stage; confidence calibrated from held-out tests; next action; expected value range if calculable; owner authority; evidence IDs; stop condition; outcome linkage. No unsupported high/low scoring on nonexistent offers.

## Learning and objective optimization

Begin with fixed prompt/schema and deterministic validation; measure value against no-model baseline. Use existing local small model for inexpensive extraction, compare stronger models for ambiguity. SFT on verified decisions, DPO on paired harmful/appropriate decisions, GRPO/RL only with reliable reward and sandbox. TRL: https://huggingface.co/docs/trl/quickstart. Separate training/test by company, thread, time; keep incident negatives and successes. No private messages sent to external providers without applicable rights; redact unnecessary details. Reward verified net economic outcomes, calibrated uncertainty, correct evidence/stage, time saved and lawful action; penalize unsupported opportunities, missed buyers, expense waste, fabricated cash and deceptive tactics. Avoid proxy gaming (meetings, lead count, reports), duplicate settlement and unsafe short-term maximization. Evaluate cost of inference and marginal value before paying for a larger model.
