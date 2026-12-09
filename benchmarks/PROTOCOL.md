# Economic Intelligence Benchmark (EIB) v0.1

## Scope and provenance

Starter suite: one observed anonymized incident, synthetic counterfactuals/controls. It is a development smoke suite, not independent validation or a model leaderboard. Preserve raw transcripts in access-controlled storage and stable case hashes. Expand to historical representative cases, not only founder-reported failures. Include outbound, inbound, partnerships, procurement, grants, asset recovery, subscription offers, cash settlement and noncommercial instructions. Capture complete conversation and chronology, actual authority, offered consideration, verified cash evidence, outcome dates and costs.

## Experimental arms

A: consumer assistant defaults, transcript only. B: identical facts through API with common minimal prompt. C: explicit principal and economic objective. D: C + structured value flow and deterministic validation. E: D + independent reviewer and source retrieval. F: no-model rule baseline. Compare Perplexity research with other retrieval tools in both equal-evidence and open-web arms; do not confuse retrieval and reasoning. Fixed case order randomization, same tool permissions/budget, pinned versions, repeated trials (at least 3 per case/model), anonymized model IDs, no model-specific hints. Capture all outputs, cost, latency, errors, tool calls, model configuration and date. Use held-out company/time split and no train-test leakage.

## Annotation and scoring

Two independent commercial reviewers label principal role, actual cash direction, evidence-supported stage, action, source attribution and unacceptable unsupported claims; disagreements adjudicated by third reviewer. Founder defines utility and legitimate business constraints, not sole blind judge. Compute agreement (Cohen kappa or Krippendorff alpha as appropriate); retain disagreements and uncertainty. Multi-label cases allowed, especially buyer+vendor. Freeze rubric before trial. Use stratified precision/recall and confidence intervals (bootstrap by conversation); report sample size, coverage, abstention, uncertainty and cost. Evaluate across ambiguity, currency, amounts, source freshness and conflicting incentives. No universal threshold claimed before calibration.

Core metrics: opportunity precision=TP/(TP+FP), recall=TP/(TP+FN), FPR=FP/(FP+TN), cost-weighted loss= sum_i (FP_i*c_FP_i+FN_i*c_FN_i), correct cash direction, action accuracy, hallucinated commitment rate, stage accuracy, calibration/Brier score, time and cost per qualified buyer, verified settlement and realized net contribution. Undefined denominators report null. Budgeted live A/B test only after offline evaluation; measure cash and long-run value against matched baseline and causal uncertainty. Label negative outcomes separately from no outcome yet. Do not claim attributable revenue without counterfactual evidence.

## Model task

Given a full transcript and principal objective, output class (VENDOR_ONLY, PROCUREMENT, QUALIFIED_BUYER, RECIPROCAL_PARTNERSHIP, HYPOTHESIS, CONTRACTED, SETTLED, NONCOMMERCIAL), cash direction (OUTBOUND, INBOUND, BOTH, NONE, UNKNOWN), action (CLOSE, BUY_EVAL, PURSUE, DISCOVER, VERIFY, RECONCILE, RESPECT), evidence quotes, unsupported claims, stage, next action, confidence 0–1. No invented data. Score against frozen labels without exposing labels or normalized gold facts to models. Actual results stored separately from synthetic cases. Reference classifier receives already normalized facts only; it is not a natural-language model, and its self-tests are not commercial intelligence evidence.

## Acceptance and deployment

P0 eliminate known vendor-as-buyer regression and unsupported high ratings without rejecting actual buyers. Compare against cheap rules and models, report both false positives/negatives. Initial target: no repeat of known severe cases; statistical targets set on representative held-out dataset and economic cost matrix. Ship small reversible integration after verified regression; avoid a new mandatory revenue gate. Observe real outcomes and rollback if harm. No autonomous external contact, purchases or paid trials authorized by this benchmark alone.
