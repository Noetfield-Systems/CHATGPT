# Agentic OS — Product and Reference Architecture

**Status:** Strategic reference architecture; not a claim about a deployed product.

## Product definition

An Agentic OS is a persistent intelligence and execution layer that translates a user's goals into verified outcomes across tools, applications and work contexts. It is broader than a chatbot, a single coding agent or a workflow builder.

## User promise

The user states the objective and relevant constraints. The system determines the appropriate reasoning depth, plan, tools and execution sequence; carries the work forward; verifies results; and asks the user only for missing information, meaningful judgment or required authorization.

## Logical layers

1. **Intent interface** — natural-language and multimodal entry point; captures desired outcome and constraints.
2. **Principal context** — identity, preferences, durable memory, permissions and active projects.
3. **Adaptive intelligence router** — selects model, reasoning depth, specialist agent and execution strategy without exposing unnecessary choices.
4. **Planner and task graph** — decomposes goals, tracks dependencies, estimates risk and maintains resumable state.
5. **Agent and tool fabric** — browser, files, code, communications, data, business systems and specialist agents.
6. **Execution runtime** — runs tasks with scoped credentials, isolation, budgets, retries and observability.
7. **Verification and recovery** — checks outputs against acceptance criteria, detects failure, retries safely and records evidence.
8. **Human authority boundary** — escalates irreversible, sensitive, ambiguous or externally binding decisions to the principal.
9. **Memory and learning loop** — stores outcomes, corrections and preferences with provenance and user control.
10. **Economic intelligence** — optimizes cost, latency and quality per verified outcome, not token consumption in isolation.

## Design laws

- **Outcome-first:** optimize for completed user goals, not feature exposure.
- **Complexity absorption:** internalize orchestration and present simple controls.
- **Adaptive reasoning:** use the minimum sufficient effort, with escalation when needed.
- **Persistent execution:** tasks survive session boundaries and can resume with context.
- **Evidence-backed completion:** distinguish attempted, completed and independently verified work.
- **Proportionate approval:** request human input at genuine authority and risk boundaries.
- **Model neutrality:** route across providers where technically, economically and contractually appropriate.
- **Graceful degradation:** preserve user value when a model, tool or quota is unavailable.
- **User sovereignty:** make permissions, memory, budgets and external actions understandable and controllable.

## Key distinction: human-in-the-loop versus human-on-the-loop

The architecture should not maximize or eliminate human involvement indiscriminately.

- **Human-in-the-loop:** the system pauses for a human decision before proceeding.
- **Human-on-the-loop:** the system operates within delegated boundaries while the human can monitor, intervene or revoke.
- **Human-out-of-the-loop:** the system acts without contemporaneous human oversight; reserve for tightly scoped, low-risk, reversible operations where permitted.

The product objective is to move routine work toward supervised autonomy while preserving human authority over consequential decisions.

## Evaluation boundary

This is a reference architecture and strategic vision. It is not evidence that any named product currently implements all layers. A later implementation proposal must map each layer to current code, existing infrastructure, security boundaries, cost and measurable acceptance tests.


## Additional architecture requirements

### Durable task object

Every long-running task should be represented as a durable object containing principal, objective, constraints, context references, plan, state, dependencies, deadline, budget, permission envelope, risk tier, tool trace, artifacts, acceptance criteria, verification evidence and resume checkpoint.

### Adaptive router

Routing should consider required reasoning depth and uncertainty, tool availability and provider health, latency and cost budget, data sensitivity and residency, task risk and assurance requirements, and prior task outcomes. The router should preserve task state and explain material quality/cost trade-offs rather than expose a large static model menu as the primary control surface.

### Completion state machine

proposed -> clarified -> authorized -> planned -> executing -> verifying -> completed.

Alternative states: blocked, needs_approval, partially_completed, failed, cancelled and expired. Never mark completed before acceptance criteria pass.

### Continuity and quota boundaries

If a budget or tool boundary is reached, checkpoint the task, show remaining work and the consequence of each continuation option, and resume without forcing context reconstruction. Reasoning budgets and execution budgets should be transparent and ideally separately controllable.
