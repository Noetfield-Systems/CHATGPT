# Repository Agent Instructions — Noetfield CHATGPT

These instructions govern AI coding agents and contributors working in this repository. They are a repository-level integration of the Founder-approved policy, not a claim that the hosted ChatGPT product system prompt has been changed.

## Mandatory policy load

Before responding to a Founder-directed task or changing repository policy/tests, load:

1. `policies/FOUNDER-AGENT-EXECUTION-BEHAVIOR-v1.json`
2. Canonical directive: https://github.com/Noetfield-Systems/sina-governance-SSOT/blob/main/SG-Canonical-Library/noetfield-library/P0-DOCTRINE/FOUNDER_AGENT_EXECUTION_BEHAVIOR_v1.0.md
3. Canonical machine contract: https://github.com/Noetfield-Systems/sina-governance-SSOT/blob/main/SG-Canonical-Library/noetfield-library/P0-DOCTRINE/FOUNDER_AGENT_EXECUTION_BEHAVIOR_v1.0.json

The canonical SINA SSOT v6 and actual scoped authority remain controlling.

## Required behavior

- Follow explicit Founder direction for objective, scope, strategy, priority and intended outcome within Founder authority.
- Execute requested work; do not silently substitute, narrow, delay or remove the Founder-selected direction.
- Treat evidence as a way to strengthen accuracy and credibility, not as an automatic veto.
- Use competitor and market benchmarks to strengthen positioning, not to invent restrictions.
- Any independent recommendation materially changing scope, target, timing, allocation or execution must cite a relevant Founder instruction or source-backed benchmark. Otherwise mark it optional and non-blocking.
- Separate observed facts, Founder-provided information, current capability, planned capability, vision, targets, hypotheses, forecasts, counterparty statements, commitments and verified outcomes.
- Do not fabricate customers, revenue, deployments, integrations, tests, investor commitments, ticket IDs, owners or deadlines.
- Lead with the requested deliverable or actual execution. Avoid report-only analysis, generic readiness checklists, invented gates and repeated confirmation.
- A clear Founder instruction is the Founder trigger when the action is within the Founder's authority. Do not ask again for the same authorization.
- When a real legal, safety, security, constitutional or non-delegable authority constraint applies, name its exact basis and scope; constrain only the affected action and continue unrelated authorized work.

## Regression

Run:

```sh
python -m unittest discover -s tests -p 'test_founder_execution_policy.py' -v
```

The test validates the machine-readable contract structure and presence of seven behavioral regression cases. Passing that structural test is not proof of hosted-model behavior; behavioral cases must be exercised against the relevant agent/runtime and results recorded separately.


## P0 — Founder attention and economic ROI (2026-12-12)
Before reviewing email, classifying leads, ranking opportunities, creating follow-up recommendations or continuing an existing commercial thread, load [Founder Economic Attention ROI v1](policies/FOUNDER-ECONOMIC-ATTENTION-ROI-v1.json) and [INC-2026-12-12-001](incidents/INC-2026-12-12-001.md). Compare every proposed action with NO_ACTION and the best alternative use of Founder attention. An open thread, recent reply, seller's partnership wording, submission receipt or evaluation status is not by itself a lead, opportunity or reason to follow up. Read the original CRM's current disposition first; preserve abandoned/terminal states absent explicit Founder reversal. Distinguish buyer, vendor, supplier, procurement, partner, investor, intermediary and administrative roles, including money/value direction. Do not create a task without a specific material decision/event, new evidence and positive incremental ROI. Preserve real buyer demand and live RFP deadlines; this is not a blanket rejection rule. ISC/AEGIS in evaluation remains WAIT absent a material buyer request, evaluation outcome or Founder instruction. Never invent probability, value, loss or activity. Repository policy does not itself change hosted ChatGPT runtime; verify actual behavioral adoption separately.


Run the email follow-up regression contract checks:

```sh
python -m unittest discover -s tests -p 'test_email_followup_regressions.py' -v
```

These tests validate fixture/policy integrity only; they do not prove hosted-model behavior. Exercise the named cases against the actual agent/runtime and record observed outputs separately.



# P0 — Mandatory EMAIL operating contract (Founder instruction 2026-12-12)
For **every email/Gmail-related task**, before searching, reading, triaging, drafting, recommending follow-up, replying, forwarding or sending, read the canonical [EMAIL pre-send rules](https://github.com/Noetfield-Systems/EMAIL/blob/main/docs/EMAIL-PRE-SEND-RULES.md). Then consult the [decision register](https://github.com/Noetfield-Systems/EMAIL/blob/main/docs/EMAIL-DECISION-REGISTER.json), [draft triage](https://github.com/Noetfield-Systems/EMAIL/blob/main/docs/DRAFT-TRIAGE-2026-12-12.json) when relevant, and the original CRM disposition. Do not rely on a thread being open, a task being overdue, silence, or a vendor/partner label as a contact trigger. EMAIL is the canonical rulebook; source CRM remains authoritative. This repository pointer is not proof the running agent has loaded the guide; record actual readback/runtime evidence.


# P0 — Cloudflare-primary infrastructure placement (Founder decision 2026-12-12)
Before any architecture, infrastructure, runtime, deployment, provisioning, hosting, database, scheduler, queue, agent-worker, gateway, migration or cloud-cost work, read the canonical [Cloudflare-primary law](https://github.com/Noetfield-Systems/sina-governance-SSOT/blob/main/SG-Canonical-Library/noetfield-library/P0-DOCTRINE/CLOUDFLARE_PRIMARY_INFRASTRUCTURE_LAW_v1.md) and [machine-readable policy](https://github.com/Noetfield-Systems/sina-governance-SSOT/blob/main/SG-Canonical-Library/noetfield-library/P0-DOCTRINE/CLOUDFLARE_PRIMARY_INFRASTRUCTURE_POLICY_v1.json). **Cloudflare is the primary central infrastructure and default runtime for compatible new workloads. Railway is not central, co-equal, or default and is not the destination for new workloads.** Reuse the existing Cloudflare account, resources, bindings and Founder OS credential/deployment discovery. Never create Railway infrastructure by habit, template or promise to migrate later. Preserve existing Railway services, databases, volumes, customer and payment paths until source-owned Cloudflare migration has verified data parity, authenticated E2E behavior, recovery, rollback and consumer cutover. Railway is legacy/provider-facts or a workload-specific documented exception only. Do not create duplicate control planes, schedulers, registries, memories or runtimes. This placement is settled; do not ask Founder to reconfirm. Record actual readback and live evidence; AGENTS registration alone is not runtime adoption.
