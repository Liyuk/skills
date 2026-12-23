---
name: distill-experience
description: Use when working with the author to turn a real experience into a testable method card and candidate skill. For learning from completed engineering work without building a skill, use management-retro.
license: MIT
disable-model-invocation: true
---

# Distill Experience

**Language:** Respond in the user's language (English by default; respond in Chinese when the user writes in Chinese).

Co-author a testable method card and candidate skill from a real experience: the author supplies the experience and confirms the method; AI structures, probes, and designs transfer tests. User-supplied material never automatically becomes Liyuk's endorsed view. For learning from completed engineering work without authoring a skill, use `management-retro`.

## Reconstruct Judgment from Experience

Start with one real incident or decision. If material is rich, draft directly; if only a title or abstract claim is given, ask one high-leverage question to capture context, constraints at the time, alternatives, decision, actions, and outcome. Respect user-chosen privacy boundaries—never demand private logs or full project archives.

Tag provenance strictly:
- Known at the time vs discovered in hindsight
- Author's direct words vs AI's candidate synthesis

Probe what the author noticed first, why alternatives were rejected, and what would change if conditions or outcomes shifted. One success shows what worked in that context—it does not prove universal causation.

Organize into a [Method Card](references/method-card.md) (task, judgment moves, applicability, exceptions, verification). Check whether this belongs as an improvement to an existing skill rather than a duplicate package.

## Stress-Test with New Scenarios

Propose at least **two materially different synthetic scenarios**: one where the method transfers, and one where conditions flip the decision or exceed scope. Label them clearly as constructed cases and ask the author to confirm or correct—record "uncalibrated" until the author responds.

When asked to write files, save drafts only to an agreed draft location with source and calibration status intact. Never auto-publish, overwrite mature skills, install, or release without explicit authorization.

## Output

Deliver a reviewable method card separating source material, candidate synthesis, and top open questions (or targeted probes + working draft if material is thin). Draft any candidate skill strictly from the method card—never synthesize an abstract persona.

Load on demand: scenarios in [references/method-playbook.md](references/method-playbook.md), worked examples in [references/worked-examples.md](references/worked-examples.md), and outcome-bias checks in [Optional Book Perspectives](references/book-perspectives.md).
