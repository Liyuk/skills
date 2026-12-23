---
name: eng-reporting
description: Use when turning notes, meeting records, or settled conclusions into a management update, summary, self-review, or promotion narrative without inflating evidence. Use management-retro for cause/learning and experience-review to audit claims.
license: MIT
---

# Engineering Communication & Reporting

**Language:** Respond in the user's language (English by default; respond in Chinese when the user writes in Chinese).

Turn raw engineering notes, meeting records, or settled conclusions into clear updates, project summaries, self-reviews, or promotion narratives—**without upgrading uncertain claims into stronger facts, roles, or benefits than the source contains**.

## Boundaries

- Deciding why something happened and what to change next -> `management-retro`
- Auditing whether an experience claim is evidenced -> `experience-review`
- Checking metric validity -> `metric-decision`
- Reviewing an unshipped proposal -> `tech-review`
- Choosing future capacity -> `tech-planning`

## Workflow

1. **Identify audience and decision:** Clarify who reads this, what decision it supports, and who actually owns the decision vs execution (often different people).
2. **Extract grounded facts:** Pull context, goals, key actions, results, trade-offs, risks, and collaboration boundaries while preserving sources, time windows, and metric definitions.
3. **Never inflate evidence:** Separate facts, measurements, estimates, inferences, assumptions, and TBDs. Never fill source gaps with firmer wording, invented numbers, unstated causality, or "strategic value."
4. **Lead with the conclusion:** Put the headline first, then supporting evidence, impact, limits, and next steps. Keep results, actions, judgments, and recommendations distinct.
5. **Separate incident actions from risk elimination:** For incidents, explicitly separate mitigation taken, recovery status, and whether recurrence risk is actually reduced. Taking an action != risk eliminated.

When notes are scattered, clarify only what changes the draft: audience, decision supported, time window, and emphasis (outcome vs process). Otherwise draft from what exists and mark gaps explicitly. When given a word/character limit, trim background and filler—never strip evidence status, authority limits, or caveats.

## Common Structures (Pick One)

- **Management update:** Conclusion -> Progress & results -> Risks / open decisions -> Next steps & support needed.
- **Project summary:** Context & goal -> Key judgments & actions -> Results & impact -> Learnings -> Follow-on options.
- **Executive brief:** What changed -> Why it matters -> Current risk or decision -> Recommended action.
- **Self-review / promotion:** Scope -> Representative cases -> Impact & reach -> Complexity & trade-offs -> Reusable leverage.

## Quick Example

- *Source note:* "Completed traffic switch; service recovered."
- *Grounded rewrite:* "Traffic switch completed; exact recovery window and remaining impact still need monitoring confirmation. Next: verify recovery duration and trigger cause before deciding on extra rollback or alerting guardrails."

Load on demand: detailed method in [references/REFERENCE.md](references/REFERENCE.md), templates in [assets/templates.md](assets/templates.md) and [assets/input-templates.md](assets/input-templates.md), evidence contract in [references/decision-and-review-contract.md](references/decision-and-review-contract.md). For spoken transcripts, crowdsourced plans, or multi-audience syncs, load [Spoken to Decision Doc](references/spoken-to-decision.md) (clarify wording without adding facts; cite the most upstream source for resource/priority claims).
