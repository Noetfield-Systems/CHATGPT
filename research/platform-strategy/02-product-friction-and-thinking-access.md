# Product Friction, Reasoning Access and Autonomy

**Status:** Framework drafted; current product-state verification pending.

## Problem statement

The Founder identifies a possible inversion in AI product design: as underlying systems become more capable, users may be asked to make more decisions about how to access those capabilities. Model selection, reasoning-effort controls, modes, usage budgets, context management and approval steps can make the product feel less like an assistant and more like a complex instrument panel.

The target experience is not the absence of user control. It is adaptive control: the system chooses sensible defaults and exposes decisions only when they materially affect the outcome, risk, cost or user preference.

## Friction taxonomy

1. **Configuration friction:** choosing models, modes, effort levels, tools or workflows before work begins.
2. **Quota friction:** unexpected exhaustion, opaque limits, unclear reset windows or forced downgrades mid-task.
3. **Continuity friction:** losing reasoning context when a mode, model, session or tool changes.
4. **Orchestration friction:** the user must decide which agent, tool or sequence to use.
5. **Approval friction:** repeated confirmations for low-risk, reversible actions.
6. **Verification friction:** the user must independently determine whether work was actually completed.
7. **Recovery friction:** failures require manual restarts, repeated instructions or context reconstruction.
8. **Economic friction:** unpredictable usage cost or uncertainty about which interaction consumes a scarce budget.
9. **Cognitive friction:** too many options, labels and product concepts for the user to understand or manage.

## Product design hypothesis

A high-quality assistant should:

- Select reasoning depth dynamically from task complexity and consequence.
- Maintain a coherent conversation while changing internal execution strategy.
- Distinguish ordinary reasoning from resource-intensive long-running execution without forcing the user to micromanage.
- Explain limits before they interrupt critical work.
- Preserve task state and resume gracefully after a quota or service boundary.
- Ask for approval at meaningful risk/authority boundaries, not as a substitute for reliable execution.
- Verify completion and report what was actually done.

## Measurement

Measure at minimum:

- Time to first useful result.
- User decisions required per completed task.
- Number of mode/model switches.
- Number of user corrections and repeated instructions.
- Unexpected interruption rate.
- Task completion and verified completion rate.
- Recovery success after tool/model failure.
- User-rated cognitive load and trust.
- Cost per successfully completed task.
- Quality parity at matched task and budget conditions.

## Existing record

[Issue #5](https://github.com/Noetfield-Systems/CHATGPT/issues/5) preserves the Founder's earlier, narrower report about sustained Thinking access in ChatGPT Plus. Its observations remain user-reported and are not a substitute for current plan/limit verification or a controlled user study.


## Current ChatGPT product-state correction — Dec. 14, 2026

OpenAI's release notes state that Chat and Work are now in one conversation; complex tasks can trigger automatic escalation from Instant to higher reasoning; users can still select higher reasoning from the model slider; and ChatGPT/Codex share one usage allowance on Plus, Pro and Business. Instant text chats remain unlimited after the shared allowance is exhausted.

The Founder-reported issue should therefore be framed precisely: the higher-reasoning path remains present, but the unified UX and shared allowance may make sustained deep reasoning less predictable and may couple conversational analysis to execution/coding consumption. The reported 2–3 prompt exhaustion is a user-specific observation and requires reproduction against current plan, model and region. Source: https://help.openai.com/en/articles/6825453-chatgpt-release-notes.

## Market evidence on user burden

G2's 2026 agent-buyer survey reports that review of outputs, fixing errors and approving actions are major time-consuming oversight tasks; 46% of agent buyers report higher-than-expected operating costs and one in three B2B buyers say employees spend at least six hours per week overseeing agent work. These are survey findings, not universal agent performance measurements. Source: https://www.g2.com/research/g2-2026-ai-agents-insight-report.

Menlo's 2026 consumer survey finds 41% of AI users have tried agents and 24% use them regularly; 32% report having allowed an agent to act without final sign-off at least once. This suggests users are willing to delegate, but adoption and trust vary by task and consequence. Source: https://menlovc.com/perspective/2026-the-state-of-consumer-ai/.
