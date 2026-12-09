# Implementation and measured results — 2026-12-08 (Vancouver)

## Verified engineering and production remediation

- Private Worker with persistent versioned owner objective, SQLite Durable Object, quoted-source claims, principal-side classifier, decision readback/replay, provider adapters and separately authenticated outcome attestation. [Local HTTP, restart and build CI](https://github.com/Noetfield-Systems/CHATGPT/actions/runs/48227644074). No production private binding; quotations do not prove semantic entailment; attestations are not independent settlement verification.
- Sales Agent source [9a68bede](https://github.com/Noetfield-Systems/Sales-Agent/commit/9a68bede950018382ea9a2c5ce125073b0da8648): vendor solicitation distinguished from possible buyer and mixed signals; no buyer follow-up draft for vendor-only inquiry. [Actual production regression](https://github.com/Noetfield-Systems/sina_founder_os/actions/runs/48227225154). Existing genuine inquiry path remains available.
- Shared release initially redeployed stale Lead Agent source and failed browser navigation; restored existing current source 9f95183f974fc8148f0e33b72cf0b4077728f5a5. [Corrected production release](https://github.com/Noetfield-Systems/sina_founder_os/actions/runs/48227095303): 13 Lead and six Sales MCP operations and 15 route/viewport checks per product.
- [Initial model smoke failure](https://github.com/Noetfield-Systems/sina_founder_os/actions/runs/48227095171) preserved. DeepSeek exhausted reasoning token allowance and Llama wrapped JSON in prose. [Corrected smoke](https://github.com/Noetfield-Systems/sina_founder_os/actions/runs/48227225154): four labels correct for each; DeepSeek strict JSON, Llama extracted fenced JSON. Not full commercial acceptance.
- Local Worker real-provider [initial failure](https://github.com/Noetfield-Systems/sina_founder_os/actions/runs/48227991092) due to redirect mode; fixed manual redirect rejection. [Second failure](https://github.com/Noetfield-Systems/sina_founder_os/actions/runs/48228289116) due to stale source pin; synchronized. [Final PASS](https://github.com/Noetfield-Systems/sina_founder_os/actions/runs/48228387435): actual DeepSeek API, vendor and buyer both correct, identical decision readback and replay, both HTTP 200. Synthetic local Worker, no external commercial actions. Billing unverified.

## Actual paired comparison

[Live benchmark run](https://github.com/Noetfield-Systems/sina_founder_os/actions/runs/48227777549): 32 synthetic dialogues, 16 controlled pairs, two existing providers, two prompt arms, one repetition, four batches of eight per arm. Exact means all four fields correct. Coverage and exact use all cases; FP/FN use valid predictions only.

| Model | Arm | Coverage | Exact | Revenue correct | FP | FN | Both paired cases correct |
|---|---|---:|---:|---:|---:|---:|---:|
| DeepSeek Flash | Minimal | 32/32 | 10/32 | 29/32 | 1 | 2 | 2/16 |
| DeepSeek Flash | Explicit objective | 32/32 | 12/32 | 31/32 | 0 | 1 | 3/16 |
| Llama 3.1 8B | Minimal | 0/32 | 0/32 | N/A | N/A | N/A | 0/16 |
| Llama 3.1 8B | Explicit objective | 0/32 | 0/32 | N/A | N/A | N/A | 0/16 |

DeepSeek direction accuracy improved from 13 to 15 of 32, still inadequate. Explicit objective improved this trial's revenue label and false positives, but single synthetic trial cannot establish general causality or model superiority. Llama produced no parseable batch predictions, not zero false positives. Four-label smoke cannot override full paired failure. Estimated paired inference cost USD 0.002667106, not reconciled billing.

## Preserved records

- [Full paired predictions, errors and metrics](../receipts/2026-12-08-economic-paired.json)
- [Smoke trials, including initial failure](../receipts/2026-12-08-model-smoke.json)
- [Private runtime provider attempts and final pass](../receipts/2026-12-08-runtime-provider.json)
- [Historical evidence leads](06-historical-evidence-supplement.md)

## Incomplete scope and limitations

Production private binding with scoped owner/outcome integration; canonical entity resolution and independent semantic/economic verification; real Lead/Beacon/CRM/Payable dispatch and independently verified settlement; live comparisons with Perplexity, Claude, Gemini, Grok, ChatGPT, Cursor and local Hugging Face models; repeated trials, full historical incident audit, fine-tuning and outcome-driven training remain incomplete. No actual new commercial message, contract or cash collection resulted from synthetic tests. No new subscription or duplicate runtime infrastructure purchased. Do not promote models to autonomous commercial decision authority on these results. Existing commercial product operations remain available. No overall commercial end-to-end completion claim.
