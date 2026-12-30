<h1 align="center">TENOVA Midjourney V9 Director</h1>

<p align="center">
  <b>面向 Midjourney V9 的导演级智能体技能（Agent Skill）</b><br>
  Identity Consistency × Aesthetic Freedom　·　锁住人物，不锁住艺术
</p>

<p align="center">
  <a href="https://github.com/tomatoparkdao/tenova-midjourney-v9-director/releases"><img src="https://img.shields.io/badge/%E7%89%88%E6%9C%AC-1.4.0-1f6feb?style=flat-square" alt="版本 1.4.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF-MIT-2ea043?style=flat-square" alt="许可 MIT"></a>
  <a href="https://docs.midjourney.com/"><img src="https://img.shields.io/badge/%E6%A8%A1%E5%9E%8B-Midjourney%20V9-0969da?style=flat-square" alt="模型 Midjourney V9"></a>
  <a href="https://tenova.vorvi.cn"><img src="https://img.shields.io/badge/%E5%93%81%E7%89%8C-TENOVA-0f766e?style=flat-square" alt="品牌 TENOVA"></a>
  <a href="https://www.omniailab.cn"><img src="https://img.shields.io/badge/%E7%94%9F%E6%80%81-OmniAiLab-8957e5?style=flat-square" alt="生态 OmniAiLab"></a>
  <img src="https://img.shields.io/badge/%E5%85%BC%E5%AE%B9-Codex%20%7C%20WorkBuddy%20%7C%20Claude-0969da?style=flat-square" alt="兼容 Codex、WorkBuddy 与 Claude">
  <img src="https://img.shields.io/badge/%E9%AA%8C%E8%AF%81-%E7%A6%BB%E7%BA%BF%E6%A0%A1%E9%AA%8C%EF%BC%88S%EF%BC%89-d29922?style=flat-square" alt="验证等级 S：仅完成离线规则校验">
</p>

<p align="center">
  <a href="README.md">English</a>　·　<b>简体中文</b>
</p>

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>

**TENOVA Midjourney V9 Director** 是一套独立开发的第三方 Midjourney V9 智能体技能（Agent Skill）。它把 AI 智能体（Codex、WorkBuddy、Claude Code 或任何能读取 `SKILL.md` 的宿主）变成一个守规矩的视觉导演：**守住画面里是谁，其余部分不挡 Midjourney 的路。**

它的两条原则听起来矛盾，用起来却是一体两面：**人物身份是硬约束，视觉审美不是**。技能把约束只花在脸上——脸型、骨相、五官比例、真实年龄、辨识特征——把光影、色彩、构图、镜头、造型、氛围交给 Midjourney V9 的原生审美，除非你明确点名要求。经你授权后，技能还能通过具备浏览器能力的智能体，在你本人已登录的 Midjourney 网页会话里逐步完成整次创作，且每一次消耗 GPU 的提交前都会停下来向你确认。

| 项目 | 内容 |
|---|---|
| 技能调用名 | `tenova-midjourney-v9-director` |
| 显示名 | TENOVA Midjourney V9 Director |
| 版本 | 1.4.0 |
| 所属品牌 / 技术生态 | TENOVA 十全邀品策 / OmniAiLab |
| 开发者 | Mochiball |
| 许可 | MIT（见 [LICENSE](LICENSE)；上游与官方资料说明见 [SOURCE-LICENSE.md](SOURCE-LICENSE.md)） |
| 开源仓库 | <https://github.com/tomatoparkdao/tenova-midjourney-v9-director> |
| 发布包下载 | <https://github.com/tomatoparkdao/tenova-midjourney-v9-director/releases/latest> |
| 官方事实基线 | Midjourney 官方文档，2026-12-30 核验 |
| 验证等级 | **S —— 静态 / 离线校验通过**；浏览器操作验证（B）与真实出图验证（G）**未执行** |

---

## 目录

| # | 章节 | # | 章节 |
|---|---|---|---|
| 01 | 项目速览 | 12 | 工具适配：Codex、WorkBuddy、Claude |
| 02 | 这个技能是什么 | 13 | 人物参考图与人物通卡使用方法 |
| 03 | 核心创作理念 | 14 | 提示词与实际应用案例 |
| 04 | 核心功能 | 15 | 人物一致性质量验收机制 |
| 05 | Midjourney 模型版本支持情况 | 16 | 官方文档与研究来源 |
| 06 | 人物一致性解决方案 | 17 | 常见问题与已知限制 |
| 07 | 审美自由度机制 | 18 | 版本更新说明 |
| 08 | 三种创作模式 | 19 | OmniAiLab 生态与相关开源项目 |
| 09 | 浏览器自动化工作流 | 20 | 开发者、社区与商务合作 |
| 10 | 技能系统架构 | 21 | 开源协议与版权声明 |
| 11 | 安装及快速入门 | | |

---

## 01 · 项目速览

| 问题 | 简答 |
|---|---|
| 它做什么？ | 写、改、诊断 Midjourney V9 提示词；让人物在不同角度、服装、场景、风格下仍被认出来；做质量验收；经授权后，在你已登录的网页会话里走完 17 步创作流程。 |
| 给谁用？ | 需要持续运营同一角色的创作者（数字演员、短剧、品牌形象）、商业人像与产品视觉、建筑与室内表现、分镜概念，以及受够了"脸怎么抽都不像"的人。 |
| 它有什么不同？ | 它**不**用成堆的镜头、布光、画质词把 Midjourney 埋起来。它只施加保护身份和你的明确需求所必需的最小约束，其余交给 V9 自己的审美。 |
| 它拒绝什么？ | 绕过验证码或访问控制、替你登录、保存凭据或 Cookie、批量或无人值守生成、接第三方付费 API，以及承诺"100% 人物一致"。 |
| 怎么验证的？ | 只做了离线规则校验（**S**）：包校验器、参数校验器、94 条离线回归用例。本版本**没有**执行真实 Midjourney 出图（**G**）或浏览器会话（**B**）。 |
| 体积多大？ | 78 个文件，约 0.7 MB，全部是 Markdown、JSON 和两个仅用标准库的 Python 脚本；无依赖、无网络调用。 |

---

## 02 · 这个技能是什么

**它是一套规则与知识型技能，不是生成器。** 它不调用 Midjourney API，不包装第三方服务，也不自带模型。它给智能体的是判断力：该写什么、不该写什么、哪张参考图干哪件事、结果该查什么、什么时候该停。

| 它是 | 它不是 |
|---|---|
| 一套针对 Midjourney V9 的视觉导演规则手册，事实于 2026-12-30 对照官方文档核验 | Midjourney 官方产品、官方集成或官方背书的合作工具 |
| 一套人物一致性系统：资产模型、参考图角色分工、16 条攻略、100 分制验收 | 锁脸参数、生物识别比对或相似度打分 |
| 渐进式加载：`SKILL.md` 负责路由，深度内容放在 references | 每次对话都加载全部内容的 100 KB 提示词堆 |
| 给能操作浏览器的智能体的 Operator 协议，有明确授权与预算 | 无人值守机器人、队列脚本或验证码绕过工具 |
| 以 MIT 协议开源 | 对无许可证上游仓库的再分发（见第 21 节） |

---

## 03 · 核心创作理念：Identity Consistency × Aesthetic Freedom

| 层 | 谁决定 | 怎么处理 |
|---|---|---|
| **人物身份**——脸型、骨相、五官比例、真实年龄、个人特征、跨角度 / 跨光影 / 跨风格辨识度 | 本技能（硬约束） | 身份母版 + 3–5 个英文锚点 + 一句 `same person as image 1`；绝不擅自年轻化、过度美颜、改脸型、放大头或"网红化" |
| **其余视觉**——摄影美学、光影、色彩、构图、镜头语言、服装造型、发型妆容、场景设计、环境氛围、材质表现、视觉叙事、创意表达 | Midjourney V9（默认不约束） | 只用自然语言给意图；不写未点名的焦段、布光法、调色盘、胶片型号；不写 `masterpiece / 8K / hyperrealistic / ultra detailed`；不把 `cinematic` 当默认前缀；不统一套一种风格 |

> **人物身份属于硬性约束，视觉审美属于自由创作空间。**

两种失败被同等重视：一种是画面很漂亮但已经不像本人，另一种是"需求都写了"却把 Midjourney 的审美压成了千篇一律的模板。本技能的设计目标就是同时避开这两种失败。

---

## 04 · 核心功能

| 能力 | 你得到什么 | 所在位置 |
|---|---|---|
| **审美自由提示词引擎** | 按创作模式写提示词，带词数与参数预算；过度约束告警（`W_OVERSPEC`、`W_NO_MANY`） | `references/aesthetic-freedom.md`、`workflows/text-to-image.md`、`templates/prompt-templates.md` |
| **人物一致性引擎** | 8 个控制模块、Character ID 与 A01–A12 资产体系、A–J 十种参考图策略 | `references/character-consistency.md`、`workflows/character-consistency.md` |
| **V9 人物攻略库** | 16 条攻略（P01–P16），每条 13 个字段：适用任务、触发条件、所需参考图、排序、功能、网页步骤、英文模板、参数依据、失败表现、修复、验收、来源、验证状态 | `references/character-playbook.md` |
| **人物通卡解析** | T1–T7 类型识别 → 12 项身份属性 + 3–5 个锚点 → 无损裁切方案 → 按任务选图 | `references/character-card-parsing.md`、`templates/character-card-intake.md` |
| **精确人物替换** | 22 项保护清单锁住不该变的一切；6 类常见失败的修复对照 | `workflows/face-replacement.md` |
| **多角色隔离** | 8 条隔离规则、官方建议的角色拼板法、一次只换一个人 | `workflows/multi-character.md` |
| **影视连续性** | 10 个阶段、3 道闸门（身份 / 关键帧 / 资产）、重试预算、漂移修复阶梯 | `workflows/cinematic-continuity.md`、`workflows/identity-drift-recovery.md` |
| **Operator 会话** | 17 步浏览器工作流，含授权门、提交前确认、GPU 预算与停止条件 | `workflows/operator-session.md`、`docs/OPERATOR-ADAPTER.md` |
| **质量验收** | 人物专项 35 / 15 / 15 / 10 / 10 / 10 / 5 分制 + 6 条硬性不合格；非人物任务走通用验收 | `templates/character-quality-review.md`、`workflows/visual-quality-control.md` |
| **离线工具** | 包校验器与提示词 / 参数校验器，94 条回归用例，全部仅用 Python 标准库 | `scripts/`、`tests/` |

---

## 05 · Midjourney 模型版本支持情况

以下事实于 **2026-12-30** 对照 Midjourney 官方文档核验；官方没有说明的地方，技能会明确标注"未文档化"，不臆测。

| 项 | 本技能中的口径 |
|---|---|
| **V9**（2026-12-09 起为默认图片模型） | 主要目标版本。无需写 `--v 9`，除非要锁定版本；提示词上限 4,096 字符。 |
| **V8.2 Edit Model**（随 V9 一同更新） | 执行 V9 图片编辑：最多 4 张附件，首图决定画幅，不与 `--tile` 兼容，编辑结果不支持 Remix。 |
| **V8.1 / V8.2** | 仅作 `--hd`（V8.1+）与 `--tile x/y`（V8.X+）的版本背景，不是默认推荐。 |
| **V7 / V6** | 仅历史版本。`--oref/--ow` 属于 V7，`--cref/--cw` 属于 V6，绝不当作 V9 功能。 |
| **Niji** | 独立模型家族，不与 V9 提示词混用 `--niji`。 |

**V8.x / V9 已失效或不支持的参数**——校验器会直接拒绝并给出替代方案：

| 旧参数 | 最后可用版本 | 本技能的替代 |
|---|---|---|
| `--cref`、`--cw` | V6 | Edit Model 附件（最多 4 张）+ 身份指令 |
| `--oref`、`--ow` | V7 | 同上；Edit Model 没有参考权重参数 |
| `--quality`、`--q` | V6 及更早 | 不可用，移除 |
| `--turbo` | V6 及更早 | 用 Fast / Relax；低成本试错用 `--draft` |
| `::` 权重、多提示 | V6 及更早 | 自然语言提示词，一段一个意图 |
| `--stop`、`--sameseed`、`--uplight` | 已移除 | 无直接替代 |
| Retexture | 已移除 | 用 Edit Model 写修改指令 |
| `--tile` + Edit Model | 冲突 | 不支持同时使用 |

**技能内置的 V9 速查：** `--ar W:H`（最大 14:1，HD 下 4:1）· `--s 0–1000`（默认 100）· `--raw` · `--chaos 0–100` · `--no a, b` · `--seed` · `--sref` / `--sw 0–1000`（默认 100）· `--iw 0–3`（默认 1）· `--p` 个人化 · `--thinking` · `--draft` · `--hd` · `--tile x|y` · 4K Upscaler · Animate / Extend 视频（`--motion low|high`、`--raw`、`--loop`、`--end`、`--bs 1|2|4`）。完整矩阵见 `references/v9-parameters.md`、`references/version-compatibility.md`。

---

## 06 · 人物一致性解决方案

### 官方边界（Midjourney 实际提供的能力）

| 事实 | 说明 |
|---|---|
| V9 **没有锁脸参数** | Character Reference（`--cref/--cw`）止于 V6；Omni Reference（`--oref/--ow`）止于 V7。 |
| 唯一受支持的主路径是 **Edit Model 附件** | 最多 4 张图，首图决定画幅；配合修改指令说明"保留什么、改什么"。 |
| 没有参考权重参数，没有相似度指标 | 校验器与验收模板拒绝任何"一致性百分比"的说法。 |
| 官方措辞很克制 | Midjourney 只说更新后的 Edit Model "does a better job keeping faces and characters consistent between scenes"，并未承诺 100% 一致。 |
| 多视角角色板 | 官方建议先把多个视角合成到一张参考图里再上传。 |

### 本技能的方法（内部规则，明确不是官方功能）

- **资产体系**——`CHR-{项目}-{三位序号}` 加 12 个按需建立的资产槽：A01 原始真人母版、A02 正面特写、A03 45°、A04 侧面、A05 正面全身、A06 侧面全身、A07 背面全身、A08 三视图、A09 表情、A10 服装、A11 发型、A12 人物档案。**A01 是最高身份基准**，未经人工确认不得用 AI 图替换。
- **八项控制模块**——Identity Lock（身份锁定）、Anatomy Lock（头身比与结构）、Costume Lock（服装造型）、Composition Lock（构图姿势）、Lighting Match（光影融合）、Multi-character Separation（多人隔离）、Temporal Consistency（跨镜连续）、Identity Drift Recovery（漂移修复）。
- **参考图六类角色**（内部用途分类，不是官方六个上传入口）——Identity / Composition / Style / Lighting / Costume / Continuity。一图一职责，不凑满 4 张；身份只走 Edit 附件，风格只走 `--sref`。
- **漂移修复阶梯**——先判失败类型（身份、结构、服装、构图、光影、串脸），每轮只修一个模块；同类错误最多修 2 次，单图最多 3 轮，之后换策略或请人确认。
- **如实说明边界**——几张参考图加一句指令仍然是概率性编辑：一致性能提高，不能保证。

---

## 07 · 审美自由度机制

| 规则 | 内容 |
|---|---|
| **默认必须约束** | 只有人物身份特征，以及用户明确点名的内容（地点、服装、情绪、画幅、画面文字）。 |
| **默认不约束（13 项）** | 摄影美学 · 光影 · 色彩关系 · 艺术风格 · 镜头语言 · 服装造型 · 发型妆容 · 场景设计 · 环境氛围 · 材质表现 · 视觉叙事 · 创意表达 · 整体类型处理。 |
| **提示词预算** | 模式 A 25–60 词，模式 C 40–90 词，模式 B 不超过 120 词；用自然语言，不堆关键词。 |
| **参数预算** | 默认只写 `--ar`；`--raw` 仅在身份漂移、保真复现（模式 B）或用户要求时才加；`--s` 默认不动；`--no` 最多 3 个必要单词；若想加的参数达到 4 个以上，先删一个。 |
| **禁止的默认写法** | 不写 `masterpiece`、`8K`、`hyperrealistic`、`ultra detailed`；不把 `cinematic` 当默认前缀；不写未点名的焦段、光圈、布光图、调色盘、胶片型号；不把所有作品套进同一种风格。 |
| **验收立场** | 审美按"是否成立、是否自洽"来评，不按预设模板评。身份合格且画面优秀时，"我更喜欢暖一点的色"**不是**重新生成的理由。 |

`scripts/validate_parameters.py` 的过度约束检查会统计镜头 / 布光 / 调色修饰词和过长的 `--no` 列表并给出告警，但不会阻断提示词——因为用户明确点名要 85mm 质感时，就应该写进去。

---

## 08 · 三种创作模式

技能根据任务自动判定模式，并在回复首行写明，不会反复追问。

| 模式 | 何时采用 | 约束集 | 默认参数 |
|---|---|---|---|
| **A · 自由创作**（默认） | 没有目标底图，用户也没有点名具体视觉 | 只有身份 + 主题 / 情绪 / 叙事 | 只写 `--ar` |
| **B · 参考图复现** | 你提供了必须保留构图、姿势、光影、服装、场景和视觉效果的底图，同时要植入指定人物身份 | 底图里可见的一切锁定，只替换身份 | `--ar`、`--raw` |
| **C · 定向创作** | 你点名了具体要求（地点、服装、文字、风格、情绪），其余开放 | 身份 + 你点名的项，其余自由 | `--ar`（必要时再加 `--raw`） |

这三种模式描述的是**约束写多少**，与第 09 节的**执行模式**互不冲突：

| 执行模式 | 谁在网页上操作 | 何时使用 |
|---|---|---|
| **人工辅助**（默认） | 你本人。技能给提示词、参考方案、语义化步骤和验收标准。 | 随时可用，无需授权。 |
| **Operator 会话** | 智能体，在你已登录的会话内，且仅在明确授权后。 | 只在任务单填完、通过授权门并设定预算后。 |

---

## 09 · 浏览器自动化工作流

Operator 协议面向能够操作浏览器的智能体（例如 WorkBuddy 配合官方 `browser-use` 插件）。它不写死任何按钮坐标：每一步都靠页面状态、语义化控件名和预期结果来识别。它不替你登录、不读取或保存 Cookie、不绕过验证码或风控，也不接任何第三方付费 API。

### 17 步流程

| 阶段 | 步骤 | 闸门 / 产物 |
|---|---|---|
| **授权** | 01 在界面确认当前模型版本 → 02 读取任务并自动判定创作模式 | **G0 授权门**：任务单（`templates/operator-task-brief.md`），写明目标、身份源、点名改项、允许动作、预算与风险确认 |
| **方案** | 03 解析人物通卡 / 参考照片 → 04 读目标图与保护清单 → 05 选定攻略与参考图方案 → 06 选功能（Edit with prompt、Add、Select、Reframe、Style Reference、Inspiration） | 参考图编排表（`templates/reference-image-plan.md`） |
| **准备** | 07 按方案顺序上传参考图 → 08 按模式写最短的合规英文指令 → 09 设置最小参数 | 通过 `validate_parameters.py` 校验 |
| **提交** | 10 **提交前确认**：完整提示词、附件、预计 GPU 消耗 | 用户确认后才点发送 / Animate / 4K |
| **验收** | 11 等待候选 → 12 实际查看每张候选 → 13 人物专项验收（100 分表 + 6 条硬失败） | 验收单（`templates/character-quality-review.md`）；无法看图时标"待人工验收" |
| **修复** | 14 判定失败类型 → 15 每轮只改一处，且在预算内 | 同类错误 ≤ 2 次修复，单图 ≤ 3 轮 |
| **交付** | 16 只保存合格图（下载 + 保存提示词 / Seed / Job ID）→ 17 写报告与案例日志 | `templates/case-log.json` |

### 保护机制

| 机制 | 默认值 |
|---|---|
| 预算 | 探索 ≤ 2 次提交，正式 + 修复 ≤ 3 次提交，单任务 GPU ≤ 10 分钟 |
| 停止条件 | 预算用尽 · 出现验证码或风控 · 登录异常 · 页面与文档不符 · 合规问题 · 连续 2 次同类失败 · 用户叫停 |
| 停止后 | 降级为人工辅助，并如实说明发生了什么 |
| ToS 立场 | Midjourney 服务条款第 1 条限制自动化工具访问。Operator 只是用户本人在已登录会话内的低速、人在环辅助；技能**不声称获得官方许可**，每次报告都附带风险提示（`references/platform-compliance.md`）。 |

---

## 10 · 技能系统架构

```text
tenova-midjourney-v9-director/
├── SKILL.md                  # 硬规则、路由、输出契约、V9 速查（每次必读）
├── README.md · README.zh-CN.md
├── LICENSE · SOURCE-LICENSE.md · CONTRIBUTING.md · CHANGELOG.md · INSTALL.md
├── .gitignore · .gitattributes
├── references/   (22)        # 深度知识，按需加载
├── workflows/    (16)        # 分步流程，一类任务一个
├── templates/    (13)        # 提示词模板、验收单、JSON 结构
├── scripts/      (2)         # validate_skill.py、validate_parameters.py（仅标准库）
├── tests/        (10)        # 7 个机器可读套件 + 运行器 + 用例说明 + 报告
└── docs/         (4)         # 人物引擎说明、Operator 适配、升级报告、已知问题
```

**渐进式加载。** `SKILL.md` 正文控制在 20,000 字符以内，只放硬规则、路由表、输出契约和 V9 速查；一次典型任务只加载 1 个工作流加至多 2 个支撑文件。YAML `description` 控制在 1,024 字符以内，便于宿主仅凭元数据发现技能。

| 层 | 数量 | 作用 |
|---|---:|---|
| `references/` | 22 | 模型事实、参数矩阵、人物引擎、攻略库、通卡解析、审美自由、合规、来源 |
| `workflows/` | 16 | Operator 会话、人物一致性、人物替换、多人物、影视连续性、漂移修复、文生图、图像编辑、商业摄影、建筑室内、分镜、图生视频、网页操作、通用质检 |
| `templates/` | 13 | 任务单、通卡解析单、参考图编排单、18 个电影模板、验收单、案例日志与资产 JSON |
| `scripts/` | 2 | 包校验器（结构、引用、规则覆盖、开源卫生）与提示词校验器 |
| `tests/` | 10 | 7 个套件共 94 条离线用例 + 用例说明 + 回归报告 |

---

## 11 · 安装及快速入门

前置条件：一个能读取 Agent Skills（`SKILL.md`）的宿主；可选 Python 3.10+ 用于运行校验脚本。不需要 API Key、MCP 服务、付费插件或本地 GPU。

```bash
# Codex（全局技能目录）
git clone https://github.com/tomatoparkdao/tenova-midjourney-v9-director.git \
  ~/.agents/skills/tenova-midjourney-v9-director

# WorkBuddy（用户级）
git clone https://github.com/tomatoparkdao/tenova-midjourney-v9-director.git \
  ~/.workbuddy/skills/tenova-midjourney-v9-director

# Claude Code
git clone https://github.com/tomatoparkdao/tenova-midjourney-v9-director.git \
  ~/.claude/skills/tenova-midjourney-v9-director
```

也可以从 [最新 Release](https://github.com/tomatoparkdao/tenova-midjourney-v9-director/releases/latest) 下载 `tenova-midjourney-v9-director-v1.4.0.zip`，解压后把整个 `tenova-midjourney-v9-director/` 文件夹复制到上述任一目录。**必须整目录复制**——`references/`、`workflows/`、`templates/`、`scripts/`、`tests/`、`docs/` 要和 `SKILL.md` 一起带走。然后重新打开会话。Windows 步骤与排查见 [INSTALL.md](INSTALL.md)。

**自检**

```bash
python scripts/validate_skill.py      # 预期：PASS，0 error，0 warning
python tests/run_offline_tests.py     # 预期：94/94 offline cases PASSED
```

**第一次可以这样说**

```text
这是我的演员通卡。后面五个场景都保持同一个人，先给我提示词和参考图方案。
```

```text
把图一的人换成图二里的女生，姿势、服装、背景和光都保留。
```

```text
三个人合影总是串脸，怎么分层做才对？
```

```text
这张替换结果比原图更不像她了，最小修复该怎么改？
```

```text
`cat::2 dog::1 --q 2 --cref https://...` 这条旧提示词在 V9 还能用吗？帮我迁移。
```

---

## 12 · 工具适配：Codex、WorkBuddy、Claude

| 工具 | 如何加载技能 | 浏览器能力 | 建议执行模式 |
|---|---|---|---|
| **Codex** | 全局 `~/.agents/skills/` 或 `~/.codex/skills/`，或项目级 `.agents/skills/`；用 `/skills` 或 `$tenova-midjourney-v9-director` 调用 | 默认没有原生浏览器工具 | 人工辅助（默认）；接入浏览器工具后才可用 Operator |
| **WorkBuddy** | 用户级 `~/.workbuddy/skills/` 或项目级 `.workbuddy/skills/`；会出现在技能列表里 | 官方 `browser-use` 插件，DOM 语义优先 | 人工辅助，或 Operator（需任务单与预算） |
| **Claude Code** | `~/.claude/skills/` 或项目级 `.claude/skills/`；用 `/tenova-midjourney-v9-director` 调用 | 取决于所接工具 | 人工辅助 |
| 其他宿主 | 从技能目录读取 `SKILL.md` | 不假设具备 | 人工辅助 |

**Operator 开跑前的 30 秒能力自检：** 宿主能否以语义方式读取浏览器 DOM 或页面文本？用户是否已在这个浏览器里登录 Midjourney？任务单是否填完？任何一项为"否"，就留在人工辅助。完整适配说明见 `docs/OPERATOR-ADAPTER.md`。

---

## 13 · 人物参考图与人物通卡使用方法

| 输入类型 | 是什么 | 怎么用 |
|---|---|---|
| **T1** 单张清晰人像 | 一张脸、光线均匀、无重度滤镜 | 最低限度的可用身份参考 |
| **T2** 多角度人像组 | 同一人、多个角度 | 首选：正面 + 45° + 侧面；挑 1–2 张，不要全上 |
| **T3** 全身组图 | 正面 / 侧面 / 背面全身 | 头身比是关键；全身母版排第一张 |
| **T4** 三视图拼板 | 一张图里含正 / 侧 / 背 | 先无损裁切成独立槽位再用 |
| **T5** 表情板 | 同一人、多种表情 | 保留表情范围，不作身份母版 |
| **T6** 服装 / 发型参考 | 只有服装或发型、没有抢镜的脸 | 只用于 Costume Lock，绝不当身份源 |
| **T7** AI 生成通卡 | 看起来很精致的角色设定板 | 未经人工确认**不能**当母版，也不能替换 A01 |

**通卡使用规则：** 把通卡解析成 12 项身份属性加 3–5 个短英文锚点；裁切时不重采样、不拉伸、不加美颜；上传他人照片前先确认授权或肖像权利；宿主无法看图时，把解析结果标为"待人工验收"，不得编造属性。侧面照和服装参考是可选项，资产按需建立，不必一次铺满。

---

## 14 · 提示词与实际应用案例

以下示例用于说明技能的输出格式，是**符合规则的提示词写法**，不是真实生成结果——本版本没有执行真实 Midjourney 生成。

**模式 A · 自由创作**（身份 + 意图，28 词，只写 `--ar`）

```text
Keep the woman from image 1 exactly as she is — same face shape, features and age.
Place her in a quiet morning market, calm and curious. --ar 4:5
```

**模式 B · 参考图复现**（锁定底图，替换身份，`--raw` 有明确理由）

```text
Keep image 1's composition, pose, camera angle, light and wardrobe.
Replace only the person with the woman from image 2; preserve her face shape, features and age. --ar 4:5 --raw
```

**模式 C · 定向创作**（身份 + 用户点名项）

```text
The same woman as image 1, same face shape, features and age, standing on a rooftop at blue hour,
wearing a red coat, looking off-camera. --ar 3:4
```

**Edit Model 修复**（一条指令只改一处，其余显式保留）

```text
Replace only the coat with the one from image 3. Keep the face, hair, pose, background and light unchanged.
```

**模式 A 下技能故意不写的东西：** `85mm`、`f/1.4`、`three-point lighting`、`teal and orange`、`Kodak Portra`、`masterpiece`、`8K`、`hyperrealistic`、`cinematic`。如果你点名要它们，它们就变成模式 C 的点名项，会被写进去。

更多模板：`templates/prompt-templates.md`（T0 自由模板、T1–T9 定向模板）、`templates/cinematic-prompt-templates.md`（18 个用于模式 B/C 与漂移修复的模块化英文模板）、`references/character-playbook.md`（16 条攻略）。

---

## 15 · 人物一致性质量验收机制

**人物专项验收——100 分**（`templates/character-quality-review.md`；不适用项按权重重算）

| 维度 | 权重 |
|---|---:|
| 身份——仍然是同一个人 | 35 |
| 面部结构与头身比 | 15 |
| 摄影光影融合 | 15 |
| 构图与姿势 | 10 |
| 服装、发型、道具 | 10 |
| 真实感与材质 | 10 |
| 跨镜头连续性 | 5 |

**6 条硬性不合格——命中任何一条，不论总分多少都判不合格：** 明显不是指定的人；多人画面角色混淆；五官严重变形；头身比异常；光影明显不融合；模式 B/C 中点名的视觉设计被擅自改动。

| 情形 | 判定 |
|---|---|
| 身份不合格，但画面非常漂亮 | **不合格**，不交付。 |
| 身份合格、画面优秀，只是你个人更喜欢另一种色调或镜头 | **合格**，不因口味重生成。 |
| 身份合格，但有技术缺陷或点名要求未达成 | 该项不合格，只修该项 |
| 三轮之后仍不合格 | 停止，如实说明失败类型，提出换策略；绝不宣称"人物已锁定" |

**本仓库使用的验证等级**

| 等级 | 含义 | 1.4.0 状态 |
|---|---|---|
| **S** | 静态 / 离线校验：包结构、提示词规则、文档覆盖 | **已执行——94/94 用例通过，校验器 PASS（0 error，0 warning）** |
| **B** | 在真实已登录的 Midjourney 会话中做浏览器操作验证 | **未执行** |
| **G** | 真实出图并做视觉验收 | **未执行** |

---

## 16 · 官方文档与研究来源

| 来源 | 用途 |
|---|---|
| <https://docs.midjourney.com/hc/en-us/> | 主要事实来源：参数、版本、网页界面、Edit Model |
| <https://docs.midjourney.com/docs/version> · <https://docs.midjourney.com/docs/parameter-list> | V9 状态、参数范围与默认值 |
| <https://docs.midjourney.com/docs/edit-model> · <https://docs.midjourney.com/docs/modifying-your-creations> | Edit 附件、Select / Reframe / Add、4K Upscaler |
| <https://docs.midjourney.com/docs/prompt-basics> | 提示词长度与文字渲染 |
| <https://docs.midjourney.com/docs/terms-of-service> · <https://docs.midjourney.com/docs/community-guidelines> | 自动化与内容规则 |
| <https://www.midjourney.com/updates> | V9 发布与网页改版说明 |
| 社区与创作者来源 | 方法启发，按来源、日期、版本与可信度分级记录于 `references/creator-methodology.md` |

带核验日期的完整链接清单见 `references/official-sources.md`。官方文档版权归 Midjourney, Inc. 所有；本仓库只引用简短的事实性结论，不复制官方文档原文。

---

## 17 · 常见问题与已知限制

**常见问题**

| 问题 | 回答 |
|---|---|
| 能保证每次都一模一样吗？ | 不能。V9 没有锁脸参数。技能提高成功率并给出如实判定，但一致性始终是概率性的。 |
| 每个人物提示词都要加 `--raw` 吗？ | 不要。只在身份漂移、保真复现（模式 B）或用户要求时加；默认把审美留给 V9。 |
| 它能替我登录 Midjourney 并生成吗？ | 只能在你已登录的会话中、由具备浏览器能力的宿主、在你填完任务单之后。否则只做人工辅助。 |
| 为什么它拒绝 `--cref` 或 `--oref`？ | 它们是 V6、V7 的功能，V8.x/V9 不支持。请用 Edit Model 附件。 |
| 没有 API Key 能用吗？ | 能。它完全不调用 API，只面向公开网页界面（人工操作，或经你授权的浏览器会话）。 |
| 可以商用吗？ | 技能本身是 MIT 协议。你的 Midjourney 订阅条款、图片权利与人物授权仍需自行负责。 |

**已知限制**

- **B 与 G 验证未执行。** 94 条离线用例证明的是规则、提示词语法与文档覆盖，不证明画面质量，也不证明 17 步在今天的真实界面上可用。
- **网页界面变化频繁。** 技能按语义定位控件（"Edit with prompt"、"Attachments"、"Settings"）；界面不符时会停下来询问，而不是猜坐标。
- **攻略 P01–P16 处于 S 级。** 来源是官方文档与创作者实践；真实成功率要等案例日志积累后才能评估。
- **过度约束检查基于关键词。** 可能误报用户点名的镜头或布光词，且只告警不阻断。
- **通卡解析需要视觉能力。** 不支持图像输入的宿主必须把解析标为"待人工验收"。
- **官方未说明的地方只标注、不填补。** Midjourney 没有文档化的行为统一记在 `docs/KNOWN-ISSUES.md`。

---

## 18 · 版本更新说明

完整历史见 [CHANGELOG.md](CHANGELOG.md)。

| 版本 | 日期 | 主要内容 |
|---|---|---|
| **1.4.0** | 2026-12-30 | 品牌标准化与开源发布：正式名称 **TENOVA Midjourney V9 Director**、中英文 README、MIT 许可、贡献指南、仓库卫生检查、GitHub Release 安装包 |
| 1.3.0 | 2026-12-30 | 审美自由度增量：Identity Consistency × Aesthetic Freedom、三种创作模式、提示词 / 参数最小预算、过度约束告警 |
| 1.2.0 | 2026-12-30 | Operator 增量：17 步浏览器会话、授权门、提交前确认、攻略库 P01–P16、人物通卡解析 |
| 1.1.0 | 2026-12-30 | 人物一致性引擎：8 个模块、A01–A12 资产、18 个英文模板、100 分验收、漂移修复 |
| 1.0.0 | 2026-12-30 | 基于官方核验事实的 V9 重构：参数矩阵、旧参数清理、导演提示词引擎、校验脚本 |

---

## 19 · OmniAiLab 生态与相关开源项目

**TENOVA 十全邀品策**——融合商业策略、品牌美学、空间体验与 AI 创新能力的商业服务品牌。<https://tenova.vorvi.cn>

**OmniAiLab**——AI 创作、智能体与专业工作流生态。<https://www.omniailab.cn>

同一开发者账户下已开源的项目（2026-12-30 经 GitHub 实际仓库核验）：

| 项目 | 简介 | 许可 |
|---|---|---|
| [omniailab-ai-director](https://github.com/tomatoparkdao/omniailab-ai-director) | 影视级全流程 AI 导演 Skill：从剧本解析到成片交付，含导演 / 摄影 / 布光 / 美学决策层 | MIT |
| [omniailab-ai-architect](https://github.com/tomatoparkdao/omniailab-ai-architect) | 建筑与室内设计全流程 Skill：从任务书到施工图深度图纸与三维模型 | MIT |
| [registered-architect](https://github.com/tomatoparkdao/registered-architect) | 面向注册建筑师的规范决策 Skill：先定司法辖区，再给可追溯的条文核验 | MIT |
| **tenova-midjourney-v9-director**（本仓库） | 以人物一致性与审美自由为核心的 Midjourney V9 视觉导演 Skill | MIT |

如果这套工作流帮你少抽了几次卡，欢迎给仓库点个 Star、提 Issue、分享案例，或加入社区。

---

## 20 · 开发者、社区与商务合作

| 渠道 | 地址 |
|---|---|
| 开发者 | Mochiball · <https://github.com/tomatoparkdao> |
| 品牌 | TENOVA 十全邀品策 · <https://tenova.vorvi.cn> |
| 技术生态 | OmniAiLab · <https://www.omniailab.cn> |
| Threads | <https://www.threads.com/@mochiballai> |
| X | <https://x.com/BinlyYap29649> |
| Discord | <https://discord.gg/vdgTEpXMh3>（OmniAiLab 社区） |
| 邮箱 | <yapbinglam@gmail.com> |
| 微信 | `iMarsPro` |
| Issue | <https://github.com/tomatoparkdao/tenova-midjourney-v9-director/issues> |

**你可以怎么参与：** 觉得有用就点个 Star · 把 Bug 或过时的 Midjourney 事实提成 Issue · 分享真实案例（提示词、模式、失败点、修复方法）· 贡献攻略条目或离线测试用例 · 加入 Discord 做技术交流 · 通过邮箱或微信联系培训、咨询与商务合作。

---

## 21 · 开源协议与版权声明

本仓库以 **MIT License** 发布——全文见 [LICENSE](LICENSE)。你可以自由使用、修改与再分发（含商用），只需保留版权与许可声明。

- **版权：** `Copyright (c) 2026 TENOVA 十全邀品策 × OmniAiLab (developer: Mochiball) — https://tenova.vorvi.cn`
- **上游署名：** 本项目最初是对 [`pbotsaris/midjourney-skill`](https://github.com/pbotsaris/midjourney-skill)（V8.2）所涉主题的 V9 重构。该仓库**未声明任何许可证**，因此本仓库不复制、不再分发其中任何文本或代码；当前技能是对照 Midjourney 官方文档独立重写而成。上游署名保留在 [SOURCE-LICENSE.md](SOURCE-LICENSE.md) 中，仅作致谢，不代表其背书。
- **无官方关联：** 本项目是独立第三方技能，**不是** Midjourney 官方产品，与 Midjourney, Inc. 无关联、未获其认可或赞助。"Midjourney" 仅作描述性使用。
- **你的责任：** 你需自行确认所上传人物照片的权利、遵守 Midjourney 订阅条款，并在发布任何生成结果前进行人工复核。

---

<p align="center">
  <a href="README.md">English</a>　·　<b>简体中文</b>
</p>

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
