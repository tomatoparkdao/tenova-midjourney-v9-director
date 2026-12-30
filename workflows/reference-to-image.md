# 工作流：参考图生成（Inspiration / 多图融合 / 风格迁移）

适用：给一两张图，"按这个感觉/构图做一张新的"；不需要严格锁定身份时。要锁定人物身份请走 `face-replacement.md` 或 `multi-character.md`。

## 1. 先判断参考图的意图

| 用户想借什么 | 用哪种输入 | 关键参数 |
|---|---|---|
| 内容、构图、配色 | Inspiration（Use for inspiration） | `--iw 0–3`（默认 1） |
| 只借风格、质感、光线 | Style Reference | `--sref` + `--sw 0–1000` |
| 品牌/项目整体气质 | Moodboard / Personalization | `--p mID` / `--p` + `--s` |
| 要精确改这张图 | Edit Model | 图片详情页指令框 |
| 把图二的人放进图一 | Edit Model 多图 | 见 `face-replacement.md` |

## 2. 参考图分析（先做，30 秒）

按 `templates/reference-analysis.md` 记 8 项：主体、姿势、构图/机位、镜头/景深、光线、色彩、服装道具、场景材质。然后明确三件事：

- **锁定**：必须继承的 1–2 项（如"构图 + 暖色光"）
- **重建**：要换掉的主体/场景
- **借用**：只借感觉的部分 → 交给 sref

## 3. 三种用法与写法

### A. 单图 + 文字（Inspiration）
文字要描述**完整目标画面**，而不是"把这张改成…"。

```
a ceramic bowl of beef noodles on a dark walnut table, steam rising,
warm side-backlight, 45-degree angle, 100mm macro, shallow depth of field
--ar 4:5 --iw 0.8 --raw --s 120
```
- `--iw` 0.5–1.0：借构图但不被原图内容绑死；1.5–2.5：强影响原图结构；>2.5：接近复刻（无必要不用）。
- 参考图裁成目标 `--ar`。

### B. 多图无文字（融合）
2 张以上直接并列（Attachments 全选 "Use for inspiration"，不加文字）：像 `/blend`，适合快速看两种视觉的混合。注意纯图提示与 `--s`、`--weird` 不兼容。

### C. 多图 + 文字（指定分工）
```
[图1] 提供场景与光线，[图2] 提供配色与材质，文字指定主体
```
- 上传顺序即优先级；文字补参考图里没有的细节。
- 图超过 2 张时，用文字写清"foreground …, background …"避免模型平均化。

### D. 风格迁移（只借皮）
- 把参考图放入 Styles 药丸（或 `--sref`），文字描述**新内容**，文字中只保留 1–2 个与参考一致的风格词去"激活"审美（如 `muted earthy palette, soft overcast light`）。
- `--sw` 从 100 起步，每次 ±50 调整；`--s` 不要同时拉太高（会盖过参考）。
- 参考：`references/style-reference.md`。

### E. 品牌系列感（Moodboard / 风格码）
- 一组图 → Moodboard（`/moodboards` 建板）→ `--p mID --s 150`。
- 单张图反复用 → 用稳定风格码或 Style Creator 生成码；同系列固定 `--sref` + `--sw` + `--s`。

## 4. 参数起点

| 目的 | 参数组合 |
|---|---|
| 借构图、换主体 | `--iw 1 --raw --s 100 --ar 目标` |
| 借风格 | `--sref URL/码 --sw 150 --s 100 --ar 目标` |
| 强融合两图 | 两张 Inspiration，无文字，`--ar 1:1` |
| 系列统一 | 固定 `--p mID` 或 `--sref 码`，固定 `--s`，只改文字主体 |

## 5. 输出与下一步

1. 给分析表（锁定/重建/借用）。
2. 给提示词 + 参数。
3. 告诉用户在 Attachments 里把每张图的类型勾对（最容易错的一步：默认是 "Edit with prompt"）。
4. 首轮看：主体是否被参考图内容污染、构图是否继承、色彩是否跑偏；再调 `--iw` 或 `--sw`。

## 6. 常见错误

| 错误 | 修法 |
|---|---|
| 用了 Inspiration 却期待保留原图主体 | 改用 Edit Model |
| 参考图带水印/文字被带进新图 | 先裁掉；`--no text, watermark` |
| `--iw` 高 + 文字很细 | 文字会被忽略；降 `--iw` 或改用 Edit Model |
| 纯图提示加了 `--s 300` | 不兼容 `--s`/`--weird`，去掉 |
| 多图风格冲突 | 只保留一个风格来源，或先用 Moodboard 统一 |

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
