---
name: project-diligence
description: Use when evaluating whether a startup, new business, or investment direction holds up under independent verification of supply-demand, key assumptions, and exit criteria. Use metric-decision to verify whether specific numbers are trustworthy.
license: MIT
disable-model-invocation: true
---

# Project Diligence

**Language:** Respond in the user's language (English by default; respond in Chinese when the user writes in Chinese).

Separate three distinct lenses before evaluating any venture or new business: **Canvas** (self-check: does the model cohere?), **Pitch** (persuasion: why back it?), and **Diligence** (independent verification: is it actually worth the price?). Filling a canvas != investable; a coherent pitch != verified.

## Hard Rules

- **Verify perspective & stage first:** Clarify whether the user is deciding to build, preparing to pitch, or vetting someone else's deal, and whether the stage is **Idea, Validation, Scale, or Mature**.
- **Never treat assumptions as facts:** Empty boxes are fine; presenting untested assumptions as proven demand is fatal.
- **Reconcile mismatches as red flags, not fraud verdicts:** When numbers disagree (e.g., revenue vs invoices), flag the gap for independent verification—neither accept the claim nor declare fraud without proof.
- **Separate Reality, Projection, and Wish:** Paid transactions/delivery (reality), demand scaling (projection), and hoping it works (wish) must stay separate.
- **Respect specialist boundaries:** Defer legal, tax, and audit conclusions to qualified professionals. Use `metric-decision` to audit whether specific numbers or denominators are trustworthy.

## Stage-Gated Must-Answer Questions

| Stage | Must-Answer Core | Decisive Test |
| --- | --- | --- |
| **Idea** | Customer segment + value proposition | Does this group actually feel this pain, testable cheaply? |
| **Validation** | Value prop + channel + early revenue | Will people pay real money—not just give compliments? |
| **Scale** | Key activities + core resources + cost structure | Do unit economics and fulfillment hold up when volume multiplies? |
| **Mature** | Retention + revenue streams + cost structure | Are repeat purchase, margins, and moat still intact? |

## Supply-Demand, Diligence & Entry/Exit Criteria

1. **Trace the money & supply chain:** Who uses, who pays, who supplies, how they connect, and which layer captures value today—plus how long that edge survives once supply scales and substitutes appear.
2. **Weight diligence by stage:** Early stage -> team & problem; Growth -> unit economics & repeatability; Mature -> cash flow, balance sheet, moat, and governance. Most diligence ends not in "fraud" but in *"real business, wrong price."*
3. **Lock entry, continuation, and exit rules:** Before committing, state resources at risk, milestones, stop/pivot/exit triggers, and max tolerable loss. When already invested, evaluate against preset triggers (or define them now) to defeat sunk-cost bias. Before choosing "wait and see," name **what specific new info would flip the decision** and the cost of waiting.

## Output

Deliver: **perspective & stage -> must-answer questions & evidence status -> supply-demand & unit-economics gaps -> entry/continue/exit criteria & next verification**. Check live dated sources for current market/company figures; if unavailable, mark TBD—never fabricate numbers.

Load on demand: checklists & archetypes in [references/method-playbook.md](references/method-playbook.md), worked examples in [references/worked-examples.md](references/worked-examples.md), and external framework attribution in [references/sources.md](references/sources.md).
