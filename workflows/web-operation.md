# 工作流：新版网页操作（语义化导航，不靠坐标）

适用：用户问"这个在哪点"、发来截图、或需要把一段操作讲清楚。核验日期 2026-12-30；界面以 V9 发布后的新版为准（旧界面可从账号菜单 "Go back to previous UI" 或 `legacy.midjourney.com` 进入）。

## 0. 三条作业规则

1. **先认页面状态**：是 Create 页（有 Imagine bar）、图片详情页（右侧有历史时间线）、Organize 页（筛选/批量）、还是 Settings/个人化/情绪板页面。
2. **只说语义按钮名**，不写"点屏幕左下方 (x,y)"。按钮名用新版名称，括号附旧称（如 Select（旧 Vary Region））。
3. **截图判读流程**：看顶部/地址栏认页面 → 看 Imagine bar 下方药丸与已挂附件/风格 → 看图片是否被点开（有 Creation actions 即详情页）→ 看是否有弹窗/Undo 通知/过滤器开启 → 再给步骤。界面与文档不一致时，以截图为准并标注差异。

## 1. 功能手册（按指令清单逐项）

### ① Create（创作页）
- **是什么**：生成与浏览合一的主页面。
- **入口**：`midjourney.com/imagine`；左侧栏文件夹内也可直接生成。
- **场景**：一切出图。
- **前置**：已登录订阅账号。
- **步骤**：Imagine bar 输入 → 确认药丸设置 → 发送（或 Ctrl/Cmd+Enter 保留文字）。
- **参数**：全部。
- **常见错误**：以为还在 Organize——新版两页已合并视图，右上角切换控制。
- **成功判断**：创建流出现新任务并实时渲染。

### ② Imagine Bar（提示栏）
- **是什么**：输入提示词 + 一行药丸（Image / Attachments / Styles / Personalization / Settings）。
- **入口**：Create 页底部/中部。
- **场景**：写提示词、挂参考、改设置。
- **步骤**：写文字 → 用药丸调参 → 发送。药丸下面若出现带 Undo 的通知，说明它自动改了你的参数（如丢了不兼容项）。
- **参数**：全部。
- **常见错误**：把参数写在文字中间；在药丸里改了设置又忘了提示词里还带着旧参数。
- **成功判断**：右侧 Live Preview 随输入变化（无附件/无 seed 时）；发送后任务进入创建流。

### ③ Image（Image 药丸）
- **是什么**：模式/画幅/分辨率/Thinking。
- **入口**：Imagine bar 下第一个药丸。
- **场景**：切 Image/Video、改 `--ar`、选 Draft/Standard/HD、开 Thinking。
- **步骤**：点开 → 调 Aspect Ratio（滑块或输入）→ 选 Resolution → 需要时开 Thinking。
- **参数**：`--ar`、`--draft`、`--sd`、`--hd`、`--thinking`、Create 模式。
- **常见错误**：以为 Thinking 在 Settings；选了 `--draft` 又选 HD 冲突。
- **成功判断**：药丸上显示当前比例/分辨率/Thinking 状态。

### ④ Attachments（附件药丸）
- **是什么**：给提示词挂图；每张图有类型。
- **入口**：Imagine bar 下第二个药丸；也可把图直接拖进 Imagine bar 区域（出现 edit / Style Reference / video / Describe 四个投放区）。
- **场景**：图生图、换人、换背景、风格参考、视频首帧、反推描述。
- **前置**：图片格式 .png/.gif/.webp/.jpg/.jpeg（12/16 起支持 AVIF，单文件 ≤32MB）。
- **步骤**：点开 → 上传/从已上传选/从已赞选 → 把类型切到需要的那类（默认 **Edit with prompt**；借内容勾 **Use for inspiration**；画面右下"Animate"类为视频首帧）→ 底部滑杆调 Image weight → 发送。
- **参数**：`--edit`（等价于 Edit with prompt）、`--iw`（仅 Inspiration）。
- **常见错误**：想要"像本人"却留在默认之外切成了 Use for inspiration；参考图没裁成目标比例；挂了附件还期待 Live Preview（会被禁用）。
- **成功判断**：输入框上方出现附件缩略图且类型标签正确。

### ⑤ Settings（设置药丸）
- **是什么**：版本、速度、Raw、Chaos、Weird、Stealth、参数显示、预览开关、清空参数。
- **入口**：Imagine bar 下第五个药丸。
- **场景**：切 V9/V8.2、Fast/Relax、开 Raw、调 Chaos/Weird、隐藏预览。
- **步骤**：点开 → 逐项设置；"Clear parameters" 一键清空（带 Undo）。
- **参数**：`--v`、`--fast`、`--relax`、`--raw`、`--c`、`--w`、`--stealth`。
- **常见错误**：在 Settings 找 Thinking（在 Image）；把参数显示切成百分比后抄错数值。
- **成功判断**：设置项显示选中态；下一次生成按新设置执行。

### ⑥ Live Preview（实时预览）
- **是什么**：Imagine bar 旁的实时草图预览（V9 首发，V8.2 亦有）。
- **入口**：Imagine bar 旁；悬停出现三点：Expand / Describe and send / Hide preview；Settings → Preview 开关。
- **场景**：打字时看方向、快速试参数。
- **前置**：无附件、无 seed。
- **步骤**：正常输入即可；点图放大；"Describe and send" 把预览图反推成提示词再送入。
- **参数**：无。
- **常见错误**：把预览当最终效果；挂图后以为坏了（是设计如此）。
- **成功判断**：文字/参数变化时预览随之更新。

### ⑦ Styles（风格药丸）
- **是什么**：风格参考图、风格码、Moodboard。
- **入口**：Imagine bar 下第三个药丸。
- **场景**：统一系列风格、套用风格码、套情绪板。
- **步骤**：点开 → Uploads/Liked 选图，或 For you / Liked styles / 搜索选码，或选情绪板 → 拖底部 Style weight → 可 Preview / Preview all → 悬停点爱心收藏；右键缩略图 Copy Style code。
- **参数**：`--sref`、`--sw`、`--p mID`（情绪板）。
- **常见错误**：风格码与 Moodboard 混用还想调 `--sw`（不兼容）；文字里写了一堆与风格打架的风格词。
- **成功判断**：药丸上出现已选风格缩略图/名称与权重。

### ⑧ Personalization（个人化药丸）
- **是什么**：个人化档案与 Stylize。
- **入口**：Imagine bar 下第四个药丸；档案管理在 `/personalize`。
- **场景**：让出图贴合个人审美、调 stylize。
- **前置**：至少有一个已解锁档案。
- **步骤**：点开 → 勾选档案 → 拖底部 Stylize → Preview all 可预览。
- **参数**：`--p`、`--p pID`、`--p code`、`--s`。
- **常见错误**：以为 V8/V9 有 Global Profile（没有，`--p` 用最近创建的可用档案）；把 `--p` 当人物一致工具。
- **成功判断**：药丸显示已选档案与强度。

### ⑨ Inspiration Images（灵感图，旧 Image Prompts）
- **是什么**：借内容/构图/配色的参考图。
- **入口**：Attachments → 勾 "Use for inspiration"。
- **步骤**：挂 1 张（必须配文字）或多张（可无文字）→ 调 Image weight → 发送。
- **参数**：`--iw 0–3`（默认 1）。
- **常见错误**：把"要改的图"勾成灵感图；纯图还带 `--s`/`--weird`。
- **成功判断**：附件标签显示为 "Use for inspiration"。

### ⑩ Edit Model（编辑模型）
- **是什么**：用文字指令改图 / 多图合成（最多 4 张）。
- **入口**：图片详情页 "Describe changes to make..." 框；或 Attachments 默认的 "Edit with prompt"；上传外部图走 `/editor`。
- **场景**：换人、换背景、加删物件、换风格、多图合成。
- **步骤**：点开图 → 输入框写"只写改动"的指令 → 可叠加 Select / Reframe / Add → 发送。
- **参数**：`--edit`（Discord）、`--raw`、`--ar`；不兼容 `--tile`。
- **常见错误**：写成整幅画面描述；忘写 keep；以为结果能 Remix。
- **成功判断**：历史时间线追加新节点，产出 4 张新图。

### ⑪ Select（局部选区，旧 Vary Region）
- **是什么**：涂抹/单击做智能选区，只重绘选中区域。
- **入口**：图片详情页 Creation actions（可能在三点菜单里勾选显示）。
- **场景**：只改脸/换一件衣服/去掉一个小物件。
- **步骤**：点 Select → 按住拖动涂抹或单击点选 →（如需）输入指令 → 发送。
- **参数**：配合指令框文字。
- **常见错误**：选区没应用（仍高亮）就提交；选太小导致边缘接缝。
- **成功判断**：只改选区，其余像素保持。

### ⑫ Reframe（重新取景：Pan / Zoom Out / 改比例）
- **是什么**：平移、缩小、改宽高比；可加文字引导新区域。
- **入口**：图片详情页 Creation actions。
- **场景**：扩图、改横竖版、补画布。
- **步骤**：点 Reframe → 选方向/缩放/比例 →（可选）写指令 → 发送。
- **参数**：`--ar`（等效）；Draft 图不可用。
- **常见错误**：把它当"拉伸"；新区域不写指令导致内容随机。
- **成功判断**：画面扩展且原主体位置/比例合理。

### ⑬ Add（加参考）
- **是什么**：在编辑时再加参考图（最多 3 张，含原图共 4 张）。
- **入口**：图片详情页指令框下方 Add。
- **场景**：把图二的物体/人物带进来。
- **步骤**：点 Add → 选上传图库里的图 → 写指令说明每张图的作用 → 发送。
- **常见错误**：加了图但指令里不说是"第几张"、不分工。
- **成功判断**：历史记录里显示新节点且参考图正确。

### ⑭ Vary（变体）
- **是什么**：生成近似变体（网页上是 Subtle / Strong 语义）。
- **入口**：Creation actions 的 Vary；创建流悬停快捷按钮。
- **场景**：构图满意，想微调细节/换一个相近版本。
- **步骤**：点 Vary → 选 subtle 或 strong →（可开 Remix 先改提示词）。
- **参数**：无直接参数；配合 Remix。
- **常见错误**：在 Draft 图上 Vary 仍开着 Draft（会出 SD）；期待 Strong 完全保留细节。
- **成功判断**：生成 4 张近似变体并追加历史。

### ⑮ Rerun（重跑：Standard / Thinking）
- **是什么**：同提示重新生成；Thinking 会检查漏项（V8.2 图的 Rerun 选项）。
- **入口**：Creation actions。
- **场景**：对当前结果不满意，想再来一组。
- **步骤**：选 Standard 或 Thinking → 等待。
- **参数**：V9 生成时深度模式用 Image 药丸 → Thinking（`--thinking`）；V8.2 的 Thinking 只能通过 Rerun。
- **常见错误**：Draft 上点 Thinking Rerun 期待出 Draft（实际出 4 张 SD）；不知成本更高（V8.2 Thinking Rerun SD 约 1.5 分钟，V9 Thinking 提示 SD 约 2.5 分钟）。
- **成功判断**：新一组进入历史；Thinking 结果通常更贴提示词。

### ⑯ Upscale（放大）
- **是什么**：V8.1/V8.2/V9 只有一个 **4K** 按钮（取代旧 Subtle/Creative）。
- **入口**：Creation actions → 4K；Discord `Upscale (4K)`。
- **场景**：定稿出大图。
- **步骤**：点 4K → 等待（约 2.5 分钟 GPU）→ 新图出现在历史。
- **参数**：无参数，纯按钮。
- **常见错误**：Draft 图以为能直接 4K（只会到 HD）；铺砖图放大破缝；HD 图也可以 4K（HD 2 倍）。
- **成功判断**：1:1 新图为 4096×4096，其他比例按同倍率放大（16:9 → 5824×3264）；细节增加、构图忠于原图。

### ⑰ Animate（视频）
- **是什么**：把图变成 5 秒视频。
- **入口**：图片详情页 Creation actions → Animate 面板；或 Image 药丸切 Video。
- **场景**：动效、镜头运动、循环。
- **步骤**：展开面板 → 写运动提示（可选）→ 选 Motion Low/High、End frame、Loop、HD → 点 Animate。
- **参数**：`--motion`、`--raw`、`--loop`、`--end`、`--bs`。
- **常见错误**：把图片参数当视频参数；默认 `--bs 4` 直接烧 GPU。
- **成功判断**：生成 4 条（或按 `--bs`）5 秒视频，可 Extend。

### ⑱ Organize（整理）
- **是什么**：图库管理：时间轴、筛选、搜索、保存搜索、批量操作、文件夹。
- **入口**：`/organize`；左侧栏文件夹。
- **场景**：找图、批量下载、归档项目。
- **步骤**：右侧时间条跳日期 → Filters 筛选（Styles/Date/Saved Searches/More）→ 搜索框按词或属性（属性后加冒号）→ 选择（Shift 点选 / 选择图标 / 日期旁 +）→ 底部批量条：点赞/垃圾桶/下载/Stealth/加入文件夹。
- **常见错误**：以为"图不见了"（其实过滤器开着，Reset all）；以为垃圾桶=删除（可恢复）；在文件夹里移进垃圾桶与在主页移进垃圾桶行为不同。
- **成功判断**：筛选后列表变化；批量操作出现完成提示。

### ⑲ 图片保存与归档
- 单张：详情页 Download（或更多 → Download）。
- 批量：Organize 选择 → 批量条下载。
- 归档：建文件夹（左侧栏）+ 命名规范（项目_日期_镜号_版本）；共享文件夹可邀 Collaborator/Viewer 或链接分享；**共享不改变图片隐私**（非 stealth 图仍可能出现在 Explore）。
- 文字资产：More options → Copy → Prompt / Parameter / Job ID / Seed / Midjourney ID，建议与成图一起存档。
- 彻底删除只能走数据删除流程；单个作品只能移入垃圾桶隐藏。
- 成功判断：本地出现下载文件；文件夹内可见归档图；分享链接/成员权限生效。

## 2. Operator 自主操作映射（17 步 → 语义动作）

适用：用户已在本机浏览器登录，并明确授权进入 Operator 模式。**本节只给"状态 → 控件 → 判读"的语义映射，不写坐标**；完整闸门、预算与输出见 `workflows/operator-session.md`。按钮名称以当前实际界面为准，与下文不符时先截图确认再动，并把差异记入 `docs/KNOWN-ISSUES.md`。

| 动作 | 前置页面状态 | 语义控件 / 路径 | 成功判读 | 禁止 / 注意 |
|---|---|---|---|---|
| **选择模型版本** | Create 页，Imagine bar 可见 | Settings 药丸 → Version / Model 显示当前版本 | 显示 V9（默认）；需要 V8.2 才手动切 | 不擅自改默认版本；不在 Settings 找 Thinking |
| **设置宽高比** | Image 药丸 | Image 药丸 → Aspect Ratio（滑块或输入自定义比例） | 药丸显示目标比例；有附件时首图决定默认 AR | 不写小数（8.5×11 → 85:110）；HD 最大 4:1 |
| **设置 Raw** | Settings 药丸 | Settings → Raw 开关 | 开关为开；药丸/参数显示 `--raw` | 人物任务建议开；不要同时以为它能"锁脸" |
| **设置 Thinking** | Image 药丸（仅 V9） | Image 药丸 → Thinking | 药丸显示 Thinking 状态 | 仅生成用；Edit 指令不加；成本 SD≈2.5 / HD≈3.5 分钟，须预算明示 |
| **上传人物参考图** | Imagine bar 的 Attachments 药丸 | Attachments → Uploads（或拖拽到 Imagine bar 投放区） | 输入框上方出现缩略图 | 用裁好的单图派生资产，不传整张通卡；格式 png/gif/webp/jpg，≤32MB；首次上传外部图后类型默认 Edit |
| **设置 Edit 参考图** | 已挂附件 | 附件缩略图类型切到 **Edit with prompt**（默认）；人物替换时核对目标底图 R1 排第一 | 标签显示 Edit with prompt；AR = R1 比例 | 不要错切 Use for inspiration；人物任务 Edit 图 ≤4 张且身份图 ≤2 张 |
| **设置 Inspiration Images** | 已挂附件 | 附件类型改 **Use for inspiration**；底部滑杆调 `--iw 0–3` | 标签显示 Use for inspiration | 仅借内容/构图/配色；不锁人；只有 1 张图时必须带文字、且不能与 `--s`/`--weird` 同用（按官方限制） |
| **设置 Style Reference** | 已挂附件或 Styles 药丸 | Styles → Uploads/Liked 选图或风格码，或把附件类型切 Style Reference；底部滑杆 `--sw 0–1000` | 药丸出现风格缩略图/风格码与权重 | 不锁身份；不与 Moodboard 的 `--sw/--sv` 混用；人物任务默认不加，除非要系列影调 |
| **提交提示词** | 提示词已写、附件与参数已核对 | 发送按钮（或 Ctrl/Cmd+Enter 保留文字） | 创建流出现新任务节点 | **提交前确认后才点**；未确认不发送；预算用尽不发送 |
| **查看生成结果** | 新节点出现 4 张候选 | 点开作品进入图片详情页；右侧时间线有历史节点 | 详情页显示 Creation actions 与指令框 | 必须实际查看图片；看不了标"待人工"，不评分 |
| **局部修改** | 图片详情页 | Creation actions → **Select**（涂抹/点选）→ 指令框写局部修改 → 发送；或 **Add** 追加参考图（共 ≤4 张）；或 **Reframe** 扩图/改比例 | 新增节点只改选区/新区域或带入新参考 | 选区未应用不提交；身份未过不先修光；Remix 不支持 Edit 结果 |
| **保存合格图片** | 详情页且已通过验收 | 详情页 **Download**（或 Organize 勾选 → 批量条下载）；More options → Copy → Prompt/Parameter/Seed/Job ID 一并存档 | 本地出现文件；记录含 Job ID/Seed | 未通过验收不下载为成品；不批量抓取图库；不把生成图覆盖原始母版 |

**等待与异常**：提交后等新节点完成（SD ≈1、HD ≈2.3 GPU 分钟起）；出现排队、额度不足、报错、人机验证或页面结构变化 → 停止操作，截图记录，按 `workflows/operator-session.md` 第 3 节停止条件处理并降级人工辅助。

## 3. 版本差异提醒

- V9 默认；V8.2 可随时切回。
- Turbo 在 V9 不可用；会回落 Fast。
- 旧 Editor 不存在新的入口（UI 已替换为图片详情页）；`/editor` 仅用于上传外部图进入编辑。
- 页面文案与文档不一致时，以实际界面截图为准并在回复中标注（记入 `docs/KNOWN-ISSUES.md`）。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
