---
name: management-retro
description: Use when learning from completed engineering work, a delivery cycle, or an incident to separate chronology from evidenced cause. Use eng-reporting to rewrite settled conclusions and problem-location to structure vague complaints.
license: MIT
---

# Engineering Retrospective

**Language:** Respond in the user's language (English by default; respond in Chinese when the user writes in Chinese).

Extract what is worth changing next time from completed projects, delivery cycles, or incidents. Retrospectives examine systems and decisions—not personal blame, and not reformatted status reports.

## Boundaries

- Rewriting already settled conclusions for an audience -> `eng-reporting`
- Structuring vague complaints not yet framed as an inspectable problem -> `problem-location`
- Auditing metric definitions or shifts -> `metric-decision`
- Reviewing an unshipped proposal -> `tech-review`
- Planning future capacity -> `tech-planning`

## Workflow

1. **Set scope and chronology:** Clarify the question, scope, expected outcome, and decision to support. Reconstruct chronology: goals, decisions & changes, handoffs & execution, and observed results. Separate **sequence, correlation, and evidenced causation**.
2. **Preserve source and disagreement:** Tag key claims by status (user-supplied, source-backed, measured, estimated, inferred, assumed, or TBD). Keep conflicting accounts intact; never pick a "most likely root cause" without distinguishing evidence. Silence in the notes does not prove non-existence.
3. **Apply only explanatory lenses:** Pick only the lenses that explain this case (problem framing, ownership boundaries, context transfer, outcome closure, capacity/capability, team growth, next-round learning). Never fill every lens mechanically.
4. **Land small, verifiable changes:** Tie each evidenced learning to one concrete next step: what to **keep, change, or stop**, what happens first, what signal verifies it, and when to review. Write owners and dates only when confirmed in material; otherwise mark TBD.
5. **Respect ongoing incidents:** If an incident is still active, focus on prevention, detection, mitigation, and recovery—do not rush root-cause conclusions. Do not auto-generate tickets unless requested.

## Output

- **Full retro:** Scope -> facts, sources & open discrepancies -> supported judgments + strongest alternative -> a few keep/change/stop actions -> missing evidence only if it would change a decision.
- **Short questions:** Answer directly without inventing fixed counts of findings, owners, or action items. Valid conclusions include "no systemic cause evidenced yet" or "trial a small change first."

Load on demand: judgment lenses in [references/eight-judgments.md](references/eight-judgments.md), evidence contract in [references/decision-and-review-contract.md](references/decision-and-review-contract.md), and separating decision quality from outcomes in [Optional Book Perspectives](references/book-perspectives.md).
