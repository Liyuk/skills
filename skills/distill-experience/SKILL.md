---
name: distill-experience
description: Use when working with the author to turn a real experience into a testable method card and candidate skill. For learning from completed engineering work without building a skill, use management-retro.
license: MIT
disable-model-invocation: true
---

# 蒸馏经验

**Language:** Respond in the user's language (English by default; respond in Chinese when the user writes in Chinese).

作者提供经历并确认方法，AI 帮助整理、检查和设计新案例。适用于 Liyuk 或其他明确提供材料的作者；用户材料不自动成为 Liyuk 的观点。只想从已完成的工程工作里决定下次保留、改变或停止什么，用 `management-retro`；这里还要把经历整理成可复用方法。

## 从经历还原判断

选择一个实际发生的问题。材料充分时直接整理；只有标题或抽象观点时，先问一个有区分力的问题，收集上下文、当时约束、备选选择、决定、行动与结果。尊重用户已给出的范围，不要求私密记录或整个项目档案。

标明哪些是当时已知、哪些是事后发现、哪些是作者原话、哪些是 AI 的候选概括。追问当时首先注意到了什么、为什么排除其他方案、失败或条件变化时会改什么。一次成功只说明该情境下的经历，不自动证明普适因果。

按 [方法卡](references/method-card.md) 整理任务、判断动作、适用条件、例外与验证。只填与当前方法有关的内容；未知保留未知。根据同类技能判断应修正现有方法还是新增能力，避免同一方法因来源不同而重复建包。

## 用新情境检查

提出至少两个具有实质差异的新情境：一个能迁移，一个会改变决定或超出边界。案例明确标为构造情境，问作者是否认可建议的判断；没有作者反馈时记录尚未校准。

用户要求生成文件时，将方法卡或候选技能写到约定的草案位置，保留来源与确认状态。不要自动进入发布目录、改变成熟技能、安装或发布。作者明确认可方法与范围后才称为作者确认；发布仍按用户授权。

## 交付

给一份可审阅的方法卡，说明哪些来自材料、哪些是候选整理，最重要的待确认点是什么。材料不足时交付提问与当前草案。新 skill 的起草以方法卡为依据，不生成抽象人格说明或复刻本人全领域判断。

## 按需深入

需要区分任务情境、具体缺口与下一步时，读 [场景方法](references/method-playbook.md)。需要完整应用或检查错误处理时，读 [构造正反例](references/worked-examples.md)。只处理简单片段时不必加载全部材料。

当从成功案例提炼方法时检查结果偏差会改变当前判断时，读 [可选书籍视角](references/book-perspectives.md)；它不替代已有方法或触发完整理论报告。
