---
name: metric-decision
description: Use when defining or validating a metric, investigating unexpected metric changes, or grounding an action in measurement. Use tech-review for broader proposals and problem-location when symptoms are not yet measurable.
license: MIT
---

# Metric Decisions

**Language:** Respond in the user's language (English by default; respond in Chinese when the user writes in Chinese).

Confirm what a number actually measures and how it was produced before letting it drive action. A metric supports a decision only when its subject, definition, data quality, and decision stakes are clear.

## Boundaries

- Reviewing an unshipped proposal -> `tech-review`
- Choosing capacity allocation or roadmaps -> `tech-planning`
- Turning settled conclusions into updates -> `eng-reporting`
- Learning from completed work -> `management-retro`
- Structuring symptoms that are not yet measurable -> `problem-location`

## Workflow

1. **Anchor in observable reality:** Frame the question as an observable user task or system outcome, with scope, comparison window, and audience.
2. **Pin the definition:** Specify entity, numerator, denominator, exclusions, data source, time window, segments, and sample size. When inputs are missing, state what is missing and how to compute it.
3. **Check measurement before interpreting movement:** Audit definition drift, instrumentation coverage, duplicate events, latency, sample size, and comparability first. A real product shift and a logging/reporting shift are different things.
4. **Keep falsifiable explanations:** Maintain competing hypotheses and name the evidence that confirms or eliminates each. Chronology or correlation alone never proves causation.
5. **Define a testable next step:** Write hypothesis, expected movement, guardrail metrics, verification window, and stop/rollback conditions.

Minimal design needs only **one primary metric, the minimal event set to compute it, and one critical data-quality check**. Expand full event schemas or dashboards only when they change the decision.

## Output

- **Metric investigation:** What is confirmed -> definition & data reliability -> unseparated explanations -> first check to run.
- **New metric design:** Task definition -> events/state transitions -> primary metric -> key data-quality check.

Load on demand: shared evidence contract in [references/decision-and-review-contract.md](references/decision-and-review-contract.md), full method in [references/metric-decision-method.md](references/metric-decision-method.md), instrumentation example in [examples/instrumentation-change.md](examples/instrumentation-change.md). For online experiments or sudden inflections, load [Experiment & Anomaly Protocol](references/experiment-protocol.md) (check SRM, versions, rollout timestamps, and contamination; "not yet significant" != "no effect"). For disconfirming-evidence checks, load [Optional Book Perspectives](references/book-perspectives.md).
