# 图像输入：四类参考与权重

核验日期：2026-12-30。来源：Inspiration Images、Style Reference、Edit Model、Modifying Your Creations、Creating on Web、Version。

## 1. 四类输入，各管一件事

| 想达到的效果 | 用哪种 | 网页位置（新版） | 参数 | 是否迁移内容 | 是否迁移风格 | 能否锁定身份 |
|---|---|---|---|---|---|---|
| 用文字指令改一张图 / 多图合成 / 把某人放进新场景 | **Edit Model**（"Edit with prompt"） | Attachments 药丸（默认类型）/ 图片详情页指令框 + Add | `--edit`（Discord） | 是 | 视指令 | **是（主路径）** |
| 借内容、构图、配色做新图 | **Inspiration images**（旧称 Image Prompt） | Attachments → 勾 "Use for inspiration" | `--iw 0–3`（默认 1） | 部分（灵感） | 部分 | 否 |
| 只借风格、色彩、媒介、质感、光线 | **Style Reference** | Styles 药丸，或拖图选 Style Reference | `--sref` + `--sw` | 否 | 是 | 否 |
| 借一整套个人/项目审美 | **Moodboard / Personalization** | Styles（Moodboard）/ Personalization 药丸 | `--p`（mID / pID / code） | 否 | 是 | 否 |

> V9 没有 Omni Reference。任何"把图二的人放进图一"的需求，默认方案都是 Edit Model，而不是 `--oref`。

## 2. Inspiration images 规则

- 三种用法：
  1. 单图 + 文字：文字必须描述**完整目标画面**，不是"把这张改成…"。
  2. 多图无文字：像 Discord `/blend`，融合多图。
  3. 多图 + 文字：文字补参考图里没有的细节。
- 必须有 ≥2 张图，或 1 张图 + 文字。
- `--iw` 越大影响越强；V9 区间 0–3，默认 1（Niji 8 为 0–2）。
- 参考图裁成目标宽高比效果最好。
- 纯图提示（无文字）与 `--s`、`--weird` 不兼容。
- 格式：.png / .gif / .webp / .jpg / .jpeg。

## 3. Style Reference 规则（要点，详见 style-reference.md）

- 只迁移美学，不迁移对象与人。
- 必须带文字提示；文字越简单越好，不要写与风格参考打架的风格词。
- `--sw 0–1000` 默认 100；与 Moodboard 不兼容（也不兼容 `--sv`）。
- 可与 Edit Model 图、Inspiration 图、Personalization 搭配。

## 4. 多参考图工作流总则（2 张及以上）

1. **先分工，再上传**：每张图写清"管什么"（身份 / 姿势 / 构图 / 服装 / 场景 / 光影 / 风格），一张图只给一个主任务。
2. **能合并先合并**：如果两张图的信息互相冲突（同一角色两套光、两个姿势），先用 Edit Model 把冲突项统一，或只保留一张主参考。
3. **身份只放一处**：人物身份只在 Edit Model 的 Edit 图里出现；不要再同时用一张"长得像的人"当 Inspiration，会拉扯脸。
4. **数量上限**：Edit Model 最多 4 张（含原图/Add 共 4）；再多就分批。
5. **优先级**：指令 > Edit 图身份 > 原图结构 > 风格参考。冲突时用文字指令明确"keep X"。
6. **比例**：Edit 模式沿用第一张 Edit 图的宽高比；灵感图各自裁成目标比例。

## 5. 参考图反向分析（没有 Describe 也能做）

对每张输入图按 `templates/reference-analysis.md` 的 8 个维度记录：主体/身份、姿势与肢体、构图与机位、镜头与景深、光线（方向/强度/色温）、色彩、服装道具、场景与材质。然后决定：

- 哪些维度"锁定"（写进指令的 keep / 作为主参考）
- 哪些维度"重建"（交给 V9 生成）
- 哪些维度"只借感觉"（挂 Style Reference）

## 6. 常见错误

| 错误 | 后果 | 改法 |
|---|---|---|
| 把人物图勾成 "Use for inspiration" 还指望像本人 | 只影响内容/构图，不像 | 改 Edit with prompt |
| 把原图挂成 Style Reference 又期待保留构图 | 只迁风格，构图不受控 | 原图作 Edit 图，另挂真正想要的风格 |
| 一张图同时当身份+风格+构图参考 | 权重互相挤压，脸漂、构图跑 | 拆成 2–3 张各管一项 |
| 忽略首图宽高比 | 成图比例不对 | 提交前在 Image 菜单或 `--ar` 改 |
| 参考图与目标比例差异大 | 被裁切、主体缺失 | 预处理裁剪/扩图后再传 |

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
