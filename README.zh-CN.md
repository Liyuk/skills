[英文](README.md)

# Liyuk Skills（简体中文）

把工程判断、团队管理和沟通经验，变成可以直接调用的 AI 技能。

[快速开始](#安装与调用) · [常用指令](#常用指令) · [方法目录](#方法目录) · [更新记录](CHANGELOG.md) · [贡献方法](CONTRIBUTING.md) · [MIT 许可](LICENSE)

**不确定该从哪开始，就用 Ask Liyuk。** 整个仓库承载个人方法：规划、评审、指标、复盘、表达、经历自查、人际互动与日常选择。Ask Liyuk 帮你选路，各项技能完成具体任务。

当前版本 **0.7.0**：共二十一项技能。**全部二十一项技能的正文、`description`、客户端元数据与使用说明均已统一为精炼英文版，并内置语言自适应规则——用中文提问会自动用中文回答。** 五项工程技能迁自 [engineering-decision-skills](https://github.com/Liyuk/engineering-decision-skills)，两项人际技能同步自 [RelationForge](https://github.com/Liyuk/relation-forge)（v1.0.0，含 Fast Path / Deep Path 渐进式披露），其余从博客等素材提炼。本文件为中文版本，与 [英文 README](README.md) 对应；采用 [Agent Skills 文件格式](https://agentskills.io/specification)。

## 安装与调用

可以直接使用 Skills CLI 安装，或克隆仓库后按角色分组一键安装：

```sh
# 通过 Skills CLI 安装（支持 Claude Code / Codex / Cursor / Pi 等）
npx skills add Liyuk/skills --skill ask-liyuk -g -y
```

或者克隆后使用内置安装脚本按分组安装（`core`、`engineering`、`leadership`、`interpersonal`、`career` 或 `all`），加 `--link` 可软链接以便后续 `git pull` 自动更新：

```sh
git clone https://github.com/Liyuk/skills.git liyuk-skills
cd liyuk-skills
python3 scripts/install.py --bundle core --target claude --link
# 查看全部分组和技能：
python3 scripts/install.py --list
```

也可以手动复制单个技能目录：

**Claude Code：用 `/名称` 调用。**

```sh
mkdir -p ~/.claude/skills
cp -R skills/ask-liyuk ~/.claude/skills/
```

安装后输入：

```text
/ask-liyuk 我要把一个失败项目写进自评，但不知道先复盘还是先写。
```

如果通过本仓库的插件 marketplace 安装，则带插件前缀：`/liyuk-skills:ask-liyuk`。文件安装与插件安装的命名规则见 [Claude Code 官方说明](https://code.claude.com/docs/en/skills#choose-where-skills-load)。插件清单经过静态检查，客户端插件安装尚未逐一验证。

**Codex：用 `$名称` 调用。**

```sh
mkdir -p ~/.codex/skills
cp -R skills/ask-liyuk ~/.codex/skills/
```

```text
$ask-liyuk 我要把一个失败项目写进自评，但不知道先复盘还是先写。
```

Codex CLI/IDE 也可通过 `/skills` 选择技能；它是选择入口，不是将每项技能写成 `/名称`。[OpenAI 官方调用说明](https://developers.openai.com/blog/eval-skills#2-create-the-skill)

只安装 Ask Liyuk 时，它推荐方法与下一步；执行专项任务还需要复制对应目录。已安装同名旧技能时先检查版本并选择一个来源，避免覆盖自己的修改或装入重复入口。

## 第一次怎么用

例如你要评审一个技术方案，把方案材料接在 `/tech-review` 后；如果还没分清是要定位问题、选择投入还是审查方案，先问 `/ask-liyuk`。Codex 使用相应的 `$名称`。

下面是构造的输入示例，安装对应技能后可替换成自己的材料：

```text
/situational-leadership
成员维护现有服务很熟练，第一次负责数据迁移却判断不了回滚条件。
他愿意负责，目标和权限已清楚。我该补哪些指导，什么时候可以减少干预？
```

预期得到具体任务的判断依据、负责人要补的支持、成员继续负责的部分与调整信号。缺少资料时保留未知；输出仍需结合实际情况核对。

`ask-liyuk`、`distill-experience`、`project-diligence` 需要主动选择；其他方法可以在任务匹配时被发现。具体发现与调用以客户端实际能力为准。

## 常用指令

| 要做什么 | Claude Code 文件安装 | Codex |
| --- | --- | --- |
| 不知道该用哪个方法 | `/ask-liyuk` | `$ask-liyuk` |
| 评审已有技术方案 | `/tech-review` | `$tech-review` |
| 判断该指导、支持还是授权 | `/situational-leadership` | `$situational-leadership` |
| 把自己的经历蒸馏成方法 | `/distill-experience` | `$distill-experience` |
| 方案看似正确却没解决问题 | `/problem-location` | `$problem-location` |
| 刚进入陌生团队或业务 | `/new-context-onboarding` | `$new-context-onboarding` |
| 统筹多位负责人和团队 | `/manager-of-managers` | `$manager-of-managers` |
| 准备面试追问、整理候选人证据 | `/hiring-assessment` | `$hiring-assessment` |
| 主动判断新业务或创业项目 | `/project-diligence` | `$project-diligence` |

安装对应技能后，在指令后直接写问题或材料即可。Claude Code 插件安装时，以上 `/名称` 改为 `/liyuk-skills:名称`。

## 方法目录

下表以 Claude Code 文件安装的 `/名称` 展示；Codex 对应 `$名称`，插件调用需加上述前缀。

目录中的技能名称、核心判断与验证状态见下表。

<!-- skills-catalog:start -->

| 指令 / 技能 | 核心判断 | 改用 | 行为验证 |
| --- | --- | --- | --- |
| [/ask-liyuk](skills/ask-liyuk/SKILL.md) · Ask Liyuk · [使用说明](docs/skills/ask-liyuk.md) | 先识别要作的决定或交付物，只走当前需要的路径 | 入口做导航；具体判断由相应技能完成。 | 有限指令冒烟 |
| [/tech-planning](skills/tech-planning/SKILL.md) · 技术规划 · [使用说明](docs/skills/tech-planning.md) | 技术动作必须对应业务结果与能力缺口，并比较继续现状等选择 | 已有方案够不够支持决定，用tech-review。 | 本轮改动待行为重测 |
| [/tech-review](skills/tech-review/SKILL.md) · 技术方案评审 · [使用说明](docs/skills/tech-review.md) | 只报告有依据且会影响决定的问题，足够好可以通过 | 从空白选择投资用tech-planning，数字本身的可信度用metric-decision。 | 结构检查 |
| [/metric-decision](skills/metric-decision/SKILL.md) · 指标判断 · [使用说明](docs/skills/metric-decision.md) | 口径与可比性未确认前，指标变化不能直接充当成果或因果证据 | 它核对数字证据；较广方案审查用tech-review。症状还没形成可检验的问题用problem-location。 | 有限指令冒烟 |
| [/management-retro](skills/management-retro/SKILL.md) · 工程复盘 · [使用说明](docs/skills/management-retro.md) | 分清事实、解释与下一轮动作，不把事后解释写成根因 | 已有结论的表达用eng-reporting。症状或指责还没形成可检验的问题时先用problem-location。 | 本轮改动待行为重测 |
| [/problem-location](skills/problem-location/SKILL.md) · 问题定位 · [使用说明](docs/skills/problem-location.md) | 先让材料可被共同检查，再区分表层与底层；没有调查不宣布根因 | 指标口径与实验用metric-decision，多方权限死结用conflict-alignment，已完成工作的复盘用management-retro。 | 有限指令冒烟 |
| [/project-diligence](skills/project-diligence/SKILL.md) · 项目判断 · [使用说明](docs/skills/project-diligence.md) | 画布查自洽、路演是说服、尽调才独立验证；假设不能讲成事实 | 数字本身是否可信用metric-decision；法律与税务问题交专业人士。 | 有限指令冒烟 |
| [/eng-reporting](skills/eng-reporting/SKILL.md) · 工程汇报 · [使用说明](docs/skills/eng-reporting.md) | 先确定读者要作的决定，表达不能强化未知或补造收益 | 经历是否有证据用experience-review，原因未形成用management-retro。 | 本轮改动待行为重测 |
| [/experience-review](skills/experience-review/SKILL.md) · 项目经历 Review · [使用说明](docs/skills/experience-review.md) | 团队结果与个人贡献分开，材料缺口不等于没有能力 | eng-reporting组织表达，本技能检查经历与证据。面试官评估候选人用hiring-assessment。 | 本轮改动待行为重测 |
| [/distill-experience](skills/distill-experience/SKILL.md) · 蒸馏经验 · [使用说明](docs/skills/distill-experience.md) | 事实、解释与方法分开，明确确认只覆盖对应条件 | 已发生工程工作的学习用management-retro；这里还要形成方法。 | 本轮改动待行为重测 |
| [/new-context-onboarding](skills/new-context-onboarding/SKILL.md) · 新环境入场 · [使用说明](docs/skills/new-context-onboarding.md) | 信息不足不等于能力不足；先获取信息，再汇报，再要资源 | 选具体任务的支持方式用situational-leadership，与主管对齐预期用one-on-one。 | 有限指令冒烟 |
| [/person-deep-analysis](skills/person-deep-analysis/SKILL.md) · 人际深度解析 · [使用说明](docs/skills/person-deep-analysis.md) | 按材料形成有限解释，单一片段不能补成稳定人格 | 有具体付款、凭证或威胁风险用interaction-risk-analysis。 | 有限指令冒烟 |
| [/interaction-risk-analysis](skills/interaction-risk-analysis/SKILL.md) · 互动风险分析 · [使用说明](docs/skills/interaction-risk-analysis.md) | 行动保护不必等到证明恶意，效果和利益不能证明主观意图 | 一般人物或互动解读用person-deep-analysis。 | 有限指令冒烟 |
| [/conflict-alignment](skills/conflict-alignment/SKILL.md) · 冲突对齐 · [使用说明](docs/skills/conflict-alignment.md) | 同层资源权限死结停止重复说服，整理材料上升支持 | 怎样表达用conversation-preparation，是否答应用relationship-boundaries。二线在多个团队间取舍与授权用manager-of-managers。 | 有限指令冒烟 |
| [/conversation-preparation](skills/conversation-preparation/SKILL.md) · 沟通准备 · [使用说明](docs/skills/conversation-preparation.md) | 先澄清，再反馈，最后承诺；草稿和共识是不同状态 | 先判断能承担什么用relationship-boundaries。 | 本轮改动待行为重测 |
| [/one-on-one](skills/one-on-one/SKILL.md) · 1-on-1 对齐 · [使用说明](docs/skills/one-on-one.md) | 先有共同验收标准；纯资源问题可保留成员负责，权限缺口负责人介入 | 选指导、支持或授权方式用situational-leadership；通用谈话表达用conversation-preparation。刚进入新环境、需要先获取信息用new-context-onboarding。 | 有限指令冒烟 |
| [/situational-leadership](skills/situational-leadership/SKILL.md) · 情景领导力 · [使用说明](docs/skills/situational-leadership.md) | 同一个人按任务分别判断；能力投入与组织权限分开，支持随证据调整 | 整理谈话与双方预期用one-on-one；本项选择管理支持方式，不给人格或整体绩效等级。二线管理多位负责人的资源与授权用manager-of-managers。 | 有限指令冒烟 |
| [/relationship-boundaries](skills/relationship-boundaries/SKILL.md) · 关系与边界 · [使用说明](docs/skills/relationship-boundaries.md) | 介绍渠道与能力背书分开，拒绝不要求补偿性帮助 | 确定范围后，需要谈话草稿再用conversation-preparation。 | 本轮改动待行为重测 |
| [/gift-planning](skills/gift-planning/SKILL.md) · 送礼规划 · [使用说明](docs/skills/gift-planning.md) | 先确认需求再设计惊喜，未知偏好不靠身份标签填补 | 关系表达规划不自动购买、订票或联系别人。 | 有限指令冒烟 |
| [/manager-of-managers](skills/manager-of-managers/SKILL.md) · 管理管理者 · [使用说明](docs/skills/manager-of-managers.md) | 决定、责任和代价要一起落地；安全合规公平不能用结果交换 | 单个成员的任务支持用situational-leadership，面试证据用hiring-assessment；具体人事与法律处理交专业角色。 | 有限指令冒烟 |
| [/hiring-assessment](skills/hiring-assessment/SKILL.md) · 招聘评估 · [使用说明](docs/skills/hiring-assessment.md) | 反馈分事实、推断与偏好；潜力是开放假设，不是标签 | 候选人检查自己的经历用experience-review；不以受保护特征为评估依据。 | 有限指令冒烟 |

<!-- skills-catalog:end -->

来源、作者校准和行为验证分别展示。迁入不等于成熟；有限指令冒烟不等于效果证明。详细输入、产物与判断依据见各项使用说明。

每项技能仍可单独复制；Ask Liyuk 的组合路径按实际需求选择。只有导航入口时，它可以推荐下一步，但不能假装已执行未安装的方法。

## 为什么这样做

素材来自项目、博客、已有技能和成长问题。作者提供经验与校准，AI 帮助整理候选方法与检验反例。来源、事实与推断分别记录；缺少证据时保留缺口，避免把顺畅的表达当成可靠结论。

我们借鉴 Matt Pocock 的技能分层、导航和小能力组合。[设计分析](docs/research/2026-10-14-matt-skills-design.md)、[首版设计](docs/design/2026-10-14-v1-design.md)、[人际扩展](docs/design/2026-10-14-v0.2-social-design.md)和[方法细节补充](docs/design/2026-10-14-v0.3-depth-design.md)说明借鉴和取舍。[本轮入口与目录设计](docs/design/2026-10-14-v0.4-usability-design.md)及[书籍视角与资料范围](docs/research/2026-10-14-book-perspectives.md)记录新的补充。[v0.5博客方法蒸馏](docs/design/2026-10-14-v0.5-blog-distillation-design.md)说明新增五项方法及来源范围。[书籍识别能力与情景领导力](docs/research/2026-10-14-book-recognition-and-situational-leadership.md)说明当前证据与理论版本。没有复制 Matt 的技能正文。

## 验证与维护

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/validate_repo.py
.venv/bin/python scripts/sync_catalog.py --check
```

结构校验不证明模型行为有效。现有案例和本轮实际验证分别记录在 [v0.5验证报告](evals/reports/v0.5.md)（[v0.4记录](evals/reports/v0.4.md)、[人际扩展记录](evals/reports/v0.2.md)、[首版记录](evals/reports/v0.1.md)）；新增 expected_output 是检查标准，不是运行结果。来源固定版本与指纹见 [sources.json](catalog/sources.json)。

修改方法时补充能观察判断变化的案例。个人原始材料、公司内部信息和私人档案留在自己的工作区；公开贡献使用合成或明确可公开的材料。

项目修改采用 **分支 → 检查 → PR → 合并** 的同步方式。文档补充与修复也在对应 PR 分支提交；由维护者决定合并到 `main`。具体规则见 [PR 同步流程](docs/workflows/pr-sync.md)。

## 许可

仓库原创指令、代码和文档采用 [MIT License](LICENSE)。允许使用、修改、再分发与商用，复制或分发时须保留相应版权及许可声明；内容按现状提供，不作担保。条款以各包的LICENSE原文为准。[MIT标准文本](https://opensource.org/license/mit)

各技能包带有自己的LICENSE，独立复制时一并保留。迁入内容保留原始版权与来源；外部书籍、博客原文、框架图表及商标不因被引用而转为本仓库MIT授权，仍按各自条款处理。本项目提供原创方法适配与出处，不分发第三方全文。

内容许可与文件格式是两件事：开源许可用MIT，技能组织遵循Agent Skills规范；Claude Code与Codex的调用写法见上方安装说明。
