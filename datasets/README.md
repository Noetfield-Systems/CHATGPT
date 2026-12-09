---
language:
- en
license: cc-by-4.0
task_categories:
- text-classification
tags:
- agent-evaluation
- objective-fidelity
- economic-intelligence
---
# Objective Stability — Synthetic Dialogue Benchmark

A synthetic subset of the public Noetfield Economic Intelligence Failure Research corpus. Each example contains an ID, origin, dialogue transcript and expected economic classification, direction, action and revenue-opportunity label. The revenue flag describes benchmark opportunity classification, not verified collected cash. Only records marked synthetic are distributed in this subset; original corpus and negative results remain available separately.

Data generation: exact synthetic rows from benchmarks/paired-dialogues.json at the source revision in the accompanying dataset manifest. Gold labels are available publicly; this is a development/regression benchmark, not a secret holdout. Remove expected labels before model evaluation. Do not infer population-level model rankings or hidden training mechanisms. See the original protocol and cite the exact source revision.

Source: https://noetfield-chatgpt-research.vercel.app/read/benchmarks/OBJECTIVE-STABILITY.md.html
