---
name: tech-review
description: Use when reviewing an existing technical proposal, architecture, migration, benchmark, or decision brief for evidence, trade-offs, and delivery risk. Use tech-planning for new roadmaps and metric-decision for metric validity.
license: MIT
---

# Technical Review

**Language:** Respond in the user's language (English by default; respond in Chinese when the user writes in Chinese).

Judge whether an existing proposal is strong enough to support the current decision. Review is not about proving expertise or rewriting the doc—report only evidence-backed issues that affect the decision or delivery. Good-enough proposals should pass cleanly.

## Boundaries

- Shaping a roadmap or investment choice from scratch -> `tech-planning`
- Auditing metric definitions, comparability, or unexpected shifts -> `metric-decision`
- Questioning whether the underlying problem is real or whether a plausible proposal misses the root constraint -> `problem-location`
- Learning from completed work -> `management-retro`
- Rewriting settled conclusions for an audience -> `eng-reporting`

## Workflow

1. **Confirm scope:** Clarify the material, goal, audience, decision to make, and review scope. If no source document is provided, state explicitly that conclusions rest only on the user's summary.
2. **Audit claims and risks:** Check key claims, data definitions, benchmark comparability, assumptions, and dependencies. Inspect requirements traceability, architecture boundaries, migration compatibility, security, capacity, testing, observability, rollout, rollback, and operations **only where relevant to actual risk**—skip irrelevant areas.
3. **Respect specialist boundaries:** For security, privacy, compliance, capacity, or legal gaps, note the material gap, impact, and recommended specialist reviewer. Never substitute for specialist sign-off or declare something "compliant" or "in violation" beyond the evidence.
4. **Structure each substantive finding:** State the issue, evidence in the material, impact if unchanged, recommended next step, priority, and status. Style preferences are not defects; insufficient evidence is **TBD**, not a defect.
5. **Deliver a decision verdict:** **Approve**, **Approve with conditions**, **Defer**, or **Reject**, with rationale and limits. If there are no blockers, approve clearly and separate readability/polish suggestions as non-blocking.

More issues != better review. Every finding should show what evidence is missing, which decision it affects, and how to close it.

## Output

- **Short review:** Verdict -> Key evidence -> Main risks/unknowns -> Next step.
- **Full review:** Decision ask, current state & evidence, judgment & options, conditions, and execution guardrails (omit empty sections).

Load on demand: presentation fields in [references/presentation_template.md](references/presentation_template.md), finding schema & priorities in [references/decision-and-review-contract.md](references/decision-and-review-contract.md), examples & probes in [references/good_bad_examples.md](references/good_bad_examples.md) and [references/interrogation_snippets.md](references/interrogation_snippets.md), and method provenance in [references/method-sources.md](references/method-sources.md).
