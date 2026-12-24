# Liyuk/skills、Matt Pocock Skills 与 pstack 横向对比调研（Discussion 报告草稿）

> **调研日期**：2026-12-24  
> **说明**：本文用于 GitHub Discussions 讨论与项目定位对照。仓库已开启 GitHub Discussions（`has_discussions: true`），但当前集成凭据无 `discussions: write` 权限，因此先通过本 PR 沉淀报告，维护者可直接复制发布至 [General Discussions](https://github.com/Liyuk/skills/discussions/new?category=general)。  
> **边界声明**：本报告仅基于三个仓库当前公开的 README、目录结构、许可文件与本仓库既有设计/调研文档进行事实对比，不构成对任一项目总体效果、生产效能或星标原因的实证结论。

---

## 一句话总结

三者虽然都采用 Agent Skills（`SKILL.md`）形态，但解决的是**三个不同层次的问题**：

- **`Liyuk/skills`（当前仓库）**：关注**工程决策、管理沟通、表达成长与人际风险判断**——帮助人“先想清楚问题、证据和边界”，而不是直接替人写代码。
- **`mattpocock/skills`（简称 Matt）**：关注**日常软件工程工作流与对齐**——用小而可组合的技能（`/grill-me`、`/to-spec`、`/tdd`、`/code-review` 等）让人保持对流程的控制权，减少“AI 没按我想的做”和代码熵增。
- **`cursor/plugins/pstack`（简称 pstack，作者 Lauren Tan / `@poteto`）**：关注**高严谨度代码交付与可验证并行**——通过单一主入口 `/poteto-mode` 路由 22 个执行 Playbook、24 条工程原则和多模型子代理，用“验证证据”和“最少但更高质量的代码”来压制 AI slop。

---

## 1. 基线快照（固定版本与公开体量）

| 维度 | `Liyuk/skills` | `mattpocock/skills` | `cursor/plugins` → `pstack` |
| --- | --- | --- | --- |
| 仓库 / 路径 | `Liyuk/skills` | `mattpocock/skills` | `cursor/plugins/tree/main/pstack` |
| 固定 Commit SHA | `51bf247`（v0.7.0） | `688f28b1` | `b4dd2233` |
| 许可证 | MIT | MIT（Copyright 2026 Matt Pocock） | MIT（Copyright 2026 Lauren Tan） |
| 公开热度（2026-12-24 查询） | 0 stars / 0 forks | ~356,472 stars / ~30,188 forks | `cursor/plugins` 主仓库 ~27,465 stars / ~3,001 forks |
| 技能目录数量 | **21** 个（平铺在 `skills/`） | `engineering/` **20** + `productivity/` **7** + `in-progress/` **9** + `misc/` **3**（另有 `deprecated/` 为空说明） | **60** 个目录（**36** 个操作技能 + **24** 个 `principle-*` 原则技能） |
| 附加运行时结构 | `catalog/skills.json` + 生成文档 + `evals/` 案例集 | 按生命周期分桶 + `GLOSSARY.md` / ADR / Issue Tracker 配置 | **22** 个 `poteto-mode` Playbook + **2** 个专用子代理（`poteto-agent`、`comment-sicko`） |
| 社区移植 / 生态 | 独立仓库，支持 Skills CLI 与 `scripts/install.py` 分组安装 | 支持 Claude Code / Codex / Copilot / Gemini CLI / `npx skills` | 官方面向 Cursor（含自动生成的 Claude Code `harness/pstack/`），另有社区移植（如 `pstack-claude`、`backnotprop/pstack`、`PickleBoxer/pstack`） |

> 注：本仓库在 2026-10-14 已有针对 Matt 旧版本（`49dd158d`）的设计分析文档：[2026-10-14-matt-skills-design.md](./2026-10-14-matt-skills-design.md)。上表反映的是 2026-12-24 查询到的最新主分支状态；pstack 的社区移植仓库因同步时机不同，技能数可能与官方 `cursor/plugins/pstack` 略有差异。

---

## 2. 核心维度对比

### 2.1 目标领域：判断与协作 vs 工程流 vs 高严谨交付

- **`Liyuk/skills`（21 项）**
  - 按 `catalog/skills.json` 分组：
    - 入口：`1`（`ask-liyuk`）
    - 工程判断：`6`（`tech-planning`、`tech-review`、`metric-decision`、`management-retro`、`problem-location`、`project-diligence`）
    - 表达与成长：`4`（`eng-reporting`、`experience-review`、`distill-experience`、`new-context-onboarding`）
    - 管理与组织：`2`（`manager-of-managers`、`hiring-assessment`）
    - 人际与日常：`8`（`person-deep-analysis`、`interaction-risk-analysis`、`conflict-alignment`、`conversation-preparation`、`one-on-one`、`situational-leadership`、`relationship-boundaries`、`gift-planning`）
  - **典型产出**：决策备忘、评审结论、指标口径核查、复盘结构、沟通草稿、候选人证据整理、关系边界判断。
  - **不做的事**：不直接修改业务代码、不跑 CI/压测/形式化验证、不替代专业法律/税务/人事意见。

- **`mattpocock/skills`**
  - **典型领域**：从模糊想法到可合并 PR 的日常编码与协作流程。
  - **代表技能**：
    - 对齐与建模：`grill-me`、`grill-with-docs`、`domain-modeling`、`to-questionnaire`、`wait-what`
    - 规划与分解：`to-spec`、`to-tickets`、`wayfinder`、`triage`、`prototype`
    - 实现与评审：`implement`、`implement-spec`、`tdd`、`diagnosing-bugs`、`code-review`、`improve-codebase-architecture`、`pr`、`retro`
  - **核心假设**：软件工程失败常源于“没对齐需求”、“缺少共享语言（Ubiquitous Language）”、“缺少反馈回路”和“模块太浅导致熵增”。

- **`cursor/plugins/pstack`**
  - **典型领域**：复杂代码库（百万行级）中的深度工程执行、排障、性能优化、重构、验证与自动化交付。
  - **代表技能与 Playbook**：
    - 主路由与帮手：`poteto-mode`（22 个 Playbook）、`poteto-help`、`setup-pstack`、`figure-it-out`、`automate-me`
    - 理解与追因：`how`、`why`、`reframe`、`recall`、`teach`、`blast-radius`
    - 并行与对抗评审：`architect`、`arena`、`swarm`、`interrogate`（跨模型找漏洞，只保留实跑证实的问题）
    - 验证与收口：`tdd`、`benchmark-checklist`、`create-verification-skill`、`create-formal-verification-skill`、`statechart`、`no-comments`、`no-prose`、`unslop`
    - 24 条内联索引原则（如 `laziness-protocol`、`attack-the-premise`、`subtract-before-you-add`、`prove-it-works`、`type-system-discipline`、`boundary-discipline` 等）
  - **核心假设**：没有质量约束的吞吐只是制造 AI slop；先让单个 Agent 足够深、能自证有效，才能放心地开多个并行 Agent（“fearless parallelism”）。

---

### 2.2 架构与调用机制

| 机制 | `Liyuk/skills` | `mattpocock/skills` | `cursor/plugins/pstack` |
| --- | --- | --- | --- |
| 主入口 | `/ask-liyuk`（只做导航和最少澄清，不替代具体方法） | `/ask-matt`（在 user-invoked 技能之间路由） | `/poteto-mode`（直接选择 Playbook 并编排子代理与技能）+ `/poteto-help` |
| 调用权限分层 | `explicit` **3** 项（`ask-liyuk`、`distill-experience`、`project-diligence`），`automatic` **18** 项 | 明确区分 **User-invoked**（编排层，不互相调用）与 **Model-invoked**（可复用纪律） | 以 `/poteto-mode` 为主入口；多数其他技能按步骤触发或手动点名；`/reframe` 等仅显式调用 |
| 双端策略字段 | 同时使用 `disable-model-invocation: true` 与 `policy.allow_implicit_invocation: false` | 同样采用显式/隐式双端约定（`Liyuk/skills` 正是借鉴了这一点） | 原生偏向 Cursor 插件约定，通过 `docs/harness/claude-code.md` 映射工具名与规则路径 |
| 状态保存位置 | 技能自包含；具体判断上下文在对话中，不强依赖仓库 Issue 状态机 | 工作区产物：`GLOSSARY.md`、ADR、Spec、Tickets、Issue Tracker（通过 `/setup-matt-pocock-skills` 一次性配置） | 模型配置规则（`pstack-models.mdc` / `pstack-models.md`）、决策轨迹 TSV（`/show-me-your-work`）、项目内生成的验证技能 |
| 复用与去重方式 | `shared/manifest.json` 单一源同步到各技能包，保证单项复制自包含 | 抽象基础原语（如 `grilling` 支撑 `grill-me`、`grill-with-docs`、`triage` 等） | 24 条 `principle-*` 独立成文件，并由 `poteto-mode` 内联索引供主对话与 `poteto-agent` 共同读取 |

---

### 2.3 模型假设、多语言与证据纪律

| 维度 | `Liyuk/skills` | `mattpocock/skills` | `cursor/plugins/pstack` |
| --- | --- | --- | --- |
| 模型绑定程度 | **模型无关**，纯指令与参考文档 | **模型无关**（README 强调 "work with any model"） | **强多模型编排**（`/setup-pstack` 为不同角色配置预算与模型，如代码/评审面板跨多个前沿模型） |
| 语言策略 | **English-first 提示词 + 中文提问自动中文回复**，并有中英双语 README | 英文为主 | 英文为主（另有 `/bro`、`/unslop`、`/technical-writing` 控制表达风格） |
| 证据与校准透明度 | **显式区分来源、作者校准与行为验证**：当前 `source-backed` **12**、`partial` **3**、`candidate` **5**、`not-applicable` **1**；验证状态为 `instruction-smoke` **13**、`needs-retest` **7**、`structure-only` **1** | 强调红绿重构、诊断闭环、两轴评审（Standards vs Spec）；技能成熟度通过目录分桶（稳定 vs `in-progress`）管理 | 强调运行时实证（`prove-it-works`、`blast-radius`、`interrogate` 只保留实跑证实的缺陷）、盲测 `eval` Playbook 与形式化验证 |
| 自动化 / 自治倾向 | **人做决定**：技能产出选项、证据缺口和草稿，不代发消息、不擅自定结论 | **人保有阶段控制权**：显式反对 GSD/BMAD/Spec-Kit 等“接管整个流程”的重框架 | **支持深度自治与并行**：提供 `autonomous-run`、`autopilot-full`、`autopilot-stack`、`babysit`、`shipping` 等过夜/并行交付剧本 |

---

## 3. 三者各自最适合什么场景？

| 场景 | 推荐首选 | 原因 |
| --- | --- | --- |
| 要不要做某个技术方案、指标变化可不可信、复盘怎么避免事后诸葛亮、如何准备 1:1 / 向上汇报 / 处理人际边界 | **`Liyuk/skills`** | 专门沉淀了决策、证据、沟通与组织/人际判断的边界，不把人类判断问题简化成写代码 |
| 日常开发功能、先通过追问对齐需求、维护 `GLOSSARY.md` 和 ADR、把需求拆成 ticket、用轻量的 TDD/评审保持可控 | **`mattpocock/skills`** | 结构清晰、控制感强、门槛低，不绑定特定模型或 Cursor 生态 |
| 复杂缺陷根因定位、性能瓶颈/CPU profile 分析、架构大重构、并发/状态机验证、多模型对抗评审、并行推进多个 PR | **`pstack`** | 工程执行与验证纪律极深，提供现成的 Playbook、子代理隔离与运行时证据要求 |
| **组合使用** | **决策用 Liyuk → 对齐与拆解用 Matt → 重执行与验证用 pstack** | 三者几乎不在同一个维度内卷：Liyuk 管“值不值得做、怎么和人协作”，Matt 管“怎么做对、保持共享语言”，pstack 管“怎么高质量做出来并证明没坏” |

---

## 4. 对 `Liyuk/skills` 的启发：该借鉴什么、不该照搬什么

### 值得借鉴（与本仓库目标一致）
1. **向 pstack 借鉴“可证伪 / 必须落到真实证据”的约束**：
   - 在 `problem-location`、`metric-decision`、`tech-review` 等技能里，继续强化“区分已观察事实、推断与未证实假设”，避免只靠文字把结论写得漂亮。
   - 借鉴 `pstack` 的 `no-prose` 思维（定期做指令去冗余与反例测试），保持技能简洁锋利，避免 `SKILL.md` 越写越肿。
2. **向 Matt 借鉴“共享语言与基础原语复用”**：
   - 当前本仓库已有 `shared/manifest.json` 单一源机制；后续如果方法数继续增长，可优先复用小原语（如“证据分层”、“边界核查”），而不是在每个技能里重复大段流程。
   - 保持本仓库对 Matt 的既有借鉴：显式/隐式双端调用策略、平铺清晰、用户保留控制权。
3. **继续放大 `Liyuk/skills` 的独有优势**：
   - 相比 Matt 与 pstack，本仓库目前**最独特的资产**是：
     - 覆盖**非代码层面的工程判断 + 管理沟通 + 人际风险**；
     - 显式标注 `author_calibration`（来源支撑 vs AI 候选）与 `behavior_validation`（结构检查 vs 烟测 vs 待重测），不把“结构校验通过”包装成“行为有效”；
     - English-first + 中文自动响应的双语体验。

### 不应照搬（会破坏仓库定位）
1. **不把 `Liyuk/skills` 改成编码 Playbook 仓库**：不需要复制 Matt 的 Issue 状态机、Changesets 复杂度，也不需要复制 pstack 的 `autopilot-full`、`worktree-cleanup`、多模型路由或 `poteto-agent` 包装层。
2. **不在缺乏真实行为验证时堆砌原则数量**：pstack 有 24 条 `principle-*` 是因为它们服务于同一套高频编码执行流和 `poteto-mode`；本仓库如果盲目增加抽象原则，只会稀释核心判断。
3. **不强绑特定宿主或模型**：保持模型无关与单项技能自包含（可独立复制安装），对不同客户端用户更友好。

---

## 5. 开放讨论问题（供 GitHub Discussions 跟帖）

1. **边界确认**：`Liyuk/skills` 是否继续严格保持在“判断、沟通、管理、成长、人际”领域，而在用户需要写代码/验证时仅做自然转交（或推荐 Matt / pstack），不自建编码工作流？
2. **验证补齐**：目前 21 个技能里有 `7` 个处于 `needs-retest`、`13` 个处于 `instruction-smoke`、`1` 个处于 `structure-only`。后续是否应参考 `pstack` 的盲测 `eval` 思路，优先对这 7 个待重测技能做真实案例对比？
3. **讨论沉淀方式**：仓库现已开启 Discussions，后续横向调研、设计权衡与方法校准讨论是否统一以 GitHub Discussions 作为讨论入口，并将定稿结论沉淀到 `docs/research/`？

---

## 6. 参考来源（固定基线）

- `Liyuk/skills`：`51bf247`（README、`catalog/skills.json`、`docs/research/2026-10-14-matt-skills-design.md`）
- `mattpocock/skills`：`688f28b1fffc493a91d0d92f4a41ec1a8a853194`（README、`skills/` 各目录、`LICENSE`）
- `cursor/plugins`（`pstack/`）：`b4dd22336193349fc85f21956cda8abb8e7ae0cb`（`pstack/README.md`、`pstack/skills/`、`pstack/skills/poteto-mode/playbooks/`、`pstack/agents/`、`pstack/LICENSE`）
