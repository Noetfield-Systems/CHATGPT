# Agentic OS Product Brief v0.1

**Status:** Product concept / requirements draft. Not an implementation claim.  
**Audience:** Product, design, engineering, security and strategy.

## 1. Product vision

A persistent assistant that understands user intent, remembers relevant context, chooses the appropriate reasoning and tools, executes authorized work across applications, verifies outcomes and escalates only when human judgment or permission is required.

## 2. Target users and initial wedge

### Primary initial segment
Founders, operators and high-agency knowledge workers who coordinate multiple projects, tools, people and deadlines.

### Secondary segments
- SMB owners and small teams.
- Developers and technical project leads.
- Professionals with recurring research, reporting and administrative workflows.
- Consumers who delegate personal administration and commerce tasks.

### Why start with power users
They have frequent, high-value tasks; can articulate failure modes; tolerate early product iteration; and provide measurable evidence about whether the system reduces work. Do not confuse their needs with the mass-market onboarding experience.

## 3. Jobs to be done

- Help me understand a complex situation and make a decision.
- Take ownership of a bounded task and finish it.
- Keep track of commitments and follow-ups.
- Monitor a condition and alert me only when something changes.
- Coordinate work across the apps and people I already use.
- Preserve context so I do not repeat myself.
- Prove what was completed and what remains.

## 4. Core UX model

One entry point, one persistent assistant identity, four user intents:

- Ask.
- Delegate.
- Watch.
- Review.

Do not require the user to select a model, effort level, agent, tool or workflow before expressing the goal. Advanced controls remain available but are contextual and secondary.

## 5. Main product surfaces

### A. Conversation / intent surface
Natural-language and multimodal input. Captures objective, constraints, preferences and missing information.

### B. Task center
A compact view of active, waiting, blocked, completed and scheduled tasks. Each task exposes next step, owner, deadline, budget, permissions and last verified result.

### C. Activity and audit
A readable trace of what the agent accessed, decided, changed, sent or created. Users can inspect details, pause, stop and revoke access.

### D. Memory and context
Inspectable facts, preferences, projects, commitments and decisions with provenance, timestamps, confidence, expiry and correction controls.

### E. Approval inbox
Only actions requiring user authority. Each request states the exact action, recipient/target, amount or data involved, consequence, reversibility and alternatives.

## 6. Adaptive intelligence behavior

The router selects model and reasoning depth based on:
- Task complexity and uncertainty.
- Expected value of deeper reasoning.
- Data sensitivity and residency.
- Available tools and provider health.
- Budget, latency and deadline.
- Risk and required assurance.

The user may override the choice. The system should preserve the task state and explain any material quality, cost or privacy trade-off.

## 7. Task lifecycle

1. Capture intent.
2. Resolve ambiguity and constraints.
3. Retrieve relevant context with provenance.
4. Estimate plan, cost, time and risk.
5. Confirm missing authority or high-impact decisions.
6. Execute in a scoped runtime.
7. Verify against acceptance criteria.
8. Deliver artifacts and evidence.
9. Record decisions and commitments.
10. Offer monitoring or follow-up only with appropriate permission.

## 8. Non-functional requirements

- Durable task state and cross-device resume.
- Least-privilege permissions.
- Isolated browser/computer runtime.
- Encrypted credential handling.
- Per-task budgets and rate limits.
- Idempotent actions and duplicate prevention.
- Prompt-injection-resistant tool boundaries.
- Complete auditability for external side effects.
- Fast pause and revocation.
- Data export and memory portability.
- Graceful degradation when models/tools/quotas fail.
- Clear data-use and retention controls.

## 9. Acceptance criteria

### Reasoning continuity
- User can continue a complex reasoning task without manually selecting a new model at every turn.
- If reasoning capacity is exhausted, task state remains intact and the user receives a clear continuation path.
- The system never silently substitutes a materially weaker mode for a consequential task without disclosure.

### Delegation
- A bounded task can run after the user leaves the conversation.
- User can inspect progress and redirect the task.
- Task survives app closure and resumes after a transient tool failure.

### Authority
- Low-risk pre-authorized actions proceed without repetitive approvals.
- External, irreversible or high-impact actions require explicit contextual authorization.
- Revoking access prevents further actions using that authority.

### Verification
- Every completed task maps to acceptance criteria and evidence.
- The system distinguishes attempted, partially completed and verified.
- False completion claims are treated as critical defects.

### Memory
- Each durable memory item has provenance and a correction path.
- Stale or conflicting memories are surfaced rather than silently treated as certain.
- Users can inspect, export and control retained context.

### Economics
- Users can inspect task budget and actual consumption.
- The platform measures cost per verified outcome, including tool and recovery costs.
- Resource limits checkpoint and resume work rather than destroy continuity.

## 10. North-star metric

**Verified Outcomes per Unit of User Effort (VO/UE).**

Supporting metrics:
- Verified completion rate.
- Human minutes per accepted outcome.
- Cost per verified outcome.
- Recovery rate.
- Interruption rate.
- Trust calibration.
- Repeat delegation and retention.

Do not optimize task count, token volume or autonomous action count in isolation.

## 11. MVP boundary

Do not begin with universal control of every application. MVP should support:
- Conversation and research.
- Files and document artifacts.
- Browser research and bounded form workflows.
- Calendar/email read and draft workflows with approval for sending.
- Persistent task state and resumability.
- Audit, permission and budget controls.
- A small set of high-frequency SMB workflows.

Defer autonomous financial transactions, legal commitments, broad inbox sending, healthcare decisions and unrestricted multi-agent communication until governance and reliability are proven.

## 12. Open decisions

- Local versus cloud execution split.
- Provider routing policy and model fallback.
- Memory store architecture and portability format.
- Connector and MCP trust model.
- Subscription versus metered execution budgets.
- Consumer and enterprise tenancy boundaries.
- Jurisdiction and data-residency requirements.
- First vertical workflow and design partner cohort.
