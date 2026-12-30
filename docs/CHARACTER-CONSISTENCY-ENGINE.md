# 人物一致性引擎（Character Consistency Engine）说明

版本：V1.4（2026-12-30）｜适用：TENOVA Midjourney V9 Director V1.4（引擎自 V1.1 引入，V1.2 接入 Operator，V1.3 接入审美自由）。本文件解释引擎的结构与使用方式；操作细则在 `references/`、`workflows/`、`templates/`。V1.2 的 Operator 接入见第 10 节，V1.3 的审美自由机制接入见第 11 节。

## 1. 它解决什么问题

Midjourney V9 **没有**"人物锁定"参数。官方现行机制只有一条：用 Edit Model 附件（最多 4 张）做参考图生成/编辑，由随 V9 更新的 V8.2 Edit Model 执行；官方只承诺"更好地保持跨场景的脸与角色"，没有相似度指标。因此人物一致性不是"找一个锁脸参数"，而是：

> **身份资产（母版/档案/版本）× 参考图编排（一图一职责）× 指令约束（锁什么/改什么/光怎么配）× 验收与最小修复 × 跨镜连续性纪律。**

## 2. 引擎的五个部件

| 部件 | 文件 | 作用 |
|---|---|---|
| 官方事实基线 | `references/v9-official-capabilities.md` | 官方原文要点、兼容矩阵、官方未承诺项、网页路径 |
| 操作机制 | `references/v9-character-consistency.md` | 4 图机制、可控/不可保证、局部 vs 整体、旋钮用法 |
| 方法与证据 | `references/creator-methodology.md` | 官方现行/官方历史/社区实测/社区观点四级证据；采纳与拒绝清单 |
| 参考图编排 | `references/reference-image-strategies.md` | A–J 十种任务的槽位、开关、AR、冲突回退；M1–M3 三种打法 |
| 引擎主文档 | `references/character-consistency.md` | 八项控制模块、身份锚点、资产体系、失败对阵、比例参考 |

工作流：`workflows/character-consistency.md`（单人物主流程）、`workflows/face-replacement.md`（精确换人）、`workflows/multi-character.md`（多人隔离）、`workflows/cinematic-continuity.md`（连续短剧十阶段三闸门）、`workflows/identity-drift-recovery.md`（漂移修复）。

模板：`templates/character-profile.json`、`templates/character-asset-manifest.json`、`templates/reference-image-plan.md`、`templates/cinematic-prompt-templates.md`（18 个模板）、`templates/character-quality-review.md`。

## 3. 八项控制模块（Skill 工作流能力，非官方参数）

Identity Lock（身份）→ Anatomy Lock（结构/头身比）→ Costume Lock（服化道）→ Composition Lock（构图/姿势）→ Lighting Match（光影融合）→ Multi-character Separation（多人隔离）→ Temporal Consistency（时序连续）→ Identity Drift Recovery（漂移恢复）。执行顺序：先身份、再构图、再光、再结构/服装；前一项未过不精修下一项。

## 4. 数字演员资产体系

- Character ID：`CHR-{项目}-{3位序号}`；资产 12 类（A01 原始真人身份母版、A02 正面特写、A03 45°、A04 左右侧面、A05–A07 全身正/侧/背、A08 三视图、A09 表情、A10 服装、A11 发型、A12 身份档案）。
- 按需建立，不一次铺满；对白特写最小集 = A02 + A12。
- A01 原始真人参考图是最高身份基准；**未经人工确认不得用 AI 生成图替换**；母版只升级不覆盖（v02 另建，旧版 deprecated）。
- 身份档案区分**不可变身份属性**（年龄区间、骨相、五官、发际线、肤色、头身比、辨识特征）与**可变造型属性**（服装、配饰、妆容、表情、姿态、场景、光、发型变化需升版）。
- 防累积漂移：每镜从母版重开；连续链式编辑 ≤2 代；每 3–5 镜抽检对照 A01。

## 5. 参考图智能编排

按 A–J 任务类型自动决定 R1–R4 的职责、是否需要 sref/Moodboard、`--raw`、`--thinking`、AR 与冲突回退。核心结论：

- **M1 单张标准母版**：特写/表情/同装跨景的默认基线，冲突最少。
- **M2 多张独立参考**：最多 2 张身份图 + 1 张不同职责（服装/场景），出现抢脸立即减图。
- **M3 多角度 Character Sheet**：适合多角度批量、多人同框；前提是拼板本身经人工验收、每张脸足够清晰。
- 不是"越多越好"；每张图一职责；首图定 AR；Edit 流程不加 `--thinking`。

## 6. 精确人物替换

图一 = 视觉基准，图二 = 身份参考。默认锁定图一 **22 项**（画幅、构图、焦段透视、姿势、头角度、视线、头身比、画面占比、服装、发型、妆容、配饰、道具、场景、背景、主光方向、明暗、反射光、景深、调色、材质、摄影质感）；用户点名才解锁对应项。默认禁止年轻化、网红脸、磨皮、放大头部、下颌变形、姿态/背景/服装/光影重设计。六类专项问题（贴纸脸、曝光不一致、面部光过匀、头部过大、五官像但整体不像、角度不一致）各有最小修法；明确区分"指令可控"与"模型不保证"。

## 7. 验收与纠错

- 人物专项 100 分（内部标准，非官方）：身份 35｜结构与头身比 15｜摄影光影融合 15｜构图与姿势 10｜服化道 10｜真实感与材质 10｜跨镜头连续性 5；缺项按权重重算。
- 6 条硬性不合格一票否决；不能看图 → 标"待人工验收"；不输出相似度百分比。
- 纠错：按失败症状定位模块 → 最小修复（一次只改一处）→ 同类错误最多修 2 次、单图最多 3 轮 → 仍不过换参考策略/回母版/请用户确认；**不自动提交、不自动耗 GPU**。

## 8. 影视连续性

十阶段：数字演员资产 → 剧集角色档案 → 场景资产 → 服装连续性档案 → 镜头任务 → 参考图选择 → V9 提示词 → 静态关键帧 → 人物一致性验收 → 视频交付。三闸门：G1 身份闸（建档确认后才批量分镜）、G2 关键帧闸（静态验收通过才做视频）、G3 资产闸（仅批准资产可成为母版）。尾帧可作下一镜的光/服装/场景连续性参考，但不得替代母版成为身份源。

## 9. 证据与限制（如实说明）

- 本引擎的所有"模块/闸门/规则"是工作流方法，不是 Midjourney 官方功能。
- 18 个模板与全部工作流已通过离线规则校验（参数合法性、文档关键词覆盖），**未执行真实出图与真实网页操作测试**；真实效果需用户授权后人工生成并回传复核。
- 两篇指令指定的 Reddit 帖在当前网络环境不可读（403/登录墙），未引用其内容，已记录在 `references/creator-methodology.md` 与 `docs/KNOWN-ISSUES.md`。
- 运行 `python scripts/validate_skill.py` 与 `python tests/run_offline_tests.py` 可复现校验结果。

## 10. Operator 接入（V1.2）

人物引擎在 Operator 模式下的调用顺序固定为：

1. **通卡/参考图进入** → `references/character-card-parsing.md` 判 T1–T7、解析 12 项属性 + 3–5 锚点、只裁不缩派生单图（原始通卡保留）；AI 通卡不得未经确认当母版。
2. **选攻略** → `references/character-playbook.md`（P01–P16；换人默认 P07，贴纸脸 P08，漂移 P12，头大 P13，多人 P09/P10，连续 P11）。
3. **定参考方案** → `references/reference-image-strategies.md` §0 六类角色 + §1 A–J 编排；一图一职责、身份图 ≤2、总附件 ≤4。
4. **执行** → `workflows/operator-session.md` 17 步：G0 授权 → 只读核对 → 写指令并校验 → **提交前确认** → 实看候选 → 人物专项评分 → 归因最小修复（同类 ≤2、单图 ≤3 轮）→ 只保存合格图 → 报告与案例日志。
5. **留痕** → `templates/case-log.json` 记录策略/提示词/参数/失败/修复/验收与 S/B/G 等级；连续 2 个不同任务的 G 验证才可把攻略升为优先。

边界：没有任何官方"锁脸"参数；Operator 只改变"谁在网页上点"，不改变 V9 的能力边界、评分硬门槛、母版确认规则与 ToS 限制。

## 11. 与审美自由机制的接口（V1.3）

V1.3 最高原则 **Identity Consistency × Aesthetic Freedom**（`references/aesthetic-freedom.md`）不削弱本引擎，只重新划定它的作用域：

| 引擎模块 | 在 V1.3 下的作用域 |
|---|---|
| Identity / Anatomy | **不变，永远是硬约束**（身份 35 分硬门槛、头身比、年龄、禁美颜/年轻化） |
| Costume / Composition | **按模式**：模式 B 复现时锁定；模式 A/C 仅在用户点名时锁定，否则交给 V9 |
| Lighting Match | 模式 B 锁定原图光；模式 A/C 仅在出现"贴脸感/光不融"或用户点名时执行配光修复 |
| Multi-character / Temporal / Drift Recovery | 不变；但漂移修复的触发明确为"身份失败/点名项未达/技术缺陷"，审美偏好不触发 |

- `--raw`/`--s` 归属：由"人物任务默认"改为"漂移/复现时启用"（`workflows/character-consistency.md`、`references/v9-character-consistency.md`、攻略库 §0.1 已统一）。
- 人物专项验收单新增 §2.5 按模式取分：A 模式评"成立自洽"，B 模式评保真，C 模式评点名项。
- 引擎的八模块、十二类资产、22 项保护清单、十阶段三闸门、100 分制权重、6 条硬失败、重试上限均**保留**。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
