# 工作流：单人物一致性（数字演员主流程）

适用：同一人物跨角度、景别、服装、场景、日夜、表情的一致性生成（T01–T07、T13 关键帧、T14、T15）；也是数字演员建档的入口。人物替换见 `workflows/face-replacement.md`，多人见 `workflows/multi-character.md`，漂移修复见 `workflows/identity-drift-recovery.md`。

**硬规则**：全程用 Edit Model（最多 4 张 Edit 图，首图定 AR）；不用 `--cref/--cw/--oref/--ow`；每镜从母版出发，不用上一张成图当身份源；不自动提交、不耗 GPU。

**V1.3 审美自由口径**：默认**最小约束**——只写身份句 + 目标场景/动作/情绪，默认只带 `--ar`；`--raw` 只在出现漂移（变年轻/变美/磨皮/不听指令）或模式 B 复现时加；未点名的场景氛围、服装风格、构图与光由 V9 发挥，不写镜头/布光/调色块。详见 `references/aesthetic-freedom.md`。

## 0. 输入分诊（先定身份源）

| 情况 | 身份源 | 第一步 |
|---|---|---|
| 真实人物、有清晰正脸照片 | 原始照片 = A01 最高基准 | 直接用清晰原图建母版，生成后请用户确认"像不像" |
| 真实人物、只有糊图/合影/侧脸/重美颜 | 先修母版 | 用最清晰的一张做 Edit 母版（见第 1 步），确认后才可用 |
| 虚构人物、第一次定稿 | 初始批准母版 | 先 V9 文生图出形象，挑中后冻结为 `master_v1` |
| 已有生成角色 | 已批准母版（不是最新一张成图） | 查资产清单找到 `status=approved` 的那张 |

缺什么最多问 3 件事：谁（身份源）/ 要什么（角度·景别·服装·场景·情绪）/ 必须保留什么。用户没说就按默认推进并写明假设。

## 1. 建立/校验身份母版（`master_v1`）

**目标**：一张中性、平光、正脸、纯背景、无遮挡、皮肤真实的标准像；后续所有镜头都从它出发。

真实人物（从一张清晰原图出发，Edit Model）：
```
clean studio identity portrait of the person from image 1, facing the camera straight on,
neutral relaxed expression, eyes open and looking at the lens, hair away from the face,
even soft frontal light, plain light grey background, shoulders square to camera,
85mm lens, natural skin texture with visible pores, no retouching, keep the exact facial
structure and apparent age of image 1
--ar 4:5 --raw
```
虚构人物（V9 文生图定形象，不要加旧参数）：
```
identity reference portrait of a [age] year-old [gender], [face shape], [3–4 anchors: hair, brows, eyes, nose, jaw, skin, mark],
neutral expression, facing the camera, even soft lighting, plain light grey background,
85mm lens, natural skin texture, documentary realism
--ar 4:5 --s 80 --raw
```
**确认关口**：把成图与身份源并排看（用户确认或截图核对）——脸型、眉眼、鼻、下颌、年龄感、肤色六项对得上才可命名为 `v01` 并写入资产清单；**未经人工确认，AI 生成图不得替换原始真人母版**。母版确认后冻结：改发型/年代/主造型 → 新建 `v02`，不覆盖。

## 2. 写身份档案（固定短语，逐字复用）

用 `templates/character-profile.json` 填：
- `character_id`、`identity_master`（版本号 + 文件）
- 3–5 个 `identity_anchors`（英文短语，如 `square jawline`, `side-parted short black hair`, `thick straight eyebrows`）
- `identity_locked`：年龄区间、脸型骨相、五官、发际线、肤色肤质、体型头身比、辨识特征
- `mutable`：服装、配饰、妆容、表情、姿态、场景、光线、发型（造型级）
- `prohibitions`：禁止年轻化、网红脸、磨皮、放大头部、擅自换装/换景

**原则**：换场景/换镜时只改场景、动作、镜头与光；身份短语一字不改。要改造型就改 `mutable` 字段并记版本。

## 3. 选参考策略

按 `references/reference-image-strategies.md` 决策：
- 只保脸的特写/半身 → **M1**：正脸或目标角度母版 1 张做 R1。
- 要全身/体型/换装 → **M2**：全身母版 R1 + 正脸母版 R2（或服装图单列 R2）。
- 多角度批量/多人 → **M3**：先做合格 Character Sheet。
- 任何"抢脸、糊脸、串脸" → 先减参考图；最多 2 张身份图。

## 4. 生成指令（模块化，只写改动 + 保留 + 光）

```
[身份指令] keep the exact identity of the person from image 1: [3–5 anchors], same apparent age.
[目标画面] show [him/her] [景别/机位/动作/表情] in [场景], wearing [固定服装短语 if unchanged].
[允许修改] change only [本次变量：angle / outfit / scene / expression / time of day].
[禁止修改] keep [face structure, hair, skin texture, body proportions, (pose if needed)] unchanged;
            do not beautify, do not change age, do not enlarge the head.
[摄影光影·可选] 仅在用户点名要某种光、或场景光必须重述（换场景/夜间、出现贴脸感）时写：
            [主光方向/光质/色温], [环境反射光]。模式 A 默认整行不写。
[参数] --ar [目标]   （漂移或复现时再加 --raw）
```
要点：正文是动词指令；不堆 `masterpiece / 8k`；一次只改一类变量；首图决定 AR，不沿用默认 AR；镜头块不是默认项——写 `85mm` 只在用户点名或需要稳定透视时。

## 5. 七类镜头速查（T01–T07）

> 下表"参数"列的 `--raw` 为**漂移时 / 模式 B 复现时**的加强项；模式 A 首轮只写 `--ar`，外观（光/色/构图细节）交给 V9。

| 场景 | 参考图（R1/R2） | 指令核心 | 参数 | 常见坑 |
|---|---|---|---|---|
| **T01 正面特写** | R1 正面母版 | 保持身份与中性光；只改景别/背景 | `--ar 4:5 --raw`，先 SD | 母版平光直接进场景 → 要重述场景光 |
| **T02 45° 特写** | R1 45° 母版（没有则 R1 正面母版 + 明确 "turn to a 45-degree three-quarter view"） | 允许改角度；禁止改脸型五官 | `--ar 4:5 --raw` | 大角度同时换光换景 → 脸漂；一次只变角度 |
| **T03 侧面特写** | R1 侧面母版（没有则先由 45° 逐级建） | 只转角度；保留鼻梁/下颌轮廓 | `--ar 4:5 --raw` | 90° 直转易变脸；缺耳/颈线崩 → 复检后重出 |
| **T04 全身远景** | R1 全身母版；R2 正脸母版（只取脸） | `match the head-to-body ratio of image 1`；全身 7.5 头身 | `--ar 2:3` 或 `9:16 --raw` | R1 是特写导致头大；用 R2 当首图会放大头 |
| **T05 换装** | R1 身份母版；R2 无脸服装图（可选 R3 全身母版） | `take only the outfit from image 2; keep face, hair and body from image 1` | `--ar 4:5` 或 `2:3 --raw` | 服装图的脸/姿势带过来 → 换无脸服装图；发型逐字写死 |
| **T06 换场景** | R1 身份母版；R2 空场景板（可选） | 新场景 + 重述场景光；人物不变 | 场景 AR（`16:9`/`4:5`）`--raw` | 场景板里有人 → 只换空景；光没重述 → 贴图感 |
| **T07 日景 vs 夜景** | 同 R1 身份母版；夜景可加 R2 夜景空镜 | 只改时间与光：色温、光位、光比全换 | 同系列 AR `--raw` | 只写 "night" 不写光 → 脸色不变；夜景要冷环境 + 暖实用光分层 |

**T07 示例（夜景换光，不换脸）**：
```
keep the exact identity of the person from image 1: [anchors], same apparent age and face shape.
show them at night on the same narrow street, medium shot, chest up.
Change only the time of day and lighting: cool blue ambient night light, warm tungsten practical
from the shop window on camera right as the key, soft shadow falling to camera left,
subtle cool rim on the hair, natural skin texture, realistic catchlights, no flat front light.
Keep the face, hair, body proportions and clothing from image 1.
--ar 4:5 --raw
```

## 6. 质检、修补、归档

1. 出图后先过 `templates/character-quality-review.md`（7 项，35/15/15/10/10/10/5）：先判 6 条硬性不合格，再逐项打分；无法看图 → 标"待人工验收"。
2. 不过 → `workflows/identity-drift-recovery.md`：先定位失败类型，只修对应模块；同类错误最多修 2 次，之后换参考策略或请用户确认，不自动继续。
3. 通过 → 用户确认后把成图登记为资产（表情/服装/角度/场景），写入 `templates/character-asset-manifest.json`；**只有经确认的图才能升级为后续镜头的母版**。
4. 最终定稿后才做 HD / 4K 放大（4K 约 2.5 GPU 分钟），放大后再对照母版复检一次；需要视频 → `workflows/cinematic-continuity.md` 与 `workflows/image-to-video.md`。

## 7. 输出契约

对用户交付：① 一句话方案判断；② 可直接粘贴的指令（标注图 1/图 2 各是什么、参数、成本）；③ 参考图编排表（每张图职责）；④ 验收要点（3–5 条，含硬失败）；⑤ 下一步在网页哪里操作（Attachments → Edit with prompt → 发送；详情页 Select/Add）。未看图不报分数、不报相似度。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
