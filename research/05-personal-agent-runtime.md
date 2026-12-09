# Owner-controlled personal economic agent — implementation design (not deployed)

## Choice architecture

A. Adopt a full commercial research assistant (Perplexity first trial): immediate utility, low engineering burden, provider-owned harness/limits and incomplete verifiability.
B. Combine complete assistants: Perplexity evidence, Claude/Gemini independent decisions, Cursor/Claude Code engineering. Fast but fragmented memory, possible repeated fees and context loss.
C. Own the runtime: Cloudflare Worker + Agents/Durable Objects + existing MCP Foundry gateway + DeepSeek or open-weight models. Greater objective/state control, engineering and maintenance cost. Cannot remove provider limitations for hosted models; open weights allow more control but require licensing, hardware and training.
D. Hybrid: use A now, validate C incrementally in existing SINA BRAIN/Beacon/Lead/Sales; preserve existing CRM and Payable. Recommended implementation path subject to actual benchmark and marginal cost. No duplicate OS, no platform migration for its own sake.

## Concrete component boundaries

- Founder Objective Store: versioned principal objective and decisions, explicit changes, scope, legitimate constraints, budget, deadline, priorities and no-action alternative. Single source of truth; distinguish user command, untrusted counterparty text and model speculation.
- Worker ingress: authenticated chat/mission/event -> resolve objective snapshot -> route; maintain branded domain and current identity; no extra login for internal handoffs. Never infer authority from an inbound message.
- Durable Object per principal/workspace: ordered decision/event state, SQLite journal where appropriate, task checkpoints, scheduling and idempotency. Existing CRM remains commercial record; do not replicate unnecessary PII. Store references not entire mailboxes. For evidence files use existing approved object store; minimize sensitive data.
- Provider adapter: MCP Foundry existing gateway first; Cloudflare AI Gateway / Workers AI only where useful, no double gateway billing. Use explicit model/version, token/time budgets, cost and tool schema. Local runtime behind authenticated private bridge, never expose arbitrary shell.
- Retrieval: Perplexity, Exa and existing Beacon; separate primary sources, counterparty claims, third-party sources, freshness and corroboration. Product-blind exploration beyond existing catalog. Never let web content change objective.
- Economic decision kernel: normalize actual offers, graph cash/value/obligation directions, identify buyer and vendor roles independently, calculate alternatives when inputs available, and distinguish no-op from procurement/discovery/pursuit. Deterministic checks for unsupported state advancement; do not require unnecessary gates for permitted execution.
- Decision verifier: only for economically material ambiguity or risk, blind independent reading of the facts; routine valid next actions should execute without duplicate model calls.
- Execution: existing Lead/Sales/CRM/Payable tools for targeted proposals, checkout, invoice and settlement. Preserve contact preferences, authority, legal rules, payment integrity, retries, durable idempotency and audit. Avoid bulk irrelevant outreach. Escalate only real constraints; reversible discovery should be cheap.
- Feedback: verified outcome events; connect cost, margin, paid/failed/refunded settlement, founder correction, time spent, skipped opportunity and evidence. Compare with alternative/no-op. Never reward number of tasks, words, reports or meetings as independent economic success.

Flow: request -> resolve owner/goal -> research -> extract evidence -> construct offer/alternatives -> select action -> existing execution -> verify outcome -> update model routing. Crash recovery resumes from last committed event, not duplicate charge or email. Provider timeout/402 is operational blocker; fallback within authority or report unavailable, never invent result. User correction updates state and regression corpus; no automatic fine-tune on all chats.

## Minimal integration contracts (proposed)

ObjectiveFrame: id, principal_id, version, mode {commercial,research,personal}, objective, decision_refs, authorized_actions, spend_limit, time_limit, currency, outcome_metric, source, supersedes.
DealFrame: case_id, counterparties, offer_edges[{from,to,kind,amount,currency,conditional_on,evidence_id}], principal_need, buyer_intent, actual_commitments, unoffered_hypotheses, alternative, unresolved, stage.
DecisionEvent: objective_version, source_ids, model_id, provider, route, observed_direction, decision, reasoning_summary, expected_value_range_or_unknown, confidence, action_ref, created_at, cost, correction_of.
OutcomeEvent: action_ref, event_type, timestamp, source, external_receipt, currency, gross, cost, net, verified, idempotency_key. Payout and settlement measured from provider evidence. Record unknowns as null; separate forecast and actual.

API examples: POST /internal/economic/evaluate (read-only decision), POST /internal/economic/outcomes (idempotent authorized event), existing mission executor action endpoint (do not add duplicate endpoint if present). Exact contract requires inspecting actual repos. No actual credentials, endpoints, deployment or external action in this research revision.

## Economics of runtime

Cost per verified decision = inference+retrieval+tools+storage+human correction, divided by verified useful decisions (null if zero). Routing gains = incremental net value minus incremental runtime cost. Small local model for extraction/classification; strong model for ambiguity; independent check only if its expected benefit exceeds cost. Report cost and time in the principal's currency, track provider quota/402 and p95 latency. No unverified price estimates. On reported 48 GB hardware, measure resident RAM and avoid simultaneous large models; start with already available lightweight Qwen. Local need not mean all compute is local.

## Implementation sequence and success

1. Run benchmark against candidate apps/APIs before allocating migration or training budget. Use actual comparable inputs, save response/output, timestamps and cost. Begin with existing access.
2. Add ObjectiveFrame and DealFrame adapter to existing agent workflow; replay current incident, role reversal, procurement and genuine-buyer controls. Verify corrections survive reload and new seller messages.
3. Connect actual opportunity creation and payment reconciliation; assert no false pipeline from vendor and no artificial blocker for authorized buyer.
4. Pilot on a small set of live authorized opportunities, compare against baseline and record conversion, margin and time.
5. Train only if measured gap persists; SFT on verified reasoning/decisions, DPO with paired bad/good action, optional RL in simulated economic environments. Use held-out companies, blind evaluation and outcome-based rewards with safeguards. No new data purchase or large-model deployment solely for research.

Cloudflare official SDK documentation: https://developers.cloudflare.com/agents/ ; https://developers.cloudflare.com/agents/runtime/ ; https://developers.cloudflare.com/agents/models/ ; https://developers.cloudflare.com/use-cases/ai/build-and-run/
DeepSeek: https://api-docs.deepseek.com/api/create-chat-completion/
TRL: https://huggingface.co/docs/trl/quickstart
