# 变更日志（CHANGELOG）

本项目遵循语义化版本；事实基线以官方文档核验日期标注。

## [1.4.0] - 2026-12-30

品牌标准化与 GitHub 开源发布增量：正式名称锁定为 **TENOVA Midjourney V9 Director**（TENOVA 十全邀品策所属，OmniAiLab 技术生态，开发者 Mochiball），补齐中英文 README、MIT 许可、贡献指南与仓库卫生校验。不重建技能、不改动任何工作流规则、人物一致性机制、审美自由口径或参数结论；此前 82 条离线断言保持通过，新增开源卫生 12 条，共 94 条。

### 新增（Added）

- **正式名称与调用名**：显示名 `TENOVA Midjourney V9 Director`；`SKILL.md` frontmatter `name: tenova-midjourney-v9-director`；目录名、GitHub 仓库名（`tenova-midjourney-v9-director`）、Release 包名（`tenova-midjourney-v9-director-v1.4.0.zip`）同步。
- **名称更正记录**：v1.4.0 首次发布时曾误将项目名写成 "Media Journey"，经开发者指出后已全量更正为 **Midjourney**（恢复 V1.3 的正式名称），仓库、README、SKILL.md、文档与 Release 资产同步更新；校验器已将误写形式列为禁止残留（`docs/KNOWN-ISSUES.md` B6）。
- **品牌页首页尾**：`SKILL.md` frontmatter 增 `license: MIT` 与 `metadata`（author/developer/brand/version/homepage）；标题、开发者署名、品牌页脚（TENOVA 十全邀品策 × OmniAiLab）写入 `SKILL.md` 与全部 60 份 Markdown 文档页脚。
- **`README.md`（英文主文档）与 `README.zh-CN.md`（简体中文）**：各 21 个编号章节，含语言切换、真实徽章、版本支持矩阵、人物一致性方案、审美自由度、三种创作模式、17 步 Operator 流程、系统架构、安装、工具适配、通卡用法、提示词案例、验收机制、来源、FAQ/限制、版本说明、生态项目、社区联系方式、许可声明。
- **`LICENSE`**：MIT（`Copyright (c) 2026 TENOVA 十全邀品策 × OmniAiLab (developer: Mochiball)`）。
- **`CONTRIBUTING.md`**：贡献规则、目录归属、本地检查命令、PR 清单、问题反馈方式。
- **`.gitignore` / `.gitattributes`**：排除缓存、压缩包、凭据、会话数据、私人人物素材；统一 LF 行尾。
- **`tests/open-source-cases.json`（OS01–OS12）**：README 双语、LICENSE、SOURCE-LICENSE、CONTRIBUTING、SKILL 品牌页、INSTALL 的离线文档覆盖。
- **校验器 8f 段**：名称与 `license: MIT` 检查、双语 README 21 章节对齐与语言切换、品牌/生态/社区要素、LICENSE 版权行、全仓品牌页脚、旧名称与未批准链接（`omniailabx.com`、`WhatsApp`）禁止残留、密钥模式与绝对路径扫描、禁止二进制/图片/压缩包入库。

### 增强（Changed）

- **`INSTALL.md`**：重写为 GitHub `git clone`、Release ZIP、项目级三种安装方式，补 Operator 前置条件、自检命令与排查表；预期离线用例数更新为 94。
- **`SOURCE-LICENSE.md`**：重写为 NOTICE：MIT 许可、上游 `pbotsaris/midjourney-skill` 无许可证的核验结论与"独立重写、不复制不再分发"依据（n-gram 重叠 0.015%）、官方资料归属、明确不包含的敏感内容。
- **`scripts/validate_skill.py`**：必需文件增至 77 项校验、JSON 解析列表加入开源用例、docstring 与名称更新。
- **`tests/run_offline_tests.py`**：新增第 7 套件 `open-source-cases.json`。
- **`docs/KNOWN-ISSUES.md`**：新增 §0.3（B1–B5：X 主页抓取失败、上游无许可证、官网域名口径、未列 WhatsApp、B/G 未执行）；P1（目录名不一致）关闭。
- **`docs/CHARACTER-CONSISTENCY-ENGINE.md`、`docs/UPGRADE-V8.2-to-V9.md`、`tests/*.json` 的 `skill` 字段**：名称与版本同步为 V1.4 / 新名称。
- **`SKILL.md`**：§9 增加 V1.4 版本声明；正文 199 行 / 17,858 字符（<20,000 告警线）；description 625 字符（≤1,024）。

### 未验证 / 限制（Unverified）

- **B（浏览器操作）与 G（真实出图）仍未执行**：V1.4 未运行任何真实 Midjourney 页面操作或真实生成；OS01–OS12 只证明文档与品牌要素存在。
- **X 主页**在本次自动化环境下抓取失败，按用户提供资料写入，待人工复核（`docs/KNOWN-ISSUES.md` B1）。
- 生态项目 star 数、Discord 成员数等动态数据不写入对外文档，避免过期或夸大。

## [1.3.0] - 2026-12-30

审美自由度增量（Identity Consistency × Aesthetic Freedom）：在 V1.2 基础上确立"身份是硬门槛、其余交给 V9"的最高原则，引入三种创作模式与最小约束/最小参数口径，并统一旧口径冲突。不重建 Skill、不删除既有能力；原有 67 条离线断言全部保持通过，新增审美自由 15 条，共 82 条。

### 新增（Added）

- **`references/aesthetic-freedom.md`**：最高原则；约束清单（必须约束 / 默认不约束 13 项 / 点名才约束）；创作模式 A 自由（默认）/ B 参考图复现 / C 定向创作（自动判定，与 Operator 执行模式正交）；提示词预算（A 25–60 词、C 40–90 词、B ≤120 词）与参数预算（默认只 `--ar`，`--raw` 条件化）；验收口径（审美是维度不是模板、不因偏好重生成、如实报告）；V1.2→V1.3 冲突对照表。
- **`templates/prompt-templates.md` T0**：模式 A 最小自由模板。
- **`tests/aesthetic-freedom-cases.json`**：F01–F15（文档覆盖 9 + 合法提示词 3 + 过度约束告警 1 + 旧参数反例 2）。
- **校验增强**：`validate_parameters.py` 新增 `W_OVERSPEC`（镜头/画质修饰 ≥4 处）与 `W_NO_MANY`（`--no` >4 项）告警；`validate_skill.py` 新增 8e 段（审美文档、SKILL 入口、被取代口径不得残留、跨文件 9 处内容）。

### 增强（Changed）

- **`SKILL.md`**：新增硬规则 0（最高原则/三模式/最小参数/审美不重试）；§2/§2.5/§3/§4/§5/§6/§7/§8/§9 同步口径；V9 速查 `--s` 行改为"默认不动、漂移再加 `--raw`"；正文 194 行 / 17,320 字符（<20K 告警线）。
- **`workflows/text-to-image.md`**：重写为模式优先；默认最小约束；默认只 `--ar`；参数预算表与交付自检更新。
- **`workflows/character-consistency.md`**：硬规则去掉"`--raw` 默认加"；模板光影行改为可选；T01–T07 参数列标注为加强项。
- **`workflows/face-replacement.md`**：明确即创作模式 B，`--raw` 默认仅限于保真复现。
- **`workflows/operator-session.md`**：步骤 02 自动判模式、08 按模式写最短提示词、09 最小参数、12/13 审美维度、15 审美偏好不构成修复理由；§5 增"审美不是硬失败"；§6 增"只是不喜欢风格"行。
- **`templates/character-quality-review.md`**：新增 §2.5 按模式取分；硬失败 6 在模式 A 下限定为点名项/身份项；§4 增"风格不合偏好但成立→直接通过"。
- **`templates/cinematic-prompt-templates.md`**：定位改为模式 B/C 与漂移修复专用，光影行按需。
- **`references/character-playbook.md`**：新增 §0.1 参数基线（覆盖条目原 `--raw`/`--s` 默认建议）。
- **`references/v9-character-consistency.md`、`references/creator-methodology.md`、`references/character-consistency.md`、`templates/reference-image-plan.md`**：同步 `--raw`/`--s` 口径。
- **`templates/operator-task-brief.md`**：新增创作模式勾选与"点名约束项"字段。
- 文档同步：`README.md`、`INSTALL.md`、`SOURCE-LICENSE.md`、`docs/CHARACTER-CONSISTENCY-ENGINE.md`、`docs/KNOWN-ISSUES.md`（新增 F1–F6）、`tests/test-cases.md`、`tests/regression-report.md`。

### 冲突处理（V1.2 旧规则 → V1.3）

- `--raw` "人物任务默认加" → 默认不写，漂移/复现/用户要求才加；
- `--s` "默认 50–150" → 默认不动（100），漂移时再降；
- 提示词"光块 + 镜头块默认必填" → 可选；模式 A 用 T0；
- 通用评分"艺术表现按导演偏好" → 审美按成立/自洽评，不因偏好重生成；
- 人物专项身份 35 分硬门槛、6 条硬失败、四图上限、旧参数禁用、Operator 合规红线：**全部保留不变**。

### 未验证 / 限制（Unverified）

- **B 浏览器与 G 真实生成均未执行**：F09/F10/F14 只证明提示词/参数合法，F11 只证明 lint 告警；"少约束是否真能提升身份保真与画面质量"未做真实 A/B 对比，不声称已实测。
- 审美自由度是**本技能内部规则**，不是 Midjourney 官方功能；身份仍受 V9/Edit Model 固有波动影响，"连续不改"不保证。
- 过度约束 lint 为关键词计数（可能误报用户点名的镜头规格），只告警不阻断。
- 两篇指定 Reddit 帖仍为 403/未读取（沿用 V1.1 记录）。

## [1.2.0] - 2026-12-30

Operator 增量（Midjourney V9 Operator Skill）：在 V1.1 基础上增加"授权下自主操作 + 可执行攻略库 + 通卡解析 + 适配说明"。不重建 Skill、不推翻 V1.0/V1.1；基础与人物 53 条离线断言保持通过，新增 Operator 14 条，共 67 条。

### 新增（Added）

- **攻略库** `references/character-playbook.md`：16 条（P01–P16），每条固定 13 个字段（适用任务/触发条件/所需参考图/参考图选择及排序/功能选择/网页操作步骤/英文提示词模板/参数选择依据/常见失败表现/定向修复/视觉验收标准/来源/验证状态），标注优先级 P0/P1/P2 与 S/B/G 验证状态；本轮全部只到 S。
- **通卡解析** `references/character-card-parsing.md`：输入类型 T1–T7、12 项身份属性 + 3–5 锚点、只裁不缩的无损裁切规则、AI 通卡不得直接当母版、质量门槛、通卡→任务选图矩阵、能力不足时标"待人工"。
- **Operator 工作流** `workflows/operator-session.md`：A 人工辅助 / B Operator 授权两种模式；G0 授权门（8 项确认）；17 步主流程（含检查当前模型版本、提交前确认、实看审查、有限修复、保存合格图、输出报告）；预算表与停止条件；降级人工辅助话术；输出契约。
- **模板 3 个**：`templates/operator-task-brief.md`（任务单/授权/预算/确认留档）、`templates/character-card-intake.md`（通卡解析单）、`templates/case-log.json`（案例实验库 schema，空样例、不预填案例）。
- **适配说明** `docs/OPERATOR-ADAPTER.md`：WorkBuddy（官方 `browser-use`，DOM 语义优先）与 Codex（无浏览器工具默认人工辅助）能力矩阵、运行前 30 秒能力自检、失败降级对照、不新增组件清单。
- **测试** `tests/operator-cases.json`：14 条（10 文档覆盖 + 2 合法编辑指令 + 2 旧参数/`--tile` 反例）。

### 增强（Changed）

- **`SKILL.md`（V1.2）**：标题与 description 加入 Operator/人物通卡/自动操作触发词；规则 6 由"不代替用户操作账号"改为"**Operator 模式：人在环授权，默认人工辅助**"（G0→只读核对→提交前确认→实看审查→保存归档；不绕验证码/不批量/不接 API；ToS 如实声明）；新增 2.5 节 Operator 速查；路由表新增 5 行、网页行补充语义映射；输出契约加 Operator 报告；文件索引与版本声明更新。正文 183 行 / 15,410 字符（<20K 告警线）。
- **`references/platform-compliance.md`**：重写为 Operator 授权边界——四条红线、A/B 模式、请求→做法对照（授权会话内 17 步可做；代登录/批量/绕验证/第三方 API 仍拒绝）、每次会话合规附注。
- **`references/reference-image-strategies.md`**：新增 §0 参考图六类角色（Identity / Composition / Style / Lighting / Costume / Continuity）与 V9 机制映射、三条分工硬规则、冲突裁决顺序与常见错挂。
- **`workflows/web-operation.md`**：新增 §2 Operator 自主操作映射（选择模型版本/宽高比/Raw/Thinking、上传人物参考图、设置 Edit/Inspiration/Style Reference、提交、查看结果、局部修改、保存合格图）。
- **交叉引用**：`workflows/face-replacement.md`（Operator 默认启动）、`workflows/visual-quality-control.md`、`references/creator-methodology.md`（方法→攻略映射）。
- **校验**：`scripts/validate_skill.py` 新增 8d 段（16 条攻略 × 13 字段覆盖、Operator 17 步与闸门、六角色、合规措辞、适配、模板、case-log 结构）；`tests/run_offline_tests.py` 扩到 5 个套件。

### 未验证 / 限制（Unverified）

- **B 网页操作验证与 G 真实生成验证均未执行**：没有在真实登录网页执行 17 步，也没有真实出图做视觉验收；`tests/operator-cases.json` 只证明文档规则、指令结构与参数合法。
- **ToS 风险已如实写入**：官方第 1 条仍限制自动化工具；Operator 模式被定义为用户本人会话内的授权人在环辅助，不声称官方许可。
- 通卡解析与图像裁切依赖宿主的视觉/图像处理能力；不具备时要求降级为"待人工"，不伪造解析或裁切结果。
- 攻略的优先级（P0/P1/P2）与内部规则（G0、预算、停止条件、评分）是本技能工作流标准，不是 Midjourney 官方机制。

## [1.1.0] - 2026-12-30

人物一致性专项增量（Character Consistency Engine）。不重建 Skill、不推翻 V1.0；基础 20 项用例与 23 条离线断言保持通过。

### 新增（Added）

- **参考文档 4 份**：`references/v9-official-capabilities.md`（官方能力矩阵/原文口径/官方未承诺项）、`references/v9-character-consistency.md`（4 图机制、可控边界、局部 vs 整体、旋钮用法）、`references/creator-methodology.md`（创作者方法研究：来源/日期/版本/步骤/优势/局限/验证状态，证据四级分级）、`references/reference-image-strategies.md`（A–J 十种任务编排 + M1–M3 三种打法验证 + 冲突回退）。
- **工作流 3 个**：`workflows/character-consistency.md`（单人物主流程）、`workflows/cinematic-continuity.md`（十阶段三闸门、镜头任务表、五镜示例）、`workflows/identity-drift-recovery.md`（诊断表、修复阶梯、重试预算、停止条件）。
- **模板 5 个**：`templates/character-profile.json`、`templates/character-asset-manifest.json`、`templates/reference-image-plan.md`、`templates/cinematic-prompt-templates.md`（18 个英文模块化模板）、`templates/character-quality-review.md`（35/15/15/10/10/10/5 人物专项验收 + 硬性不合格 + 权重归一化）。
- **专项测试 3 套**：`tests/character-consistency-cases.json`（16 条）、`tests/identity-replacement-cases.json`（7 条）、`tests/multi-character-cases.json`（7 条），共 30 条新增离线断言（含旧参数/`--tile`/`::` 反例与文档覆盖检查）；`run_offline_tests.py` 改为多套件运行，总 53 条。
- **说明文档**：`docs/CHARACTER-CONSISTENCY-ENGINE.md`（引擎结构、使用方式、证据与限制）。
- **官方核验增补**：Omni Reference（`--oref`/`--ow` 仅 V7，1–1000 默认 100，2 倍 GPU）、Legacy Features（`--cref`/`--cw` 仅 V6，`--cw` 默认 100）、V9 公告与网站改版日志要点。

### 增强（Changed）

- **`SKILL.md`（V1.1）**：description 加入人物一致性/数字演员/character consistency 触发词；新增人物引擎速查（八模块、资产、策略、替换、验收、重试）；路由表新增 7 行人物任务；硬规则新增"官方边界 / 人物默认规则"；质量验收拆为通用与人物专项两套；版本声明升到 V1.1。正文 156 行 / 约 12.1K 字符，仍保持渐进式加载。
- **`references/character-consistency.md`**：从 83 行方法笔记升级为人物引擎主文档——八项控制模块、不可变/可变属性二分、A01–A12 资产体系与版本规则、失败对阵、比例参考、人物专项验收摘要。
- **`workflows/face-replacement.md`**（即 identity-replacement，不另建重复文件）：加入图一 **22 项默认保护清单**、只解锁点名项规则、9 项禁止擅自操作、六类典型问题（贴纸脸/曝光不一致/平光过匀/头部过大/五官像但整体不像/角度不一致）、可控与不可保证对照、重试上限。
- **`workflows/multi-character.md`**：新增身份隔离八条规则、T11/T12 速查、双人直出方案、多人翻车专项（串脸/服装串位/人数漂移/顺序反/光不统一/透视）。
- **`scripts/validate_skill.py`**：必需文件清单扩到 61 文件级别（含新参考/工作流/模板/测试/说明）；新增 JSON 可解析性检查、18 模板计数检查、八项模块与工作流关键章节检查、SKILL.md 人物引擎入口检查。
- **`tests/run_offline_tests.py`**：支持四套用例文件、`must_include` 断言与按套件汇总。

### 未验证 / 限制（Unverified）

- 18 个提示词模板与全部人物工作流**仅通过离线规则校验**，未做真实 Midjourney 出图与真实网页操作测试；真实效果需用户授权并手动生成后回传复核。
- 两篇指令指定的 Reddit 帖（r/aifilmmaking `1ysxhae`、r/midjourney `1yvkzv7`）返回 403/登录墙，未读取正文、未引用其内容；已记录在 `references/creator-methodology.md` 与 `docs/KNOWN-ISSUES.md`。
- 社区方法（Fast Hours Ep.94、sureprompts、aistheticos、aeliavision、Compendium、Glibatree）均标注为社区经验/观点，不当作官方能力。
- `--thinking` 与 Edit Model 同用、Edit Model 是否存在隐式参考权重：官方未说明，不推荐、不发明。

## [1.0.0] - 2026-12-30

首个 V9 版本。由 `pbotsaris/midjourney-skill`（V8.2 基线，下称"原项目"）升级重构，**不是简单改版本号**。

### 新增（Added）

- 完整目录架构：`SKILL.md` + `references/`（15）+ `workflows/`（12）+ `templates/`（5）+ `scripts/`（2）+ `tests/` + `docs/`。
- 渐进式加载：`SKILL.md` 只放规则/路由/输出契约；按任务路由只加载需要的文件。
- V9 能力：`--thinking`（Image 药丸开关，GPU SD 约 2.5 分钟 / HD 约 3.5 分钟）、Live Preview（不兼容附件与 seed）、4K Upscaler（SD×4 / HD×2，1:1 达 4096×4096，约 2.5 分钟）、`--tile x` / `--tile y`（单向铺砖，V8.X+）、提示词上限 4,096 字符（V8.X 为 1,024）。
- 网页新版地图：提示栏五药丸（Image / Attachments / Styles / Personalization / Settings）、图片详情页 Creation actions（Vary / Upscale 4K / Rerun Standard+Thinking / Edit Model 指令框 / Select / Reframe / Add / Change Style / Animate / Remix / Run batch as HD）、文件夹与共享、Organize 的筛选/保存搜索/批量操作。
- Edit Model 工作流：最多 4 张 Edit 图、自动沿用首图比例、`--tile` 不兼容、结果不支持 Remix、`--raw` 建议、Discord `--edit`。
- 人物替换 / 多角色 / 光影修正 / 质检 四套方法论：身份锚点、配光五要素、失败模式对阵表、100 分制评分与一票否决。
- 离线校验工具：`scripts/validate_parameters.py`（语法、V9 支持度、取值范围、冲突）、`scripts/validate_skill.py`（结构、元数据、引用完整性、自测）。
- 20 项回归用例（23 条离线断言，含反例）+ 回归报告；明确区分离线与真实网页测试。
- 文档：`INSTALL.md`（Windows 11 + Codex）、`docs/UPGRADE-V8.2-to-V9.md`、`docs/KNOWN-ISSUES.md`、`SOURCE-LICENSE.md`、`references/official-sources.md`。
- 合规章节：ToS 第 1 条与社区准则的自动化红线、肖像与素材授权、不新增付费服务。

### 变更（Changed）

- 模型事实：默认模型 V8.2 → **V9**（2026-12-09）；V9 图片编辑由更新后的 **V8.2 Edit Model** 执行。
- 放大：原项目 Subtle / Creative 2K 放大 → **4K Upscaler**（V8.X 也已替换）；Draft 图只能升到 HD。
- 分辨率：新增 `--draft`（V9 形态：24 张 / 0.5 分钟 / 512 级 / 仅网页）；HD 成本更新为约 2 分钟（V8.x 为 1.3 分钟）。
- 参考图体系：原项目"Image Prompt / `--sref` / `--oref` / Describe" → 新体系 **Edit Model（"Edit with prompt"）/ Inspiration（"Use for inspiration"）/ Style Reference / Moodboard / Personalization**；`--oref` 在 V8.X/V9 已移除。
- 编辑：原项目 Editor（Light Editor / Full Edit tab、Layers、Retexture、Vary Region、Pan、Zoom Out）→ 新版图片详情页 + V8.2 Edit Model；Retexture 仅 V7 及更早。
- 变形（Variations）：Discord `V1–V4` 说法 → 网页为 Vary（Subtle / Strong 语义）与 Remix（Creation action）。
- Remix：由"设置里的模式开关" → 网页上作为 Creation action（Subtle / Strong），并注明 Edit 结果不兼容。
- 质量验收：从无到有建立 100 分制（人物一致性 25 / 光影 20 / 结构与比例 15 / 构图 15 / 服装道具场景 10 / 皮肤材质 10 / 艺术表现 5）与 5 条一票否决。
- 提示词引擎：从"通用提示词规则"升级为"V9 描述式 vs Edit Model 指令式"双体系，含参考图反向分析、参数推荐、兼容性检查、失败诊断、变体生成。

### 移除 / 标记失效（Removed / Deprecated）

- 从 V9 建议中移除：`--cref`、`--cw`（仅 V6）、`--oref`、`--ow`（仅 V7）、`--quality` / `--q`（V7）、`--turbo`（V7 及更早）、`--stop`、`--sameseed`、`--uplight`、Style Tuner 的 `--style <code>`、`::` 权重、`--niji` 与 V9 混用、Retexture、Draft Mode 的 V7 旧形态、Tiled 的 Subtle/Creative 放大、`/describe` 作为主路径（改为 Describe 拖拽/右键/预览图 "Describe and send"）。
- 原项目中"V8.2 quick parameter reference"里 `--oref`/`--ow` 的建议（V8 时代已属过渡写法）不再沿用。

### 未验证 / 保留说明（Unverified）

- 未执行任何真实 Midjourney 网页点击与图像生成（不消耗 GPU、不违反 ToS）；所有"真实网页/视觉"测试项标记为未执行。
- `--sv` 在 V9 的行为、`--repeat` / `{}` 的 V9 细则、`--exp` 的数值范围：官方现行页未单独说明，标"未单独核验"。
- 官方文章间存在的旧文残留（Change Style 成图版本、Edit Model 兼容版本表述、"New for V9" 的 Live Preview 版本）逐条记录在 `docs/KNOWN-ISSUES.md`。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
