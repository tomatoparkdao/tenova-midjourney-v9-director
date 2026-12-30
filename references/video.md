# 图生视频（Video / Animate）

核验日期：2026-12-30。来源：Video、Version、GPU Speed、Modifying Your Creations、Creating on Web。

## 1. 基本事实

- 一张图变 **5 秒**视频；可带文字提示，也可留空让模型发挥。
- 每次 Extend **+4 秒**，最多 4 次 → 最长 **21 秒**；每次 Extend 的 GPU 成本与首次生成相同。
- 任何图库里的图都能 Animate，不限生成版本。
- 源图的图片参数在生成视频时**自动剥离**。
- 视频提示词只认：`--motion low|high`、`--raw`、`--loop`、`--end URL`、`--bs 1|2|4`。Inspiration / Style Reference / Omni Reference 不适用于视频（只有首帧，可选尾帧）。

## 2. 网页操作

### A. 给 Midjourney 生成的图做视频
1. 点开图 → 展开 **Animate** 面板（Creation actions 里）。
2. 可选项：写运动提示词；选尾帧；勾 Loop；设为 HD；选 Motion。
3. 点 **Animate** 生成。

### B. 用自己的图
1. Image 药丸 → Create 切到 **Video**。
2. Size 选 SD（480p）或 HD（720p；Standard/Pro/Mega 可用）。
3. **Start frame** 从上传库里选首帧。
4. 可选：提示词、End frame（None / Loop / 另一张图）、Motion。
5. Enter 或发送。

### C. 延展与下载
- 悬停视频卡片或打开视频右侧面板：**Extend Auto**（沿用原提示）、**Extend Manual**（改提示词后延展）。
- 下载：Download for Social（优化 mp4）、Download Raw Video、Download Gif（旧文所列，以实际界面为准）。

## 3. 参数

| 参数 | 值 | 默认 | 说明 |
|---|---|---|---|
| `--motion` | `low` / `high` | low | low：静物、轻微移动、慢运镜；high：大运镜、大动作，易不真实/崩坏 |
| `--raw` | 开关 | 关 | 减少额外创意，按提示词更字面地动；产品/logo 首选 `--motion low --raw` |
| `--loop` | 开关 | 关 | 首尾同帧，无缝循环 |
| `--end URL` | 图片 URL | 无 | 指定尾帧（网页用 End frame 选图） |
| `--bs` | 1 / 2 / 4 | 4 | 每条提示产出几条视频；省 GPU 用 1 或 2 |
| `--video` | 开关 | — | Discord 用：图片 URL 放开头 + `--video` |

## 4. 成本表（批量 4 条）

| 分辨率 | `--bs 4` | `--bs 2` | `--bs 1` |
|---|---|---|---|
| SD（480p） | 约 8 分钟 GPU | 约 4 分钟 | 约 2 分钟 |
| HD（720p） | 约 26 分钟 | 约 13 分钟 | 约 7 分钟 |

套餐：所有档位可在 Fast 下做视频；Relax 视频（仅 SD）需 Pro/Mega；HD 视频仅 Standard/Pro/Mega 且仅 Fast。

## 5. 分辨率

SD = 480p，HD = 720p；成片比例跟随首帧（可能微调）。

| 首帧比例 | 视频比例 | SD | HD |
|---|---|---|---|
| 1:1 | 1:1 | 624×624 | 960×960 |
| 4:3 | 77:58 | 720×544 | 1104×832 |
| 2:3 | 2:3 | 512×768 | 784×1168 |
| 16:9 | 91:51 | 832×464 | 1280×720 |
| 1:2 | 1:2 | 448×880 | 672×1360 |

## 6. 运动提示词写法

- 首帧已决定画面内容，提示词只写**运动与变化**：`camera slowly pushes in as steam rises from the bowl`、`her hair sways gently in the breeze, she blinks and smiles slightly`。
- 一段只写 1 个主运动 + 1–2 个次运动；不要写剪辑/转场/多个镜头（单条视频无法切镜）。
- 产品/人像特写：`--motion low --raw`，避免包装文字与五官被扭。
- 需要"从 A 到 B"：用 `--end`（或网页 End frame）给尾帧，提示词写中间过程。
- 要循环的动效（水流、火焰、发丝、飘带）：`--loop`。

## 7. 前置视觉设计（图生视频的前一张图）

视频的质量上限由首帧决定：
1. 首帧用 V9 生成，构图留"运动空间"（人物朝向侧留白、镜头推进要有可推的近景层次）。
2. 首帧文字/logo 越少越好，小字在运动中必糊。
3. 需要复杂运镜时，先在首帧里把前景/中景/背景的层次做出来，再让镜头"push in / pull back / orbit"。
4. 首尾帧风格、光线、色调必须一致，否则 Extend 会跳。

## 8. 常见错误

| 症状 | 原因 | 改法 |
|---|---|---|
| 五官/文字扭动 | `--motion high` 或提示词写太猛 | `--motion low --raw`，提示词只写细微动作 |
| 画面几乎不动 | low motion + 静物提示 | 改 high，或写明镜头运动 |
| 延展后跳画 | 尾帧/提示不连贯 | Extend Manual 沿用同一运动描述；用 `--end` 对齐尾帧 |
| 有残留旧参数 | 以为图片参数会生效 | 图片参数会被剥离，视频只认 5 个参数 |
| 成本爆表 | 默认 `--bs 4` + HD | 先 `--bs 1` 试方向 |

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
