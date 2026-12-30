# 版本与功能兼容性（V7 / V8.2 / V9）

核验日期：2026-12-30。来源：官方 Version 页「Feature Compatibility & Comparison Chart」、Resolution、Tile、Style Reference、Edit Model、Legacy Features。

## 1. 版本时间线

| 版本 | 发布 | 默认期 | 对创作意味着什么 |
|---|---|---|---|
| V6.1 | 2024-07-30 | 至 2025-06-16 | 老编辑器/局部重绘/扩图时代 |
| V7 | 2025-04-03 | 2025-06-17 → 2026-06-09 | 引入 Draft、Omni Reference（`--oref`） |
| V8.0 Alpha | 2026-03-17 | Alpha 期 | 已不可用 |
| V8.1 | 2026-04-14 | 2026-06-10 → 2026-07-23 | 速度、提示词服从、HD |
| V8.2 | 2026-07-24 | 2026-07-24 → 2026-12-08 | 引入 Edit Model，取代 Omni Reference / Character Reference / Retexture；个人化升级 |
| **V9** | 2026-12-09/10 公告 | **2026-12-09 起默认** | 提示词长度 ×4、文本与细节、Thinking、Live Preview、4K 放大、单向铺砖、新网页 |

## 2. 功能对照（按官方表格还原）

图例：✅ 支持；❌ 不支持；"→" 表示官方单元格里的限定语。

| 功能 | V7 | V8.1 & V8.2 | V9 |
|---|---|---|---|
| 最大宽高比 | 14:1 | 14:1（HD 4:1） | 14:1（HD 4:1） |
| Variations | ✅ | ✅ | ✅ |
| 放大 | ✅ 用 V6.1 放大 | ✅ 4K（2.5 分钟 GPU，SD 与 HD） | ✅ 4K（2.5 分钟 GPU，SD 与 HD） |
| HD 图片 | ❌ | ✅（1.3 分钟 GPU） | ✅（2 分钟 GPU） |
| Pan | ✅ 用 V6.1 | ✅ 用 Edit Model | ✅ 用 V8.2 Edit Model |
| Zoom Out | ✅ 用 V6.1 | ✅ 用 Edit Model | ✅ 用 V8.2 Edit Model |
| Remix | ✅ | ✅ | ✅ |
| Personalization | ✅ | ✅ | ✅ |
| Moodboards | ✅ | ✅ | ✅ |
| Edit Model（"Edit with prompt"） | ❌ | ✅ | ✅ 用 V8.2 Edit Model |
| Thinking 模式 | ❌ | ✅ 仅 Rerun | ✅（可作生成参数/开关） |
| Editor | ✅ 用 V6.1 | ✅ 用 Edit Model | ❌ UI 已替换（详见网页说明） |
| Omni Reference | ✅ | ❌ | ❌ |
| Omni Reference Weight | ✅ | ❌ | ❌ |
| Style Reference | ✅ | ✅ | ✅ |
| Style Reference Codes | ✅ | ✅ | ✅ |
| Style Weight | ✅ | ✅ | ✅ |
| Image Prompts（"Use for inspiration"） | ✅ | ✅ | ✅ |
| Image Weight | ✅ | ✅ | ✅ |
| Multi-Prompting | ❌ | ❌ | ❌ |
| No 参数 | ✅ | ✅ | ✅ |
| Quality 参数（1/2/4） | ✅ | ❌ | ❌ |
| Seed 参数 | ✅ | ✅（约 99% 一致） | ✅（约 99% 一致） |
| Chaos 参数 | ✅ | ✅ | ✅ |
| Raw | ✅ | ✅ | ✅ |
| Stylize 参数 | ✅ | ✅ | ✅ |
| Tile 参数 | ✅ | ✅ | ✅（另加 `--tile x`、`--tile y`） |
| Weird 参数 | ✅ | ✅ | ✅ |
| `--exp` 参数 | ✅ | ✅ | ✅ |
| Niji 版本 | `--niji 7` | `--niji 8` | ❌（不能与 V9 混用） |
| Draft 模式 | ✅（V7 版：4 张、半价） | ❌ | ✅（24 张、约 0.5 分钟；仅网页） |
| Relax 模式 | ✅ | ✅ | ✅ |
| Fast 模式 | ✅ | ✅ | ✅ |
| Turbo 模式 | ✅ | ❌ | ❌ |

## 3. 三个"最容易踩"的版本事实

1. **V9 的编辑不是 V9**：点开 V9 图片做 Select / Reframe / Add / 指令修改时，实际由 V8.2 Edit Model 完成（该模型随 V9 发布更新，跨场景保持人脸/角色更好）。写提示词的人不需要、也不应该手工切模型。
2. **`--oref` 不是"V8/V9 的人物参考"**：它在 V8.X 已被移除，在 V7 会强制把任务切到 V7 且 2 倍 GPU。V9 时代人物一致性只走 Edit Model（最多 4 张图）。
3. **Draft 回来了，但形态不同**：V7 的 Draft 是 4 张半价图；V8.X 没有；V9 的 Draft 是 24 张、0.5 分钟、512 级，且仅网页、不可 Pan/Zoom、只能用 4K 按钮升到 HD（Draft 不能直接 4K）。

## 4. 版本相关的不确定项（如实标注）

| 项 | 官方现状 | 本技能处理 |
|---|---|---|
| Style Reference 的 `--sv` | 文章仍只列 V6/V7 的版本数与默认值（V7 默认 6，V6 默认 4），未写 V9 | 默认不写 `--sv`；需要复现 2025-06 前老风格码时才建议 `--sv 4` 并标注"先在 V9 实测" |
| `--repeat` / 排列组合 `{}` | 参数列表与对照表仍在，旧细则写"Fast only、按方案限制数量" | 视为 V9 可用但未逐项复核；执行前提醒 GPU 计费与档位限制 |
| `--exp` | 对照表 V9 ✅，现行文章无新范围说明 | 不进商业默认方案；仅作实验变量 |
| Change Style 后的成图版本 | Modifying 文章写"restyled images will be generated in V8.2" | 视为官方页面过渡期残留表述，实际操作以界面显示版本为准（见 `docs/KNOWN-ISSUES.md`） |

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
