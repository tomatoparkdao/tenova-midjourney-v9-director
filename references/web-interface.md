# 新版网页界面地图（2026-12 改版后）

核验日期：2026-12-30。来源：Creating on Web、Modifying Your Creations、Upscalers、Organizing Your Creations、网站改版日志 12/16/26、Tile、Resolution、Style Reference、Personalization、Moodboards、Edit Model。

> 原则：不记坐标，只记"页面状态 → 语义化按钮/菜单名 → 结果判断"。界面改版后先重新识别，再按本文件对照。

## 1. 全局结构

- **Create 页**（`midjourney.com/imagine`）：生成与浏览合一。中间是 Imagine bar + 提示栏，右侧/下方是创建流（creation feed）。
- **Organize 页**（`/organize`）：管理、筛选、搜索、批量下载、文件夹。
- **左侧栏**：新建与管理文件夹、文件夹树、共享工作区（Collaborators 可生成，Viewers 只读）。
- **顶部栏**：上传图片、收藏风格、Moodboards、Settings。
- **旧界面退路**：账号菜单"Go back to previous UI"，或 `legacy.midjourney.com`。

## 2. Imagine bar 与五个药丸

输入框下方一行药丸：

| 药丸 | 里面有什么 | 对应参数 |
|---|---|---|
| **Image** | Create 模式（Image / Video）、Aspect Ratio（滑块或输入）、Resolution（Draft / Standard / HD）、Thinking 开关 | `--ar` `--draft` `--sd` `--hd` `--thinking` |
| **Attachments** | 上传、已上传图库、已赞图；每张图类型：Edit with prompt（默认）/ Use for inspiration / Style Reference / Animate；底部 Image weight | `--iw` `--edit` |
| **Styles** | 风格参考图（Uploads/Liked）、风格码（For you / Liked / 搜索）、Moodboards；每项可单独调权；底部 Style weight；单风格 Preview、Preview all | `--sref` `--sw` `--p mID` |
| **Personalization** | 个人化档案勾选、多档案混合滑块；底部 Stylize 滑块 | `--p` `--s` |
| **Settings** | Version、Speed（Fast/Relax）、Raw、Chaos、Weird、Stealth、参数显示（数值/百分比）、Preview 开关、"Clear parameters"（可撤销） | `--v` `--fast` `--relax` `--raw` `--c` `--w` `--stealth` |

补充：
- 提示栏若自动改了你的设置（例如丢掉不兼容参数）会弹出带 **Undo** 的提示——看到提示先读内容再提交。
- 每个文件夹记住各自的提示栏设置。
- **Ctrl/Cmd + Enter**：提交但保留输入框文字。

## 3. Live Preview（实时预览）

- 位置：Imagine bar 旁；随文字、参数、设置变化实时刷新。
- 可用版本：V9 与 V8.2（12/16 日志）。
- 不兼容：带附件（Attachments）、带 seed；此时预览关闭。
- 悬停出现三点：**Expand**（或直接点图）、**Describe and send**（对预览图做反推描述并送入）、**Hide preview**（Settings 菜单可再打开）。
- 定位：只判断方向，不作为验收依据。

## 4. 拖拽投放区

把图片从电脑或图库拖到 Imagine bar 区域，出现四个投放区：**edit**（Edit 模型）、**Style Reference**、**video**（作视频帧）、**Describe**。

## 5. 创建流（Creation feed）

- 列表视图悬停：垃圾桶、点赞、Subtle/Strong variation 快捷按钮。
- 图右侧显示提示词、参数、参考图；悬停出现：重新运行（rerun）、把提示词和参数放回 Imagine bar、移入垃圾桶、更多选项。
- 右侧提供：多选、视图、筛选、搜索。
- 打开文件夹后可在文件夹内直接生成。

## 6. 图片详情页（点开任意作品）

右侧是历史时间线：原始创作在最上，当前正在编辑的标 "Editing"，每次动作依次追加在下方。

**Creation actions**（默认显示 Vary、Upscale、Rerun；三点图标可切换 Expanded/Compact 并勾选要显示的按钮）：

| 动作 | 做什么 | 要点 / 坑 |
|---|---|---|
| **Vary** | 生成近似变体（网页为 Subtle / Strong 语义；12/16 起快捷按钮为 subtle/strong variations） | Draft 图上 Vary 若 Image 菜单仍是 Draft → 出 SD |
| **Upscale** | V8.1/V8.2/V9 只有一个 **4K** 按钮 | 约 2.5 GPU 分钟；Draft 图放大为 HD（非 4K）；铺砖图放大易破缝 |
| **Rerun** | Standard：同提示重跑一组；Thinking：分析漏项后重出（V8.2 图可用） | V8.2 Thinking Rerun 出 4 张 SD；V9 的深度生成是 `--thinking`/Image 菜单 |
| **Edit Model 指令框** | "Describe changes to make..." + 发送图标 | 只写改动；上传的外部图首次只能用它和 Animate |
| **Select** | 涂抹或单击做"智能选区"，只改选区 | 与指令叠加使用；选区未生效前不要提交 |
| **Reframe** | 改构图：平移（Pan）、缩小（Zoom Out）、改宽高比（Reframe） | 可加文字指令引导新区域内容；Draft 不可用 |
| **Add** | 从上传图里加参考（最多 3 张，加原图共 4 张） | 可把一张图的物体搬进另一张，或合成多图 |
| **Change Style** | 用风格码 / 情绪板一键换风格；强度 Low / Mid / Full / Double | 对应 `--sw`（风格码）或 `--s`（情绪板）；官方文章称成图版本为 V8.2（存疑，见 KNOWN-ISSUES） |
| **Animate** | 展开视频面板：提示词、结束帧、Loop、HD、Motion | 原图参数自动剥离；成本高 |
| **Remix** | Subtle / Strong：把原提示词送回 Imagine bar 修改后再提交 | Edit Model 结果不支持 Remix；改 AR 只会拉伸 |
| **Run batch as HD** | 用同 seed 以 HD 重跑一批 4 张 | 不是放大；Draft 图不可用 |

**More options**（提示词上方的图标）：Copy（Prompt / Job ID / Seed / Midjourney ID）、Report、私密/公开、Download、在 Style Creator 中使用、Run as HD、Open in Discord（Discord 生成的图）。

## 7. Stylize / 风格 / 档案 菜单细节

- **Styles**：点爱心收藏进 Liked styles；搜索栏可搜全部风格库；多个风格混合时每个风格左侧有独立贡献滑块，底部 Style weight 控制整体强度；`X` 移除单项，`Clear all` 清空。右键缩略图 → **Copy Style code** 取数字码。
- **Personalization**：勾选档案即启用；多档案各自滑块；底部 Stylize 同时是个人化强度总控；三点菜单可重命名/删除；复制图标复制 ID；"Add to prompt" 加入提示词；`Preview all` 预览各档案效果。
- **Moodboards**：在 `/moodboards` 建板、命名、上传/贴 URL/从图库选图；Styles 菜单或 `--p mID` 使用；复制图标取 ID。

## 8. 视频模式

1. Image 药丸 → Create 切到 **Video**，菜单变为视频设置：Size（SD/HD）、Start frame、End frame（None / Loop / 另一张图）、Motion、Loop。
2. 或在任意图片详情页 → Animate 面板。
3. 视频卡片悬停：**Extend Auto**（沿用原提示）、**Extend Manual**（改提示词后再延），每次 +4 秒。
4. 下载（右键/更多）：Download for Social、Download Raw Video、Download Gif（旧文所列，界面若有变化以实际为准）。

## 9. 文件与归档

- 单图：详情页 Download；4K 放大后的图会作为新条目追加在历史时间线。
- 批量：Organize 或 Create 里点选择图标 / Shift 点选 / 点日期旁 `+` 选当天全部 → 底部批量条：点赞、垃圾桶、下载、Stealth、移入文件夹。
- 垃圾桶 = 隐藏，可恢复（Filters → Trash，或 Remove from trash）。**不能彻底删除单张图**；彻底清空需走数据删除流程。
- 文件夹有独立垃圾桶；在主页垃圾桶移走某图，它仍留在文件夹里；在文件夹里移走，只是移出该文件夹。
- 搜索支持提示词词句与属性（标签后加冒号），Saved Searches 可按"同时含"（空格）或"任一"（逗号）自动归集；过滤条件会让未匹配的图"看起来消失"，先看 Filters 是否开着，必要时 Reset all。

## 10. 上传与格式

- 支持 .png / .gif / .webp / .jpg / .jpeg；12/16 起单文件上限 32MB，支持 AVIF。
- Discord 用法需公网图片 URL；网页端直接上传本地文件即可。

## 11. 界面差异记录（写作时注意）

- 官方文章仍混用旧称："Image Prompts" = 现在的 Inspiration images；"Vary Region" = 现在的 Select；"Zoom Out / Pan" = 现在的 Reframe 内动作；"Editor" = 已被图片详情页取代（但 `/editor` 仍用于上传外部图进入编辑）。
- 因此回答用户"在哪点"时，用**新版名称**，括号里附旧名，避免用户找不到。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
