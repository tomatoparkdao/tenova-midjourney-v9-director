# V9 参数兼容性矩阵（核验日期：2026-12-30）

> 用法：写提示词前查本表；写完后运行 `scripts/validate_parameters.py "<prompt>"` 做离线自检。
> 规则：参数放末尾；`--` 前留空格；参数内不加逗号/句号；参数后不再写正文。V9 提示词上限 **4,096 字符**（V8.X 为 1,024）。

## 0. 一分钟结论

| 能用（V9） | 有条件 | 不能用（V8.X / V9 均已移除） |
|---|---|---|
| `--ar` `--s` `--c` `--w` `--no` `--raw` `--seed` `--tile` `--tile x` `--tile y` `--sref` `--sw` `--iw` `--p` `--v` `--draft` `--sd` `--hd` `--thinking` `--fast` `--relax` `--stealth` `--public` `--exp` `--edit`（编辑） | `--sv`（官方仅按 V6/V7 描述，V9 未单独说明）`--repeat`（规则页仍在，V9 未逐项列明）`{a,b}` 排列组合（同上） | `--cref` `--cw` `--oref` `--ow` `--quality` / `--q` `--turbo` `--stop` `--sameseed` `--uplight` `--style`（旧 Style Tuner 代码）`::` 权重/多提示 `--niji` 与 V9 混用 `--video`（旧 Discord 视频写法仍属视频模式，不用于 V9 图片） |

---

## 1. 画幅 / 分辨率 / 输出

| 字段 | `--aspect` / `--ar` | `--draft` | `--sd` | `--hd` | `--tile` / `--tile x` / `--tile y` |
|---|---|---|---|---|---|
| 用途 | 设定宽高比 | 低成本的批量探索（24 张） | 标准分辨率（默认） | 高清 2048 级 | 无缝重复图案；x=左右重复，y=上下重复 |
| 取值 / 默认 | 整数比，默认 1:1；最大 14:1，HD 最大 4:1 | 开关 | 开关（默认） | 开关，V8.1+ | 开关；x/y 需 V8.X+ |
| V9 | ✅ | ✅（仅网页，Discord 不可用） | ✅ | ✅（约 2 GPU 分钟） | ✅（V9 新增 x/y 单向） |
| 网页位置 | Image 菜单 → Aspect Ratio 滑块/输入 | Image 菜单 → Resolution → Draft | Image 菜单 → Resolution → Standard | Image 菜单 → Resolution → HD | 仅参数，无独立菜单项 |
| 兼容 | 改比例用 Reframe / Pan / Zoom Out | Draft 图：Upscale→HD；Vary/Change style 若仍选 Draft 则出 SD；Edit Model 出 SD；不可 Pan/Zoom/Run batch as HD；Thinking 重跑出 4 张 SD | — | 4K 放大：1:1 → 4096×4096；16:9 → 5824×3264 | 不可与 Edit Model 同用；放大常破坏无缝；网页打开铺砖图再点一次可预览重复效果 |
| 备注 / 示例 | 不能写小数：8.5×11 → `--ar 85:110`；极端比例属实验性 | `--draft` | `--sd` | `--hd` | `--tile`、`--tile x`、`--tile y` |
| 来源 | Aspect Ratio | Resolution / GPU Speed | Resolution | Resolution / Upscalers | Tile / Version |

## 2. 风格化 / 变化度 / 排除 / 写实

| 字段 | `--stylize` / `--s` | `--chaos` / `--c` | `--weird` / `--w` | `--no` | `--raw` | `--exp` |
|---|---|---|---|---|---|---|
| 用途 | 艺术自由度的总阀门 | 四张图之间的差异度（网页叫 Variety） | 古怪/非常规审美 | 排除元素（等价 -0.5 权重） | 关闭自动审美层，提示词更"算数" | 实验性审美参数 |
| 取值 / 默认 | 0–1000，默认 100 | 0–100，默认 0 | 0–3000，默认 0（V9 对照表标 ✅；细则沿用旧文） | 逗号分隔列表 | 开关 | 数值；V7 引入，范围官方未在现行页给出 |
| V9 | ✅ | ✅ | ✅ | ✅ | ✅（V5.1+） | ✅（对照表 ✅，语义未展开） |
| 网页位置 | Personalization 菜单底部 Stylize 滑块 | Settings 菜单 | Settings 菜单 | 仅参数 | Settings 菜单开关 | 仅参数 |
| 兼容 | 与 `--p`、Moodboard 叠加：stylize 越高个人化/情绪板风格越强；高 stylize 会与参考冲突，需相应提高参考权重 | 高值会偏离提示词 | 不建议与 seed 同依赖；纯图片提示（无文字）不兼容 `--s` 与 `--weird` | 写 `--no modern clothing` 会被逐词读成 "no modern"+"no clothing"，可能误触审核；应改为正面描述想要的服装 | 与 Edit Model 搭配可提高指令服从度 | 属实验参数，不进入商业交付默认值 |
| 示例 | `--s 150` | `--c 15` | `--w 250` | `--no text, watermark` | `--raw` | `--exp 30` |
| 来源 | Stylize / Personalization | Chaos | Version（对照表）；细则未在 2026-12 页面更新 | No | Raw | Version / Parameter List |

## 3. 可复现 / 风格 / 参考图 / 个人化

| 字段 | `--seed` | `--sref` | `--sw` | `--sv` | `--iw` | `--p` | `--profile` |
|---|---|---|---|---|---|---|---|
| 用途 | 锁定起始噪声，做 A/B | 风格参考（图或风格码） | 风格权重 | 风格参考算法版本 | 灵感图权重 | 个人化档案 / 情绪板 | `--p` 的长写 |
| 取值 / 默认 | 0–4294967295；默认随机 | URL / 数字码 / `random`；可多张空格并列 | 0–1000，默认 100 | V7 文档：6 个版本，默认 6；V6：默认 4 | 0–3，默认 1（Niji 8 为 0–2） | `--p`（当前版本最近可用档案）/ `--p pID` / `--p code` / `--p mID` | 同 `--p` |
| V9 | ✅（约 99% 一致，跨会话不稳定） | ✅（V6+；V9 公告称旧 sref 码与情绪板继续兼容） | ✅ | ⚠️ 官方现行页只按 V6/V7 说明，V9 未单独核验 | ✅（V9 区间 0–3） | ✅（V8.X/V9 无 Global Profile） | ✅ |
| 网页位置 | 图片 → More options → Copy → Seed | Styles 菜单（Uploads / Liked / For you / 搜索）或拖图选 Style Reference | Styles 菜单底部滑块 | 仅参数 | Attachments 菜单底部 Image weight 滑块 | Personalization 菜单勾选档案 | 同左 |
| 兼容 | 不能存风格/人物；Live Preview 不兼容 seed；Discord `--sref` 可按 `URL::2` 分权重（属 sref 语法，不等于多提示 `::` 权重恢复） | 必须带文字提示；只迁移色/媒介/质感/光，不迁移人与物；纯图提示不兼容 `--s`/`--weird` | 不可与 Moodboard 同用 | 不可与 Moodboard 同用 | 仅作用于 Inspiration 图 | 多档案可混合，各带滑块；ID 提交后自动转成 code | 同左 |
| 示例 | `--seed 12345` | `--sref 2708276657` | `--sw 250` | `--sv 6` | `--iw 1.5` | `--p` 或 `--p mID` | `--p 4fA9...` |
| 来源 | Seeds | Style Reference | Style Reference | Style Reference | Inspiration Images | Personalization / Moodboards | Parameter List |

## 4. 版本 / 速度 / 可见性 / 思考

| 字段 | `--version` / `--v` | `--fast` / `--relax` | `--stealth` / `--public` | `--thinking` |
|---|---|---|---|---|
| 用途 | 指定模型版本 | GPU 速度模式 | 作品可见性 | V9 深度生成 |
| 取值 / 默认 | 整数版本号；默认当前版本（V9） | 开关；默认按账号设置 | 开关；`--stealth` 需符合资格的订阅 | 开关；仅 V9 |
| V9 | ✅ `--v 9` | ✅（Relax 图像需 Standard+；Relax 视频仅 Pro/Mega 且 SD） | ✅ | ✅ |
| 网页位置 | Settings 菜单 → Version | Settings 菜单 → Speed；或 Image 菜单 | Settings 菜单 | Image 菜单 → Thinking 开关 |
| 兼容 | 切到 V8.2 可回退；切版本不改变已有图片 | Turbo 仅 V7 及更早，V9 选 Turbo 会自动回落 Fast；Turbo 按 2 倍 Fast 时间计费 | stealth 不改变文件夹分享导致的公开展示（非 stealth 图仍可能进 Explore） | 成本：SD 约 2.5 分钟、HD 约 3.5 分钟；位于 Image 药丸内，不在 Settings（changelog 12/16 明确） |
| 示例 | `--v 9` | `--relax` | `--stealth` | `--thinking` |
| 来源 | Version | GPU Speed | Stealth Mode 文档 | Version / GPU Speed / Changelog 12/16 |

## 5. 编辑 / 视频（专用）

| 字段 | `--edit` | `--motion low\|high` | `--loop` | `--end URL` | `--bs 1\|2\|4` | `--video` |
|---|---|---|---|---|---|---|
| 用途 | Edit Model 编辑/多图参考（Discord 写法；网页等价于 "Edit with prompt" 附件） | 视频运动幅度 | 首尾同帧循环 | 指定尾帧 | 每条视频提示生成 1/2/4 条 | Discord 用图片 URL 生成视频 |
| 取值 / 默认 | 开关 + 图片 URL（可多张空格分隔） | low（默认）/ high | 开关 | URL | 1/2/4，默认 4 | 开关 |
| V9 | ✅（V9 图片编辑走 V8.2 Edit Model） | ✅ 视频模式 | ✅ | ✅ | ✅ | ✅ 视频模式（非 V9 图片参数） |
| 网页位置 | Attachments 菜单（默认 "Edit with prompt"） | 图片详情 → Animate 面板 / Video 菜单 | Animate 面板 Loop / Video 菜单 End frame → Loop | Video 菜单 End frame | Video 菜单 / Settings（切到 Video 后出现） | — |
| 兼容 | 网页最多 4 张 Edit 图；自动沿用第一张的宽高比（可在 Image 菜单或 `--ar` 覆盖）；不可与 `--tile`；Edit 结果不支持 Remix；上传图首次只能用 Edit 指令框与 Animate | 高运动易出现不真实/崩坏 | 与 `--end` 互斥语义（Loop 即复用首帧） | 需公网可访问 URL（Discord）；网页用图库选择 | 省 GPU 用 1 或 2 | 视频提示只认 motion/raw/loop/end/bs，原图图片参数自动剥离 |
| 示例 | `--edit https://.../a.png https://.../b.png` | `--motion low` | `--loop` | `--end https://.../last.png` | `--bs 1` | `--video` |
| 来源 | Edit Model | Video | Video | Video | Video | Video |

## 6. 已失效 / 旧版参数（看到就从 V9 提示词里删掉）

| 参数 | 曾用于 | 最后可用 | V9 替代 | 来源 |
|---|---|---|---|---|
| `--cref URL` + `--cw` | Character Reference（角色参考） | V6 | Edit Model（"Edit with prompt" 附件）；过渡期曾是 `--oref` | Legacy Features / Edit Model |
| `--oref URL` + `--ow` | Omni Reference（人物/物体一致性） | V7（2 倍 GPU，且强制跑 V7） | Edit Model 附件（最多 4 图） | Version 对照表 / Parameter List |
| `--quality` / `--q` | 画质档位 1/2/4 | V7 | `--draft` / `--sd` / `--hd` | Version 对照表 / Resolution |
| `--turbo` | 极速 GPU 池（2 倍 Fast 计费） | V7 | `--fast`（V9 选 Turbo 自动回落） | GPU Speed |
| `--stop` | 提前停止生成（10–100） | V6 及更早 | 无 | Legacy Features |
| `--sameseed` / `--uplight` / `--style <code>`（Style Tuner）/ `--creative` / `--test` / `--testp` | 早期实验/旧工具 | V3–V5 时代 | 无 / Moodboard / Style Creator | Legacy Features |
| `::` 权重（`cat::2 dog::1`） | 多提示加权 | V6.1 | 改写为自然语言 + `--no` | Version 对照表 / Legacy Features |
| `--niji` 与 V9 混用 | 动漫模型选择 | 独立模型（Niji 7/8） | 选 Niji 模型本身，不与 V9 叠加 | Version 对照表 |
| Retexture（编辑器旧工具） | 保留结构换风格 | V7 及更早 | Edit Model + Moodboard/Style Reference | Legacy Features / Edit Model |

## 7. 网页端位置速记（新版提示栏，2026-12-16 改版）

- **Image 药丸**：Create 模式（Image / Video）、画幅 Aspect Ratio、分辨率（Draft / Standard / HD）、Thinking。
- **Attachments 药丸**：上传/图库/已赞图片；每张图可切 Edit with prompt（默认）/ Use for inspiration / Style Reference / Animate；底部 Image weight（`--iw`）。
- **Styles 药丸**：风格参考图与风格码（Uploads / Liked / For you / 搜索）、Moodboard；底部 Style weight（`--sw`）。
- **Personalization 药丸**：个人化档案勾选与混合滑块、底部 Stylize（`--s`）。
- **Settings 药丸**：Version、Speed（Fast/Relax）、Raw、Chaos、Weird、Stealth、参数显示为数值或百分比、Preview 开关；"Clear parameters" 一键清空（可撤销）。
- **图片详情页 Creation actions**：Vary、Upscale（单个 4K 按钮）、Rerun（Standard / Thinking）、Edit Model 指令框、Select、Reframe、Add、Change Style、Animate、Remix（Subtle/Strong）、Run batch as HD、More options（Copy prompt / Job ID / seed / Midjourney ID、下载、私密/公开、Style Creator、在 Discord 打开）。
- 参数显示形式可在 Settings 切"数值/百分比"，所以界面看到 "Stylize 15%" 可能等于 `--s 150` 一类换算——以"数值"显示为准再抄进提示词。

## 8. 成本速查（Fast 模式，约数）

| 操作 | GPU 时间 |
|---|---|
| V9 普通提示 SD / HD | 1 / 2 分钟 |
| V9 Thinking 提示 SD / HD | 2.5 / 3.5 分钟 |
| V9 Variation | 1 分钟 |
| V9 Draft 提示（24 张） | 0.5 分钟 |
| V8.2 Edit Model 提示 SD / HD | 1 / 2.3 分钟 |
| V8.2 Thinking Rerun SD / HD | 1.5 / 2 分钟 |
| 4K Upscale（SD 与 HD 图均可） | 2.5 分钟 |
| 视频批量 4 条（SD / HD） | 8 / 26 分钟；`--bs 1` 分别为 2 / 7 分钟 |

> 来源汇总见 `references/official-sources.md`；本表所有结论核验于 2026-12-30。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
