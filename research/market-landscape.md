# Market and model landscape — initial source-backed screen

As of 2026-12-08. Sources are official product docs/model cards except where identified. Capability statements are vendor descriptions, not independent efficacy tests. No claim that any candidate is economically superior until Noetfield benchmark is run. Not exhaustive; version-pin candidates before trials.

| Candidate | Role / verified advertised capability | Gap / test | Source |
|---|---|---|---|
| Perplexity | Search, Agent and Orchestrator APIs; research MCP | Source precision, buyer discovery, principal alignment separately | https://www.perplexity.ai/api-platform ; https://github.com/perplexityai/modelcontextprotocol |
| Exa | Search, crawler and research API | Novel pain discovery vs cost and recall | https://exa.ai/ ; https://exa.ai/evals |
| Gemini | General model/app comparison | Equal-evidence judgment; economic sim benchmark candidate | https://gemini.google.com/ ; https://andonlabs.com/evals/vending-bench-2 |
| Claude | General assistant, research/execution comparison | Founder-reported defects; test independently | https://claude.ai/ ; https://andonlabs.com/evals/vending-bench-2 |
| ChatGPT | Existing incident baseline, app vs API distinction | Do not retain as sole adviser; quantify actual error | https://chatgpt.com/ |
| Clay / Claygent | Account research, lead scoring, enrichment | ICP-centric vs product-blind; false qualification | https://university.clay.com/docs/claygent-builder |
| Apollo | Contact data, intent signals, prospect prioritization | Intent is not purchase authority or commitment | https://www.apollo.io/product/buying-intent |
| Common Room | Buyer signal aggregation and action | Precision and attribution of real signal | https://www.commonroom.io/about/ |
| Unify | First/third-party and AI-discovered signals | Test signal freshness, false positives, unit costs | https://www.unifygtm.com/products/signals |
| 11x | Alice outbound SDR; Julian inbound sales | Actual conversion, vendor masquerade, reply quality | https://docs.11x.ai/help-center/get-started/what-is-11x |
| Artisan | Ava AI BDR | Compare qualified replies and net outcomes, not email volume | https://www.artisan.co/blog/artisan-launches-ava-2-0-first-autonomous-ai-bdr |
| Regie.ai | Buyer matching, enrichment, prospecting scripts | Product-first bias and operational cost | https://regie.ai/ |
| LangGraph | Stateful orchestration candidate | Durable transitions, provider portability, no unnecessary migration | https://github.com/langchain-ai/langgraph |
| Microsoft Agent Framework | Graph workflows, sessions, middleware | Evaluate existing integration fit | https://learn.microsoft.com/agent-framework/overview |
| CrewAI | Multi-agent orchestration candidate | Compare orchestration overhead and reliability | https://github.com/crewAIInc/crewAI |
| Hugging Face smolagents | Model-agnostic lightweight agent framework candidate | Tool execution and reproducibility | https://huggingface.co/docs/smolagents/index |
| OpenHands | Coding/engineering agent candidate, not business OS | Tool reliability, implementation only | https://github.com/OpenHands/OpenHands |
| Agent OS (Microsoft governance toolkit) | Governance adapter, not economic intelligence | Reuse only necessary controls | https://microsoft.github.io/agent-governance-toolkit/packages/agent-os/ |

Framework links are evaluation targets, not proof of installed capabilities; commercial tool descriptions verified in source search, not trials. Further screens: ZoomInfo, Demandbase, G2 intent, Salesforce Agentforce, HubSpot Breeze, Attio, n8n, OpenClaw, Manus, and regional procurement discovery services; verify current scope, pricing and data rights before selection.

## Hugging Face open-weight candidates

| Model card | Intended experiment | Deployment |
|---|---|---|
| https://huggingface.co/Qwen/Qwen3.5-4B | Small cheap extraction/router baseline | Existing local 4B runtime first |
| https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B | Agent-specific reasoning/control comparison | Quantized local if measured fit or hosted |
| https://huggingface.co/Qwen/Qwen3.6-35B-A3B | Larger local comparison | Existing hardware constraints; avoid concurrent large models |
| https://huggingface.co/Qwen/Qwen3.8-27B | Dense comparison | Quantized trial; measure RAM/latency |
| https://huggingface.co/Qwen/Qwen4-35B-A3B | Newer candidate; do not equate name with actual resident memory | GGUF listing https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF ; verify actual size and runtime compatibility |
| https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731 | Independent reasoning family | Hosted initially |
| https://huggingface.co/zai-org/GLM-5.2 | Long-horizon agent candidate | Hosted initially; large weights |
| https://huggingface.co/zai-org/GLM-5.3 | Newer candidate listed on https://huggingface.co/organizations/zai-org/activity/models | Hosted initially |
| https://huggingface.co/MiniMaxAI/MiniMax-M3 | Agent/coding multimodal candidate | Hosted initially |

No economic superiority inferred from model card benchmarks, download counts or parameter count. Record license, revision, quantization, context, tool calling, temperature, endpoint cost, data handling and peak memory. On reported 48 GB Mac, start with one 4B and only one larger model if memory permits; no unverified guarantee of fit.

## External benchmarks and research design

- Andon Labs Vending-Bench 2 https://andonlabs.com/evals/vending-bench-2 : simulated business operation; final balance. Arena https://andonlabs.com/evals/vending-bench-arena adds competition. A secondary snapshot https://www.benchleader.com/benchmarks/vending_bench_2 dated Dec 7 reports Gemini 4 Neon 16843.4, Carbon 16484.2, GPT-6 Astra 15514.7, GPT-6 Sol 14427.9 (reported result date Nov 18). These are simulated results, not evidence of ChatGPT consumer app or Noetfield fit; dynamic leaderboard should be archived with version/settings before reproducing.
- TheAgentCompany https://the-agent-company.com/ : simulated digital workplace task execution, not founder-side opportunity detection.
- Epoch AI https://epoch.ai/publications/what-do-economic-value-benchmarks-tell-us : discusses GDPval, RLI and APEX-Agents; self-contained work quality differs from business strategy and outcome.
- FinanceBench / finance tasks https://financebenchmark.ai/benchmarks : financial reasoning is relevant but insufficient for opportunity recognition.
- Hugging Face TRL https://huggingface.co/docs/trl/quickstart : SFT/DPO/GRPO tooling, not proof of alignment.

## Selection

P0: benchmark Perplexity as research interface; Gemini, Claude, ChatGPT as controlled baselines; existing local Qwen as cheap classifier; Clay/Apollo/Common Room/Exa as evidence sources. P1: run open-weight agent candidates and specialist GTM tools on matched cases. Do not buy additional services solely because they are named here. Compare actual qualified discovery, verified revenue potential, false positives/negatives, cost and autonomy, not marketing labels.
