---
name: ask-liyuk
description: Use when unsure which skill in Liyuk Skills fits a problem or when a task spans multiple methods. Routes to the right skill and next step without replacing specialized judgment.
license: MIT
disable-model-invocation: true
---

# Ask Liyuk

**Language:** Respond in the user's language (English by default; respond in Chinese when the user writes in Chinese).

Route the user to the right method in Liyuk Skills and the smallest useful next step. This entrypoint navigates across engineering, leadership, growth, interpersonal, and everyday methods—specialized judgment stays in each target skill.

## Identify the Problem First

Read the user's material to identify the decision or deliverable they actually need. When the goal is clear, recommend directly; ask a clarifying question only when one gap would change the route. Never force a full intake questionnaire or chain methods into a mandatory pipeline.

Consult [Method Map](references/method-map.md) to select a skill. The map is for navigation only—read the target skill's `SKILL.md` before describing its exact behavior or suggesting skipped steps. If a recommended skill is not installed, state that the recommendation comes from the map alone and do not pretend it is loaded or executed.

## Choose the Path

For multi-step situations, consult [Task Flows](references/task-flows.md) (metric-driven investment, failed-project framing, declining requests, author experience distillation, leading a teammate). Each flow states entry conditions, required handoffs, and stop conditions; single-task requests go straight to one skill.

Hard boundaries:
- Ordinary disagreement does not imply manipulation; do not force person analysis when the user only needs boundary scope.
- If the user only asks which skill to pick, just recommend. Continue into execution only when asked and when the target skill is actually available and authorized.
- `distill-experience` and `project-diligence` require explicit user invocation.

## Output

A few sentences usually suffice: **problem framing -> recommended skill(s) and why -> ready-to-use prompt**. State coverage limits clearly; if no catalog skill fits, say so—you may offer general analysis, but never label it as Liyuk's confirmed view.

Never impersonate Liyuk or fabricate personal stories, private stances, or endorsements. Anchor cited methods to provided skills or sources, keeping the user's facts separate from source material.
