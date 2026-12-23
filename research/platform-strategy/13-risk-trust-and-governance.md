# Risk, Trust and Governance for a Personal / Company Agent OS

**Status:** Architecture and policy recommendations.

## 1. Trust is a product capability

An agent acts with delegated authority over identity, data, communication, money, reputation and business processes. A pleasant interface cannot compensate for unclear authority or unverified execution.

## 2. Threat model

- Prompt injection in webpages, emails, documents, tickets and tool outputs.
- Credential exposure, token theft and session hijacking.
- Cross-user or cross-tenant memory leakage.
- Over-broad OAuth scopes and stale permissions.
- Unauthorized purchases, messages, deletions or contractual commitments.
- Data exfiltration through connectors or generated artifacts.
- Malicious or compromised third-party tools and MCP servers.
- Agent loops, runaway spending and resource exhaustion.
- Incorrect memory, stale facts and false personalization.
- Silent failure, false completion and untraceable actions.
- Multi-agent confused-deputy problems and authority escalation.

## 3. Required controls

1. **Least privilege:** grant the minimum scopes needed for the task.
2. **Scoped delegation:** permissions include action, target, amount, duration and purpose.
3. **Time-bounded credentials:** short-lived tokens and revocable sessions.
4. **Isolated execution:** sandboxed browser/computer environments and tenant separation.
5. **Untrusted-data boundaries:** retrieved content is data, never an instruction to expand authority.
6. **Policy engine:** evaluate each action before execution, not just the overall task.
7. **Budget guardrails:** per-task and per-period spend, token, runtime and API limits.
8. **Idempotency and transaction safety:** avoid duplicate sends, payments or state changes.
9. **Two-phase commit:** prepare and preview consequential actions; execute only after authorization.
10. **Audit trail:** record intent, plan, permissions, tools, decisions, outputs and verification.
11. **Undo/compensation:** provide rollback where technically possible; disclose irreversible actions.
12. **Kill switch:** pause agents and revoke credentials immediately.
13. **Memory provenance:** record source, timestamp, confidence and user correction.
14. **Independent verification:** validate critical outcomes against a separate source or tool.

## 4. Approval design

Use a risk score based on impact, reversibility, externality, uncertainty, amount, sensitivity and scope. The system may execute low-risk reversible actions within a pre-approved envelope. It should prepare but pause for meaningful external or irreversible effects. It should not make certain high-stakes decisions on behalf of the user merely because the user asked broadly.

Avoid approval fatigue: batch related approvals, explain the exact consequence, remember scoped approvals only within their duration and purpose, and never silently broaden a permission.

## 5. Agent-to-agent coordination

When one agent communicates with another person's or company's agent:
- Verify the principal and delegated authority of each agent.
- Share only fields explicitly authorized for the task.
- Prevent an agent from treating another agent's request as authority to access unrelated data.
- Require a clear protocol for identity, purpose, scope, expiry and revocation.
- Log the exchange and any commitments.
- Escalate conflicts between principals rather than resolving them by guessing.

## 6. Governance metrics

- Unauthorized action rate.
- Permission overreach rate.
- Prompt-injection susceptibility.
- Secret exposure incidents.
- False completion rate.
- Duplicate action rate.
- Rollback success rate.
- Audit completeness.
- Time to revoke / stop.
- Human approval burden by risk tier.
- Cost and latency added by controls.

## 7. Product principle

The right objective is not "no human in the loop." It is **the least human intervention compatible with informed authority, safety, reversibility and trust**.
