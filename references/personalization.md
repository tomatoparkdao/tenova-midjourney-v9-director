# Personalization（`--p`）与 Moodboard

核验日期：2026-12-30。来源：Personalization、Moodboards、Creating on Web、Version 9 公告、Parameter List。

## 1. Personalization 是什么

- 通过你点赞/挑选的图片学习你的审美，生成个人化档案（Profile），出图时自动偏向你的品味。
- 兼容 V6 及以后（V9 公告：既有个人化与情绪板"应完全兼容 V9"）。
- 用法：网页 **Personalization** 药丸勾选档案；或提示词加 `--p` / `--p pID` / `--p code`（也写作 `--profile`）。

## 2. 档案要点

- 创建：`midjourney.com/personalize` → "Create your first profile" → 在图片网格里挑喜欢的图 → 进度条满即解锁。挑得越多越准。
- **V8.X 与 V9 没有 Global Profile**：`--p` 直接使用时，走"你最近创建的、或与该版本兼容的"那个档案。V6/V7/Niji 6–8 才有 Global Profile。
- 新建档案会按你当前默认版本生成——想给特定版本建档案，先把 Settings 里的 Version 切过去。
- 点赞 Explore 里别人的作品会影响对应版本的 Global Profile（V6/V7）；V8.X/V9 无此机制，需按版本核对。
- 多档案：混合使用，每个档案一个贡献滑块；底部 **Stylize** 控制整体个人化强度（低 stylize 限制个人化，高 stylize 放大个人化）。
- 档案 ID 提交时会自动转为 `--p code`；旧 code 仍可用；删除档案不影响已生成的 code。
- 在 Tasks 页做图片审美排序，会自动作用于 Global Profile。

## 3. Moodboard（情绪板）

- 定位：比 Style Reference 更"宽"的审美表达，用一组精选图定义一个项目的视觉气质。
- 创建与管理：`midjourney.com/moodboards` → New Moodboard → 命名 → 上传图片 / 贴图片 URL / 从图库选。
- 使用：Styles 药丸里添加（与风格参考同区）；或提示词 `--p mID`（mID 为情绪板 ID，提交后自动转成 code）。复制按钮可复制 ID，"Add to prompt" 直接加入提示词。
- 强度：用 **stylize（`--s`）** 控制，越高情绪板影响越强。
- **不兼容** `--sw`、`--sv`。
- 可与 Edit Model 搭配（编辑界面也可通过 Change Style 一键套用）。
- V9 公告：情绪板继续兼容；官方计划 2027 年进一步刷新。

## 4. 三者怎么选

| 需求 | 用 |
|---|---|
| "像我平时会喜欢的图" | Personalization（`--p`） |
| "这个项目/品牌统一的视觉气质" | Moodboard（`--p mID` 或 Styles 菜单） |
| "就照这张图的画风来" | Style Reference（`--sref`） |
| "让脸像图二的人" | Edit Model（不是 `--p`） |

## 5. 参数与示例

```
cinematic still of a night market chef at work, warm practical lights, shallow focus
--p mID --s 180 --ar 3:2
```

| 参数 | 值 | 含义 |
|---|---|---|
| `--p` | 无值 | 用当前版本最近可用的个人化档案 |
| `--p pID` | 档案 ID | 指定档案（提交后转 code） |
| `--p code` | 历史 code | 复现当时那版档案 |
| `--p mID` | 情绪板 ID | 用情绪板（提交后转 code） |
| `--s` | 0–1000 | 个人化 / 情绪板的强度总控 |

## 6. 常见错误

- 既勾 Moodboard 又写 `--sw 300`：不兼容，参数会被界面丢弃或报错；看提示栏的 Undo 通知。
- 以为 `--p` 能锁人物：不能，人物一致用 Edit Model。
- 想要"品牌风格"却只挂一张风格图：用 Moodboard 或 Style Creator 生成稳定风格码。
- 同一项目里每张换一个档案/code：系列感断裂。固定一个 `--p` + 固定 `--s`。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
