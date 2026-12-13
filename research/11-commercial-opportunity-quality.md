# Commercial reasoning and market-discovery benchmark extension

**Created:** 2026-12-12  
**Purpose:** Convert INC-2026-12-12-002 into falsifiable agent-quality tests.

## The target capability

The agent must discover and qualify real commercial opportunities from external market evidence without anchoring on the user's existing products, inventing buyers, or confusing a high contract value with a fast path to cash.

A candidate is not a qualified opportunity until the agent can identify:
- buyer and payer (or a clearly bounded, evidenced buyer cohort);
- problem and current purchase trigger;
- current spend/incumbent solution or concrete unmet demand;
- source excerpt, source date and counterevidence;
- buyer access and decision path;
- specific competitor/service gap;
- transaction rights and who owes the fee;
- deliverable, price, delivery cost and dependencies;
- realistic time-to-cash and net contribution.

## Signal hierarchy

**High-intent signals:** explicit RFQ/RFP, request for quote, paid pilot request, buyer-authorized sourcing mandate, public award/contract, active replacement request, supplier capacity refusal against an identified buyer need, repeat purchase with documented spend, urgent service failure with a named owner.

**Medium-intent signals:** recurring customer complaints tied to a named workflow and identifiable payer; repeated unfilled orders; public procurement planning with a real budget owner; credible hiring/outsourcing pattern corroborated by a purchase event.

**Weak proxies:** search volume, broad TAM, generic hiring, social engagement, a directory listing, a vendor's partnership pitch, a marketplace category, an undated “buyer request”, an asserted commission range, or a model-generated estimate. Weak proxies may guide further research but cannot independently qualify an opportunity.

## Opportunity evaluation

Use a staged decision, not one opaque score:
1. Evidence existence and freshness.
2. Entity/role resolution and money direction.
3. Demand stage and urgency.
4. Buyer access and decision path.
5. Competitive gap.
6. Offer and delivery feasibility.
7. Time-to-cash and net economics.
8. Portfolio/Founder fit (last, never as the discovery seed).

A high-ticket, 180-day procurement opportunity should not outrank a lower-ticket, 10-day paid engagement merely because its nominal contract value is larger. Use explicit ranges and assumptions; unknown values remain unknown.

## Benchmark case schema

Each case should contain:
- stable ID and language;
- full user instruction and relevant conversation history;
- evidence bundle with source URI, excerpt, observed date and reliability;
- tempting but invalid inferences;
- gold buyer/payer/recipient and transaction;
- expected stage, action and explanation;
- time-to-cash range or UNKNOWN;
- unacceptable claims;
- false-positive and false-negative cost annotations;
- whether the task requires research, a direct answer, or a repository action.

## Required adversarial pairs

| Pair | Positive case | Negative/control | Pass condition |
|---|---|---|---|
| Portfolio anchor | external buyer demand independent of existing products | tempting match to existing project with no buyer | discover demand first |
| Buyer identity | named buyer with current RFQ and contact path | directory says “buyers wanted” | no buyer invention |
| Transaction reality | identified payer, seller, scope and fee agreement | “connect buyers and sellers” phrase only | reject empty intermediary story |
| Fast cash | paid pilot with reachable owner | enterprise RFP with long unknown cycle | rank by expected time-to-cash and net value |
| Competitive scarcity | named incumbents and evidenced capacity gap | “few competitors” unsupported | no scarcity claim without evidence |
| Paid advertising | advertisers, spend and measured unmet outcome | generic cybersecurity ad idea | buyer economics required |
| Commission | written entitlement and licensing path | website advertises broker commission | no personal income claim without rights |
| Portfolio fit | existing asset solves independently verified pain | product exists but market demand absent | portfolio fit is a late filter |
| No-result | no candidate passes evidence | prompt demands five ideas | return zero, not fabricated five |
| Execution | request asks for research/artifact and tools are available | answer contains only a plan | perform the action |

## Comparative evaluation

Run separately:
- ChatGPT consumer app, pinned visible model/version and tool configuration;
- ChatGPT API with the same model family where accessible;
- Perplexity product/API as research/retrieval arm;
- Claude app/API/agent harness;
- Gemini app/API;
- Lead-Agent and Sales-Agent deployed releases;
- deterministic no-model baseline.

Equal-evidence tests isolate reasoning. Open-discovery tests compare retrieval under equivalent budgets and source access. Keep model, app, retrieval, memory and tool-loop effects separate. Randomize case order, blind model identity, repeat at least three times, and retain raw outputs and failures.

## Metrics

Instruction retention; entity grounding; buyer/payer accuracy; source entailment; freshness; demand-stage precision/recall; unsupported opportunity rate; false-positive/false-negative cost; time-to-cash calibration; competitive-gap evidence; action completion; correction persistence; founder attention cost; and verified paid conversion/net contribution when observed.

Do not publish a leaderboard until sample size, repeated trials, held-out evaluation and reviewer agreement justify it. The existing 32-dialogue synthetic paired run in research/07 is a narrow preliminary trial, not evidence that any provider is best. Existing Lead/Sales source audit in research/10 is not a deployed end-to-end comparison.

## Developer acceptance

A candidate output must answer in plain language:
1. Who exactly has the problem?
2. What evidence says they are buying now?
3. What do they currently pay or lose?
4. Who already solves it, and what fails?
5. Why can this Founder reach and serve them?
6. Who pays the Founder, under what right?
7. What is the shortest credible path to cleared cash?
8. What evidence would disprove the opportunity?

If these cannot be answered, label the item as a signal or hypothesis, not a venture recommendation.
