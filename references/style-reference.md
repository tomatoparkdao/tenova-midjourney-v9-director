# Style Reference（`--sref`）与风格码

核验日期：2026-12-30。来源：Style Reference、Parameter List、Version 9 公告、Creating on Web。

## 1. 作用

- 只迁移"美学"：色彩、媒介、纹理、光线、整体气质；**不迁移物体与人物**。
- 兼容版本：V6 及以后（V9 官方公告：旧风格码与个人化"应完全兼容 V9"）。
- 必须搭配文字提示。V9 里文字可以写得更具体（主体、构图、材质），但**不要堆与风格参考冲突的风格形容词**。

## 2. 网页操作（新版）

1. 点 Imagine bar 下 **Styles** 药丸。
2. 选风格：
   - 风格参考图：Uploads 标签选已上传图 / 上传新图 / Liked 图。
   - 风格码：For you、Liked styles 标签，或搜索整个风格库。
3. 可选：拖底部 **Style weight** 滑块（= `--sw`）。
4. 多个风格会混合：每个风格左侧有独立贡献滑块，底部滑块控制整体强度。
5. `Preview` 预览单个风格在当前提示词上的效果；`Preview all` 批量预览。
6. 悬停点爱心 → 进 Liked styles；`X` 移除单项，`Clear all` 清空。
7. 取数字码：右键风格缩略图 → **Copy Style code**。

## 3. 参数

| 参数 | 取值 | 默认 | 说明 |
|---|---|---|---|
| `--sref` | 图片 URL、数字风格码、`random`；多个用空格并列 | 无 | `--sref random` 每次抽一个随机风格；与排列组合 / `--repeat` / Draft 同用时，每张图各抽不同码 |
| `--sw` | 0–1000 | 100 | 对风格图与风格码都生效；**与 Moodboard 不兼容** |
| `--sv` | V7 文档：6 个版本，默认 6；`--sv 4` 为 2025-06-16 前的旧 V7 sref 模型；V6：默认 4 | 见左 | 仅 `--sv 4` 与 `--sv 6` 支持风格码与 `--sref random`；`--sv` 与 Moodboard 不兼容。**V9 下的 `--sv` 行为官方未单独说明**（见 KNOWN-ISSUES） |

Discord 可按单图加权：`--sref URL1::2 URL2::1`（这是 sref 的权重语法，不代表 `::` 多提示权重在 V9 恢复）。

## 4. 风格码（Style codes）

- 每个风格码有数字 ID；风格库里的码还有名字（如 "teal cyan comic art"），网页提示词里显示名字而非数字。
- 可混用多个码、码与图混用，再用 `--sw` 调强度。
- **不能**从自己上传的图"生成"风格码；想造自己的码用 **Style Creator**。
- 浏览：Explore 页 → Styles 标签；点赞后进入 Styles 菜单的 Liked styles。
- 2025-06 之前的老风格码需 `--sv 4` 或切 V6 才接近原貌。

## 5. 写法示例

```
editorial portrait of a ceramicist in her studio, hands dusted with clay,
soft north-facing window light, muted earth palette
--sref 2708276657 --sw 180 --ar 4:5 --s 120
```

反例：`the look of this image but a dog`、`copy this style and make a bunny`（把风格参考当编辑指令写，效果差）。
正例：`detailed portrait of a dog`、`ballpoint pen sketch of a bunny`（描述内容 + 让 sref 管风格）。

## 6. 与其他工具的组合

| 组合 | 是否可行 | 注意 |
|---|---|---|
| sref + Edit Model | ✅ | 写编辑指令时把风格词也写进去"激活"审美；`--raw` 提升指令服从 |
| sref + Inspiration 图 | ✅ | 内容由灵感图与文字给，风格由 sref 给，各司其职 |
| sref + Personalization | ✅ | 两者会争夺"风格话语权"，先低 `--sw` 试，再调 `--s` |
| sref + Moodboard | ❌ | Moodboard 不接受 `--sw` / `--sv`；用 `--s` 控制情绪板强度 |
| sref + 高 `--s` / `--exp` | ⚠️ | 高 stylize 会盖过参考，需要同步提高 `--sw` |

## 7. 实操判断

- 风格"像但不够"→ 先加 `--sw`（每次 +50），不要先加风格形容词。
- 风格"像但主体被带偏"→ 降低 `--sw`，把主体、构图写具体，或 `--raw`。
- 色彩被带偏但质感对 → 在文字里明确目标色（`muted olive and warm grey palette`）。
- 想"同一套系列感"→ 固定一个风格码 + 固定 `--sw`，文字里只换主体；不要每张换码。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
