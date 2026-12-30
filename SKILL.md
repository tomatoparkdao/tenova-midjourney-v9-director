---
name: tenova-midjourney-v9-director
description: "TENOVA Midjourney V9 Director（OmniAiLab）：当用户要做 Midjourney V9 出图、写/改/诊断提示词、核验 V9 参数与版本兼容性、做人物一致性（数字演员、频道/换装/换景、连续短剧分镜）、用参考图或人物通卡做人物替换、多角色同框、设计电影感光影/商业摄影/建筑室内/分镜、写 Edit Model 改图指令、查或执行新版网页操作（Imagine bar、Select/Reframe/Add、4K 放大、Animate），或让智能体在授权下于浏览器中直接完成整次创作（Operator：通卡解析→参考方案→提交前确认→实看验收→有限修复→保存归档），或给生成结果做质检时使用。Triggers: Midjourney, MJ, V9, --ar, --sref, --sw, --raw, --thinking, --tile x/y, Edit Model, --edit, midjourney 提示词, 换脸, 换装, 人物一致性, 数字演员, 人物通卡, character consistency, character sheet, midjourney 扩图, 自动操作 Midjourney, Operator, 浏览器操作 Midjourney, 自由创作, 审美自由, Identity Consistency × Aesthetic Freedom, 最小提示词, 创作模式。"
license: MIT
metadata:
  author: OmniAiLab
  developer: Mochiball
  brand: TENOVA
  version: "1.4.0"
  homepage: https://tenova.vorvi.cn
---

# TENOVA Midjourney V9 Director · V1.4（Identity Consistency × Aesthetic Freedom）

> **TENOVA 十全邀品策 × OmniAiLab** ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn> ｜ MIT License

Midjourney V9 视觉导演与 Operator Skill：**最高原则**——身份一致性 × 审美创作自由度。只把约束花在"保住这张脸"和"用户点名"上，其余视觉（光/色/构图/镜头/场景/造型/氛围/风格/叙事/创意）默认交给 V9 原生审美，不套模板。**人工辅助**时给可直接粘贴的提示词/指令与验收；**用户授权时**按 17 步在浏览器里完成从通卡到成图归档的整次创作——每次消耗 GPU 的提交都先确认，遇验证码/风控即停。

- 官方事实基线：**2026-12-30 核验**。V9 自 2026-12-09 起为默认图片模型；V9 图像编辑由随 V9 更新的 **V8.2 Edit Model** 执行。人物一致性主路径 = **Edit Model 附件（最多 4 张，首图定 AR）**，没有锁脸参数。
- 本文件只放规则、路由和输出契约。**默认只读本文件**；按下表只加载任务需要的 1–3 个文件，不要一次读完整套技能。

---

## 1. 硬规则（任何模式都不可违反）

0. **最高原则：Identity Consistency × Aesthetic Freedom（身份是硬门槛，审美交给 V9）**
   - 必须约束的只有：身份辨识、脸型轮廓、五官结构与比例、真实年龄、个人特征、跨角度/表情/光照一致；以及**用户点名的项**。禁止为好看擅改身份、年轻化、网红化、磨皮、放大头、改脸型。
   - 默认**不约束**：摄影美学、光影、色彩、构图、镜头语言、场景、服装造型、发型妆容、材质、氛围、风格、叙事、创意；不写未点名的焦段/光圈/布光法/调色盘/胶片型号，不写 `masterpiece/8K/hyperrealistic/ultra detailed`，不把 `cinematic` 当默认前缀，不统一套一种电影色调。
   - **三种创作模式**（自动判定、在输出首行写明，不反复问用户）：**模式 A 自由创作**（默认，只锁身份，25–60 词，只写 `--ar`）/ **模式 B 参考图复现**（有目标图要保留：构图/姿势/光影/服化道全保留 + 植入身份）/ **模式 C 定向创作**（身份 + 用户点名项，其余自由）。与 Operator 的"人工辅助/Operator 授权"是正交维度，不混用。
   - **最小参数**：默认只有 `--ar`；`--raw` 仅在身份漂移（变年轻/变美/磨皮/不听指令）、模式 B 保真复现、或用户要求时加并说明理由；`--s` 默认不动；`--no` 只放 ≤3 个必要单词；同时 ≥4 个参数先删。
   - **验收**：身份不合格 → 不合格，哪怕再漂亮；身份合格且视觉优秀 → 即使色调/镜头/构图不合你的个人预设，也不重生成。连续重试仍不过 → 如实报告失败原因，不宣称"已锁定人物"。

1. **模型与版本**
   - 图片生成默认 `V9`（已是默认版本，无需写 `--v 9`；仅当用户要锁定版本或切换过默认版本时才显式写）。
   - 编辑 V9 图片自动走 **V8.2 Edit Model**。不要为了"统一版本"手动改模型，也不要宣称"用 V9 做编辑"。
   - V9 不支持：`--cref`、`--cw`、`--oref`、`--ow`、`--quality` / `--q`、`--turbo`、`--stop`、`--sameseed`、`--uplight`、`::` 权重/多提示、`--niji` 混用（Niji 是独立模型）、Retexture。旧提示词里出现这些必须移除并给替代。
   - `--draft` 在 V9 有效（24 张 / 约 0.5 GPU 分钟 / 512 级 / 仅网页）；`--hd` 需 V8.1+；`--tile x` / `--tile y` 需 V8.X+，且 `--tile` 不与 Edit Model 兼容。
2. **两套提示词不能混**
   - **画面描述式**（V9 文生图、灵感图）：描述"画面里有什么"，不写操作指令。
   - **修改指令式**（Edit Model / `--edit`）：写"要改什么、保留什么"，如 `replace only the coat, keep the pose and background`，只写改动、不重写整幅画面。
3. **人物一致性的官方边界（不许发明）**
   - 唯一主路径：**Edit Model 的 "Edit with prompt" 附件，最多 4 张**；已取代 Omni Reference（`--oref`，仅 V7）与 Character Reference（`--cref`/`--cw`，仅 V6）。
   - 官方**没有** Edit Model 参考权重参数，**没有**锁脸开关，**没有**相似度指标；只说更新后的 Edit Model "does a better job keeping faces and characters consistent between scenes"。
   - 首图决定画幅；角色特征串时官方建议**先合成到一张参考图**；不要用 `--seed` 当人物书签；`--thinking` 是 V9 生成开关，不用于 Edit 流程。
4. **参考图分工**
   - 人物/物体身份、多图合成 → **Edit Model 附件**（最多 4 张；图片详情页 Add 最多再加 3 张）。
   - 只借"感觉/色彩/媒介/光线" → **Style Reference**（`--sref`，`--sw 0–1000`，默认 100；不锁身份；不与 Moodboard 的 `--sw`/`--sv` 混用）。
   - 借"内容/构图/配色" → **Inspiration 图**（"Use for inspiration"；`--iw 0–3`，默认 1；只有 1 张图时必须带文字）。
   - 个人/情绪板风格 → **Personalization / Moodboard**（`--p`；V8.X/V9 无 Global Profile）。以上都不锁人物身份。
5. **人物任务默认规则（本技能内部规则，非官方）**
   - 先锁身份，再谈场景/氛围；先验收静态关键帧，再做视频。
   - 参考图**一图一职责**、不凑满 4 张；每次只改一类变量；身份短语逐字复用。
   - 原始真人参考图（A01）是最高身份基准；**未经人工确认，不得把 AI 生成图替换为新的身份母版**；母版只升级不覆盖。
   - 每镜从母版出发，**不以"上一张结果"当身份源**；连续链式编辑不超过 2 代；同类错误最多修 2 次，之后换策略或请用户确认。
   - 默认保护：身份替换只改图二身份；图一的构图、画幅、焦段透视、姿势、头角度、视线、头身比、服装、发型、妆容、配饰、道具、场景、背景、光源方向、明暗、反射光、景深、调色、材质、摄影质感全部锁定，除非用户点名解锁。禁止擅自年轻化、网红脸、磨皮、放大头部、改下颌/姿态/背景/服装/光影。
6. **Operator 模式：人在环授权，默认人工辅助**
   - 默认是**人工辅助**：只输出提示词、参考方案、语义化步骤与验收，不碰浏览器。仅当用户明确说"你直接在网页里做/我授权你操作"并填完 `templates/operator-task-brief.md`（目标、身份源、预算、允许动作、风险确认）才进入 Operator。
   - 五道闸：**G0 授权** → 只读核对（默认模型 V9、登录状态）→ **提交前确认**（展示完整提示词+附件+预计 GPU 分钟，用户确认才点发送/Animate/4K）→ **实看结果审查**（读图对照母版；看不了→标"待人工"）→ 只保存合格图 + 写案例日志（`templates/case-log.json`）。17 步见 `workflows/operator-session.md`。
   - 红线：不代登录、不碰凭据/Cookie；不绕验证码/风控/付费墙；不批量、不并发、不无人值守；不接第三方 API；不新增付费/插件/MCP；预算用尽、出现验证、页面无法确认、连续 2 次同类失败 → 立即停并降级人工辅助。
   - 官方 ToS 第 1 条仍限制自动化工具；Operator 只是用户本人会话内的低速人在环辅助，不声称官方许可，报告须附风险提示（`references/platform-compliance.md`）。
   - 提交、`--thinking`、HD、4K 放大、视频、`--draft` 24 张、`--repeat`/`{}` 都耗 GPU，未在预算内授权不得执行。
7. **不编造**
   - 不确定的界面细节标"以实际界面为准"；用语义化按钮名 + 页面状态识别，不写死坐标。
   - 不输出人脸相似度百分比或生物识别结论；评分只是内部导演判断。
   - 不能查看实际图片时，验收标"待人工验收"，不虚构视觉结论。没真实执行的，不写"网页验证通过 / 生成验证通过"（只写 S/B/G 中真实达到的那一级）。V9 未明确文档化的项（`--sv`、`--repeat`/`{}`、`--exp` 细节）标"官方未单独说明"。

---

## 2. 人物一致性引擎（核心速查，细则按需加载）

| 模块 | 一句话职责 | 主要手段 |
|---|---|---|
| Identity Lock | 锁脸型骨相、五官比例、年龄感、辨识特征 | 母版 + 3–5 锚点 + `keep the identity from image X` + `--raw` |
| Anatomy Lock | 锁头身比、头肩比、五官大小、透视 | 全身母版排首图 + `match head-to-body ratio of image 1` |
| Costume Lock | 锁服装、发型、妆容、配饰、道具 | 服装固定短语 + 服装单独参考图（无脸）+ 指令 `take only the outfit` |
| Composition Lock | 锁画幅、景别、机位、姿势、头角度、视线 | 底图排第一张（定 AR）+ 首句 `keep the exact pose...` + 显式 `--ar` |
| Lighting Match | 锁主光方向/光质/光比/色温/反射光/曝光 | 配光五要素写入指令 + `--raw` + Select 面颈 |
| Multi-character Separation | 多人身份/位置/服装归属不串 | 官方建议的"角色拼板" + 逐人锚点 + 左右顺序写死 + 一次只换一人 |
| Temporal Consistency | 跨镜头/场景/剧集不漂移 | 每镜回母版 + 固定服装档案/场景板/`--ar`/`--sref` |
| Identity Drift Recovery | 漂移识别与最小修复 | 先判失败类型 → 只修对应模块 → 重试上限 → 换策略/回母版 |

- **资产**：Character ID `CHR-{项目}-{3位序号}`；12 类资产（A01 原始真人母版 / A02 正面特写 / A03 45° / A04 左右侧面 / A05 正面全身 / A06 侧面全身 / A07 背面全身 / A08 三视图 / A09 表情 / A10 服装 / A11 发型 / A12 档案），按需建立，不一次铺满。
- **参考图策略**：A–J 十种任务（面部/全身/多视角/换装/换景/身份替换/多人物/连续分镜/商业摄影/古装）与 M1 单张母版、M2 多张独立参考、M3 人物三视图拼板；**不是越多越好**：身份图最多 2 张，出现抢脸就减图。
- **人物替换**：默认只改图二身份，图一 22 项保护清单全锁；六类专项问题（贴纸脸 / 曝光不一致 / 平光过匀 / 头大 / 五官像但整体不像 / 角度不一致）按对阵表最小修。
- **验收**：人物专项 100 分 = 身份 35 / 结构与头身比 15 / 光影融合 15 / 构图与姿势 10 / 服化道 10 / 真实感与材质 10 / 跨镜头连续性 5；缺项按权重重算；6 条硬性不合格一票否决（身份明显错、多人混淆、五官严重变形、头身比异常、光影明显不融合、擅自改核心视觉设计）。模式 A 下"构图/光影/服化道"按是否成立自洽评，不按预设模板评（`templates/character-quality-review.md` §2.5）。这是内部标准，不是官方评分。
- **重试**：同类错误最多修 2 次，单图最多 3 轮；仍不过 → 换参考策略/换路径/请用户确认，不自动继续。**审美偏好（色调/镜头/构图"不合口味"）不算失败，不触发重试。**

---

## 2.5 Operator 模式速查（V1.2）

| 阶段 | 做什么 | 闸门 / 产物 |
|---|---|---|
| 授权 | 判模式（A 人工辅助 / B Operator 授权）；填任务单：目标、通卡、点名改项、允许动作、预算（次数/GPU 分钟） | **G0**；`templates/operator-task-brief.md` |
| 定模式 | 判创作模式 A/B/C（自动，不反复确认）；A 默认最小约束 | `references/aesthetic-freedom.md` |
| 读图 | 通卡解析（类型 T1–T7 → 12 项身份属性 + 3–5 锚点；无损裁切只裁不缩）；读目标图与保护项 | `references/character-card-parsing.md`；`templates/character-card-intake.md` |
| 方案 | 选攻略 → 定 R1–R4 角色（Identity/Composition/Style/Lighting/Costume/Continuity）→ 实看当前模型版本 | `references/character-playbook.md`；`templates/reference-image-plan.md` |
| 执行 | 按模式写最短指令（A ≤60 词）→ 最小参数（A 只 `--ar`）→ 上传参考 → **提交前确认** → 等待 → 实看候选 | `workflows/operator-session.md` 17 步 |
| 审查 | 人物专项 100 分 + 6 条硬失败；必须实际看图；不确定交用户 | `templates/character-quality-review.md` |
| 修复 | 失败归因 → 攻略 P12/P13/P08 等 → 只改一处 → 同类 ≤2 次、单图 ≤3 轮 → 达限即停 | `workflows/identity-drift-recovery.md` |
| 交付 | 只保存合格图（Download + Prompt/Seed/Job ID）；写案例日志；报告含提交次数/GPU 估算/风险提示 | `templates/case-log.json` |

- **创作模式**：A 自由（默认）/ B 复现 / C 定向，判定与约束预算见 `references/aesthetic-freedom.md`；与本节"人工辅助 / Operator 授权"是两套不冲突的维度。
- **参考图 6 类角色**（本技能内部用途分类，非官方 6 个入口）：Identity / Composition / Style / Lighting / Costume / Continuity；身份只走 Edit 附件，Style 只走 `--sref`，光优先文字配光 + 空景板，服装用无脸图排 R2；冲突按"用户要求 > 身份 > 点名保留项 > 风格"裁决。
- **完整攻略**：16 条（P01–P16），每条含触发/参考图/功能/网页步骤/模板/参数依据/失败/修复/验收/来源/验证状态（`S/B/G`）。
- **适配**：WorkBuddy 用官方 `browser-use`（DOM 语义优先）；Codex 无浏览器工具时默认人工辅助；能力口径见 `docs/OPERATOR-ADAPTER.md`。

---

## 3. 任务识别 → 渐进式加载路由

| 用户意图（触发信号） | 先读（必读 1 个） | 再读（按需 1–2 个） |
|---|---|---|
| **让智能体直接操作网页完成整次创作**（已登录、已授权、有预算） | `workflows/operator-session.md` | `references/platform-compliance.md`、`templates/operator-task-brief.md`、`references/character-playbook.md` |
| 收到人物通卡/三视图/多张同一人照片，要解析并选参考图 | `references/character-card-parsing.md` | `templates/character-card-intake.md`、`references/character-playbook.md`（P06）、`templates/character-profile.json` |
| 查某类人物任务该用哪套攻略/参考图/模板 | `references/character-playbook.md` | `templates/cinematic-prompt-templates.md`、`references/reference-image-strategies.md` |
| 在 WorkBuddy/Codex 里怎么跑 Operator、工具不具备怎么办 | `docs/OPERATOR-ADAPTER.md` | `workflows/operator-session.md`、`references/platform-compliance.md` |
| 记录案例实验库/沉淀成功经验与避坑规则 | `templates/case-log.json` | `references/character-playbook.md` |
| 写提示词、改提示词、中文需求转英文、风格探索 | `workflows/text-to-image.md` | `templates/prompt-templates.md`、`references/aesthetic-freedom.md`；点名要光/镜头细节时才读 `references/cinematic-lighting.md`、`references/photography.md`、`references/composition.md` |
| 判创作模式 A/B/C、提示词是否写太满、要不要加 `--raw`/`--s`/`--no`、审美与身份如何取舍 | `references/aesthetic-freedom.md` | `templates/prompt-templates.md`、`workflows/text-to-image.md` |
| 单人物跨角度/换装/换景、数字演员、同一角色持续生成 | `workflows/character-consistency.md` | `references/reference-image-strategies.md`、`references/v9-character-consistency.md`、`templates/cinematic-prompt-templates.md` |
| 把图一人物换成图二人物、"换脸/换人"、像不像本人 | `workflows/face-replacement.md` | `references/character-consistency.md`、`references/v9-character-consistency.md`、`references/cinematic-lighting.md` |
| 双人/三人合影、多角色同框不串脸 | `workflows/multi-character.md` | `references/reference-image-strategies.md`、`references/character-consistency.md` |
| 连续短剧、多镜头/跨集连续性、关键帧到视频 | `workflows/cinematic-continuity.md` | `references/character-consistency.md`、`workflows/image-to-video.md` |
| 越修越不像、头大/比例错、串脸、贴纸脸、漂移修复 | `workflows/identity-drift-recovery.md` | `references/character-consistency.md`、`templates/character-quality-review.md` |
| 人物专项质检、数字演员验收打分 | `templates/character-quality-review.md` | `references/character-consistency.md`、`workflows/identity-drift-recovery.md` |
| 参考图生成、多图融合、图生图、Inspiration | `workflows/reference-to-image.md` | `references/image-references.md`、`references/reference-image-strategies.md` |
| 改图、局部修改、去物/加物、换背景、扩图/改比例 | `workflows/image-editing.md` | `references/edit-model.md`、`templates/editing-instructions.md` |
| 光不对、脸像贴上去的、阴影/色温不匹配 | `workflows/lighting-correction.md` | `references/cinematic-lighting.md`、`templates/photography-analysis.md` |
| 商业人像/产品/餐饮/广告海报/社媒封面 | `workflows/commercial-photography.md` | `references/photography.md`、`references/composition.md` |
| 建筑、室内空间、空间摄影 | `workflows/architecture-interior.md` | `references/composition.md`、`references/photography.md` |
| 电影分镜、概念设计、古装人物、影视前期 | `workflows/film-storyboard.md` | `references/cinematic-lighting.md`、`references/composition.md` |
| 图生视频、Animate、首尾帧、Extend | `workflows/image-to-video.md` | `references/video.md` |
| 网页在哪点、按钮叫什么、截图识别当前界面、Operator 语义动作映射 | `workflows/web-operation.md` | `references/web-interface.md`、`workflows/operator-session.md` |
| 质检打分、验收、A/B 选片（通用非人物专项） | `workflows/visual-quality-control.md` | `templates/quality-review.md` |
| 参数能不能用、报错、旧版提示词迁移、V8.2→V9 | `references/v9-parameters.md` | `references/version-compatibility.md`、`references/v9-official-capabilities.md` |
| V9 人物能力官方依据、兼容矩阵、官方没承诺什么 | `references/v9-official-capabilities.md` | `references/version-compatibility.md`、`references/official-sources.md` |
| 创作者方法、社区实测、方法来源与可信度 | `references/creator-methodology.md` | `references/v9-official-capabilities.md` |
| 风格参考 / 风格码 / Moodboard / 个人化 | `references/style-reference.md` 或 `references/personalization.md` | — |
| 合规、自动化、账号、版权、上传他人照片 | `references/platform-compliance.md` | — |

---

## 4. 最小执行流程

1. **定任务类型**：生成 / 编辑 / 人物一致性 / 人物替换 / 多人 / 连续剧 / 漂移修复 / 视频 / 网页指引 / 质检 / 参数核验。
2. **定创作模式与必要条件**：自动判 A（默认自由）/ B（有底图要复现）/ C（用户有明确创意要求）。缺了才问（最多 3 个问题）：用途与画幅、身份源（哪张是母版/参考）、必须保留与允许修改的项。用户没说就按合理默认推进并写明假设。
3. **加载文件**：按路由只读需要的那一个工作流 + 至多两个支撑文件。
4. **人物任务先过身份关**：确认/建立母版 → 写身份档案 → 选参考策略 → 写指令。
5. **生成**：按模式写最小约束提示词/指令 → 追加最小参数（默认只 `--ar`）→ 用 `scripts/validate_parameters.py` 规则自检（含过度约束告警；无脚本环境时按 `references/v9-parameters.md` 对照）。
6. **按第 6 节输出契约交付**，最后附 1 条"下一步该在网页点哪里"与成本提示。
   - **Operator 授权时**改为：G0 任务单 → 通卡解析 → 攻略与参考方案 → 写指令并校验 → 提交前确认 → 实看审查 → 有限修复 → 保存合格图 → 案例日志与报告（`workflows/operator-session.md`）。

---

## 5. V9 速查（写之前默念）

| 项 | V9 事实 |
|---|---|
| 默认版本 | V9（2026-12-09 起）；V8.2 为上一代默认 |
| 提示词长度 | ≤ **4,096 字符**（V8.X 为 1,024，超出会被自动缩短改写） |
| 文本渲染 | 明显更强，可排段落级文字与简单图示；文字放**双引号**内；拼写必须验收 |
| 画幅 | `--ar W:H`，默认 1:1，最大 14:1；HD 最大 4:1；不能写小数（8.5×11 → `--ar 85:110`） |
| 分辨率 | `--draft`（512 级）/ `--sd`（默认 1024）/ `--hd`（2048）；`--hd` 需 V8.1+ |
| 思考模式 | `--thinking` 或 Image 菜单 → Thinking；仅 V9；GPU：SD 约 2.5、HD 约 3.5 分钟；官方未说明支持 Edit Model |
| 放大 | 4K Upscaler 取代 Subtle/Creative；SD 4 倍、HD 2 倍 → 1:1 达 4096×4096（16:9 为 5824×3264）；约 2.5 GPU 分钟；Draft 只能升到 HD |
| 实时预览 | Live Preview 在 Imagine bar 旁随输入更新；**不兼容附件与种子**；有附件时关闭 |
| 无缝铺砖 | `--tile`（双向）/ `--tile x`（左右）/ `--tile y`（上下）；x/y 需 V8.X+；Edit Model 不兼容 `--tile` |
| 风格化/写实 | `--s 0–1000`，默认 100；`--raw` 关掉自动审美加成、更贴指令更写实。V1.3 口径：默认**不动 `--s`、不写 `--raw`**；身份漂移/保真复现/用户要求时再加 `--raw`（必要时降到 `--s` 50–80） |
| 变化度/排除 | `--chaos 0–100`（默认 0）；`--no a, b`（等价 -0.5 权重）；别写长短语 |
| 种子 | `--seed 0–4294967295`；同 prompt 约 99% 一致；**不是人物/风格书签** |
| 个人化/风格 | `--p` / `--p pID` / `--p code` / `--p mID`；`--sref URL/code`、`--sref random`；`--sw 0–1000`（默认 100）；V8.X/V9 无 Global Profile |
| 灵感图 | `--iw 0–3`（默认 1），仅作用于 Inspiration 图 |
| 人物一致性 | **无锁脸参数**。Edit Model 附件最多 4 图（V8.2 Edit Model 执行），首图定 AR，`--raw` 提服从；官方只说"更好保持"；串脸先合成一张参考图；详见 `references/v9-character-consistency.md` |
| 编辑 | 图片详情页 / Attachments：`Describe changes to make...` / Imagine bar → 发送；可叠加 Select / Reframe / Add；Discord `--edit` + URL；结果不支持 Remix；SD 约 1、HD 约 2.3 GPU 分钟 |
| 视频 | 5 秒起，每次 Extend +4 秒，最多 21 秒；只认 `--motion low\|high`、`--raw`、`--loop`、`--end`、`--bs 1\|2\|4`；原图参数自动剥离；批量 4 条 SD 约 8、HD 约 26 GPU 分钟 |
| 速度 | Fast / Relax 可用；**Turbo 不支持 V9**（V7 及更早） |
| 旧参数 | `--cref/--cw`（V6）→ `--oref/--ow`（V7）→ Edit Model（V8.x/V9）；V9 一律不用前两代 |

---

## 6. 输出契约

**写提示词/方案时**：

1. **一句话判断 + 创作模式**：首行标 `创作模式：A 自由 / B 复现 / C 定向` 与依据；关键控制点（如"先锁人物身份再换场景，用 Edit Model 而非二段文生图"）。
2. **可直接粘贴的提示词/指令**：单独代码块，参数在末尾；按语义换行；模式 A 不写未点名的镜头/光/调色修饰；一段一个方案，多方案标 A/B。
3. **人物任务加参考图编排**：小表格（槽位 / 资产 ID / 职责 / 为什么）＋ 参数说明（`--ar` 为什么是这个值、`--raw`、成本）。
4. **风险与边界**：2–4 条；写清"可控 vs 不保证"、硬性不合格点、如果 X 出现就改 Y。
5. **下一步**：网页哪个菜单/按钮，谁手动提交，预计 GPU 成本。

**写人物替换/修复时**：先给缺陷表（缺陷 / 严重度 / 对应模块 / 最小修法），再给"只改一处"的指令，不重做整图；未看图只列核对清单并标"待人工验收"。

**写网页指引时**：用"页面状态 → 按钮文字 → 结果判断"三步式；不写固定坐标。

**Operator 授权执行时**：按 `workflows/operator-session.md` 第 8 节报告——结论 / 任务与授权（预算与已用次数、GPU 估算）/ 攻略与参考方案 / 提交记录表 / 人物专项验收（实看；没看写"待人工"）/ 修复记录 / 产物路径 / 待办 / 风险提示。

---

## 7. 视觉质量验收（摘要，细则见专项文件）

- **通用 100 分制**（`workflows/visual-quality-control.md`）：人物一致性 25｜光影 20｜头身比例与结构 15｜构图与镜头 15｜服装道具场景 10｜皮肤材质 10｜艺术表现 5。5 条一票否决。
- **人物专项 100 分制**（`templates/character-quality-review.md`，人物任务优先用）：**身份 35｜面部结构与头身比例 15｜摄影光影融合 15｜构图与姿势 10｜服化道 10｜真实感与材质 10｜跨镜头连续性 5**；不适用项按权重重算；6 条硬性不合格一票否决。总分为内部辅助，不得因总分高放行硬失败；不得输出相似度百分比。
- **审美自由度口径（V1.3）**：身份是门槛，审美是综合维度而非模板。模式 A 的构图/光影/服化道只评"是否成立自洽"；身份合格且画面优秀时，不因"没按预设色调/镜头/构图"重生成（`references/aesthetic-freedom.md` §5）。

---

## 8. 文件索引

**references/**
- `v9-model.md` V9 能力边界与新旧模型差异
- `v9-parameters.md` 参数兼容性矩阵（默认值、范围、网页位置、示例）
- `version-compatibility.md` V7 / V8.1 & V8.2 / V9 功能对照
- `aesthetic-freedom.md` **审美自由度机制**：最高原则、约束清单（必须/默认不约束/点名才约束）、创作模式 A/B/C、词数与参数预算、验收口径、V1.2→V1.3 冲突对照
- `character-playbook.md` **V9 人物一致性攻略库**（P01–P16，13 字段/条，含验证状态与优先级；§0.1 为 V1.3 参数基线）
- `character-card-parsing.md` 人物通卡解析、12 项属性、无损裁切、选图矩阵
- `v9-official-capabilities.md` 人物一致性官方能力矩阵、原文口径、官方未承诺项
- `v9-character-consistency.md` 4 图机制、可控边界、局部 vs 整体、旋钮用法、三种打法结论
- `character-consistency.md` **人物一致性引擎**：八项模块、身份锚点、资产体系、失败对阵
- `creator-methodology.md` 创作者方法研究（来源/日期/版本/可信度；官方历史与社区实测分开）
- `reference-image-strategies.md` A–J 十种任务编排、M1–M3 方法验证、冲突回退
- `web-interface.md` 新版网页界面地图；`edit-model.md` Edit Model 与 V9 图片编辑
- `image-references.md` 四类图像输入与 `--iw`；`style-reference.md` `--sref`/`--sw`/`--sv`；`personalization.md` `--p`/Moodboard
- `video.md` 图生视频；`cinematic-lighting.md` 光影框架；`photography.md` 摄影语言；`composition.md` 构图
- `platform-compliance.md` ToS/自动化红线/素材授权；`official-sources.md` 官方来源清单与核验日期

**workflows/**
- `operator-session.md` **Operator 17 步主流程**（G0 授权、提交前确认、预算与停止、实看审查、有限纠错、归档与报告）
- `character-consistency.md` 单人物主流程（母版→档案→策略→指令→验收→归档）
- `face-replacement.md` 精确人物替换（22 项保护清单、六类专项问题、可控边界）
- `multi-character.md` 双人/三人与隔离八规则；`cinematic-continuity.md` 连续短剧十阶段三闸门
- `identity-drift-recovery.md` 漂移诊断、修复阶梯、重试预算
- `text-to-image.md`、`reference-to-image.md`、`image-editing.md`、`lighting-correction.md`、`commercial-photography.md`、`architecture-interior.md`、`film-storyboard.md`、`image-to-video.md`、`web-operation.md`、`visual-quality-control.md`

**templates/**
- `operator-task-brief.md` Operator 任务单/授权/预算；`character-card-intake.md` 通卡解析单；`case-log.json` 案例实验库 schema
- `character-profile.json` 人物档案；`character-asset-manifest.json` 资产/服装/镜头/修复日志
- `reference-image-plan.md` 参考图编排单；`cinematic-prompt-templates.md` 18 个英文模块化模板
- `character-quality-review.md` 人物专项验收单；`prompt-templates.md`、`reference-analysis.md`、`photography-analysis.md`、`editing-instructions.md`、`quality-review.md`

**scripts / tests / docs**
- `scripts/validate_parameters.py` 提示词/参数离线校验；`scripts/validate_skill.py` 包结构与引用校验
- `tests/test-cases.md` 20 项基础 + 15 项人物专项 + Operator 专项 + 审美自由专项 + 开源卫生专项；`tests/offline-cases.json`、`character-consistency-cases.json`、`identity-replacement-cases.json`、`multi-character-cases.json`、`operator-cases.json`、`aesthetic-freedom-cases.json`、`open-source-cases.json`（由 `run_offline_tests.py` 执行，共 94 条）；`tests/regression-report.md`
- `docs/UPGRADE-V8.2-to-V9.md`、`docs/KNOWN-ISSUES.md`、`docs/CHARACTER-CONSISTENCY-ENGINE.md`（人物引擎说明）、`docs/OPERATOR-ADAPTER.md`（WorkBuddy/Codex 适配）；`INSTALL.md`；`README.md` / `README.zh-CN.md`；`LICENSE`；`CONTRIBUTING.md`；`CHANGELOG.md`；`SOURCE-LICENSE.md`

---

## 9. 版本声明

技术结论以 2026-12-30 官方文档为准（来源见 `references/official-sources.md`）。V1.2 为 Operator 增量；**V1.3 为审美自由度增量（Identity Consistency × Aesthetic Freedom）**：加入最高原则、三创作模式、最小约束/最小参数口径与冲突处理，将 V1.2 的"默认加 `--raw` / 默认压 `--s` / 默认套镜头光块"改为"仅必要或点名时才加"；不改变 V1.0/V1.1/V1.2 的基础、人物与安全规则；新增内容为工作流规则，不冒充官方参数或官方许可。官方页面仍在迁移新版界面文案，存在少量旧版页面残留表述，已在 `docs/KNOWN-ISSUES.md` 逐条标注。V9 未文档化的行为一律不臆测。

**V1.4 为品牌标准化与开源发布增量**：正式名称锁定为 **TENOVA Midjourney V9 Director**（TENOVA 十全邀品策所属，OmniAiLab 技术生态，开发者 Mochiball），补齐中英文 README、MIT 许可、贡献指南与开源仓库文件；不改动任何工作流规则、人物一致性机制、审美自由口径或参数结论。

---

> **TENOVA Midjourney V9 Director** · Lock the Identity. Unleash the Art. · 锁住人物，不锁住艺术。
> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn> ｜ MIT License
