---
name: tech-planning
description: Use when deciding where limited engineering capacity should go, shaping a technical roadmap, or comparing build, defer, and status-quo options. To review an already written proposal, use tech-review.
license: MIT
---

# Technical Planning

**Language:** Respond in the user's language (English by default; respond in Chinese when the user writes in Chinese).

Turn business problems and engineering constraints into genuinely comparable investment options. Planning is not cramming every item into a calendar—it states what to do now, what to defer, why, and what signal reopens the decision.

## Boundaries

- Reviewing an already written proposal for evidence and delivery readiness -> `tech-review`
- Checking whether a metric is trustworthy enough to drive action -> `metric-decision`
- Learning from completed work -> `management-retro`
- Turning settled conclusions into a reader-facing update -> `eng-reporting`

## Workflow

1. **Frame the decision:** Clarify the decision, time horizon, audience, and boundaries. Ask only for gaps that would change the choice; mark everything else as TBD or explicit assumptions.
2. **Ground the problem:** Trace where pressure comes from—user tasks, business stage, technical bottlenecks, external alternatives, market window, or capital/profitability constraints. Treat missing benchmarks as unknown; never invent competitor rankings for completeness.
3. **Tie outcomes to capability gaps and options:** Compare at least **build, smaller validation, defer, and status quo** across effort, opportunity cost, dependencies, failure impact, and reversibility.
4. **Make bounded commitments:** State what is committed near-term, which checkpoint adjusts mid-term, and only capabilities + signals for long-term. Without baseline, capacity, or ROI inputs, give the formula—never fabricate numbers or schedules.
5. **Define guardrails:** For the chosen path, specify outcome metrics, acceptance criteria, dependencies, risk guardrails, rollback paths, and decision owner (never assign unconfirmed owners as settled).

Every plan must answer five questions: **Why now? What are the alternatives? What is the cost of doing vs not doing? Who decides? What signal continues or stops it?** Leave unanswered items as TBD rather than padding them into false certainty.

## Output

Deliver a plan, decision brief, comparison table, or diagram sized to the request. For short summaries, lead with: **decision -> decisive evidence -> unknowns that could flip it -> option trade-offs -> one reversible next step**.

Load on demand: full judgment chain and capability map in [references/planning_methodology.md](references/planning_methodology.md), diagrams in [references/architecture_design.md](references/architecture_design.md), examples in [references/good_bad_examples.md](references/good_bad_examples.md), shared evidence contract in [references/decision-and-review-contract.md](references/decision-and-review-contract.md), and optional framing to avoid single-option traps in [Optional Book Perspectives](references/book-perspectives.md).
