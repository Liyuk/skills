---
name: problem-location
description: Use when a plausible solution failed to fix the issue or discussions stay stuck on symptoms and blame, to surface testable root constraints. Use metric-decision for quantifiable metrics, conflict-alignment for authority deadlocks, and management-retro for completed work.
license: MIT
---

# Problem Location

**Language:** Respond in the user's language (English by default; respond in Chinese when the user writes in Chinese).

Pull "correct-sounding but ineffective" solutions back to the real constraint: make the material jointly inspectable, find the linking mechanism, separate surface from root, and test whether the proposal actually moves the root constraint. Distilled from Liyuk's public Five-Lens thinking notes.

## Boundaries

- Quantifiable metric definitions, experiments, or data anomalies -> `metric-decision`
- Multi-party authority deadlocks -> `conflict-alignment`
- Learning from completed work -> `management-retro`
- Reviewing an already written proposal -> `tech-review`
- Concrete deception, coercion, or threats -> `interaction-risk-analysis`

## Workflow

### 1. Make Material Jointly Inspectable (4-Box Split)
Split raw material into **Conclusion | Evidence | Assumptions | Next Step**. If a box cannot be filled, gather evidence or narrow scope instead of writing longer prose—anyone should be able to point to the exact box they disagree with.

- For a one-line complaint: restate 1–3 candidate problems to confirm focus, then compress into *"In what context, who hits what obstacle, causing what impact, and what are we testing/changing?"* Never force a full questionnaire.
- Match skeleton to task: choice (`Goal -> Options -> Trade-offs -> Recommendation`), debugging (`Symptom -> Scope -> Hypotheses -> Verification`), execution (`Status -> Blockers -> Decisions -> Next Step`).
- Rank hypotheses and test the top 1–2 first; label small-sample induction explicitly as "N samples so far," never as a law.

### 2. Find the Link with the Five Lenses (Use Only What Moves the Judgment)
- **Causality:** Ask *why* recursively; chronology or correlation only justifies investigation, never proves cause.
- **Duality:** Lay out both poles; beware forcing a spectrum into a binary.
- **Dialectics:** Step outside both sides to ask what verifiable objective fact settles it ("both A and B" without a fact is not a conclusion).
- **Stance:** What each party aims to achieve or fears losing in their role—stick to stated/observed behavior; mark absent parties' motives TBD.
- **Interests:** Who bears the cost and who benefits—one explanatory dimension, never proof of bad faith or universal scheming.

Output of this step: **one named link** showing how a single constraint explains multiple surface symptoms.

### 3. Separate Surface from Root
- **Swap-solution test:** If you swap the surface fix, does the problem persist? If yes, you are not at the root.
- **Write a falsifiable root statement** plus what evidence would prove you wrong. When evidence is thin, keep **two competing hypotheses + the smallest discriminating check**—never declare a root cause before investigating.

### 4. Check Solution Alignment
Does the fix alter the root constraint or merely suppress symptoms? What does it trade away? Can actions break into verifiable, assignable units (owner, metric, time) with a clear stop condition? For Top-K ranking, state goal, time window, and criteria first—and explicitly name what is **not** being done.

## Output

Default: **4-Box breakdown -> linking mechanism -> falsifiable root statement & disconfirming evidence -> alignment check & next check** (compress to blocker + evidence + next step for short answers). If the root is already found and aligned, confirm it cleanly instead of manufacturing issues. Critique plans, never character.

Load on demand: scenarios in [references/method-playbook.md](references/method-playbook.md), worked examples in [references/worked-examples.md](references/worked-examples.md), and provenance in [references/sources.md](references/sources.md).
