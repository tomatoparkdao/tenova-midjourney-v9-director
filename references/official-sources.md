# 官方来源清单

全部链接于 **2026-12-30** 实际访问并核验；技术结论与 `references/` 各文件中的数字一一对应。官方页面处于新版 UI 文案迁移期，页面顶部常带"网站换了新外观，部分文章仍为旧布局"的提示。

## 1. 指令指定必读（6 篇）

| 主题 | URL | 本技能用到的结论 |
|---|---|---|
| Version | https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version | V9 默认（2026-12-09）；Thinking、4K、`--tile x/y`、V9 编辑走 V8.2 Edit Model；V7/V8.x/V9 功能对照表 |
| Creating on Web | https://docs.midjourney.com/hc/en-us/articles/33390732264589-Creating-on-Web | Imagine bar；Live Preview（不兼容附件/种子；Expand / Describe and send / Hide）；Image/Attachments/Styles/Personalization/Settings 五个菜单；拖拽四个投放区；Creation feed；文件夹内生成；More options |
| Parameter List | https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameter-List | 语法三条（末尾、空格、无标点）；全参数名录；`--profile/--p`、`--thinking`、`--edit` 等条目 |
| Edit Model | https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model | 兼容 V8.X 与 V9；取代 Omni/Character Reference；最多 4 张 Edit 图；自动沿用首图 AR；不兼容 `--tile`、结果不兼容 Remix；`--raw` 建议；Discord `--edit` |
| Omni Reference | https://docs.midjourney.com/hc/en-us/articles/36285124473997-Omni-Reference | **仅 V7**；V8.X/V9 改用 Edit Model；`--oref` 单图、`--ow` 1–1000 默认 100（建议 <400）；V7 约 2 倍 GPU；不与 Draft / `--q 4` 同用；精细细节不保证完全一致 |
| Modifying Your Creations | https://docs.midjourney.com/hc/en-us/articles/33329329805581-Modifying-Your-Creations | 新图片详情页取代 Editor；Creation actions（Vary/Upscale/Rerun Standard+Thinking/Edit Model 指令框/Select/Reframe/Add/Change Style/Animate）；上传图首次仅 Edit 指令框与 Animate |
| Prompt Basics | https://docs.midjourney.com/hc/en-us/articles/32023408776205-Prompt-Basics | 描述而非指令；具体数量；用 `--no` 而非写"不要"；V8.X 1,024 → V9 4,096 字符 |

## 2. 专题核验（本技能补充访问）

| 主题 | URL | 关键结论 |
|---|---|---|
| V9 发布公告 | https://www.midjourney.com/updates/version-9 | 更长更复杂提示、段落文字与简单图示、Thinking、新 Edit Model、4K 取代 2K、`--tile x/y`、旧个人化/sref/情绪板继续兼容、Live Preview、旧界面 legacy.midjourney.com |
| 网站改版日志 12/16/26 | https://www.midjourney.com/updates/website-changelog-12-16-26 | 提示栏五药丸分工；Thinking 在 Image 药丸；Live Preview 于 V9/V8.2、Settings > Preview 开关；文件夹共享；V8.1/8.2/9 放大统一为 4K 按钮；Draft 可放大到 HD；Pan/Zoom 支持 V9；上传上限 32MB、支持 AVIF |
| Resolution | https://docs.midjourney.com/hc/en-us/articles/35577175650957-Resolution | Draft/SD/HD 定义与尺寸表；Draft 24 张 0.5 分钟、仅网页；Draft 后继动作规则；Run batch as HD；Conversational mode 不再提供 |
| GPU Speed | https://docs.midjourney.com/hc/en-us/articles/32016412137741-GPU-Speed-Fast-Relax-Turbo | Turbo 不支持 V9（V7 及更早）；各任务 GPU 分钟表（V9 提示 1/2、Thinking 2.5/3.5、4K 2.5、Edit Model 1/2.3、视频 8/26 等）；Relax 限制 |
| Upscalers | https://docs.midjourney.com/hc/en-us/articles/32804058614669-Upscalers | 4K 放大输出尺寸表（含 16:9 → 5824×3264）；点击 4K；旧版本走 legacy |
| Aspect Ratio | https://docs.midjourney.com/hc/en-us/articles/31894244298125-Aspect-Ratio | 默认 1:1、不可小数、比例可简化、改比例用 reframe/pan/zoom out |
| Tile | https://docs.midjourney.com/hc/en-us/articles/32197978340109-Tile | `--tile x` 横向、`--tile y` 纵向；x/y 需 V8.X+；铺砖图预览；不建议放大 |
| Inspiration Images | https://docs.midjourney.com/hc/en-us/articles/32040250122381-Inspiration-Images | 新名 Inspiration；"Use for inspiration"；`--iw` V9 0–3 默认 1；三种用法 |
| Style Reference | https://docs.midjourney.com/hc/en-us/articles/32180011136653-Style-Reference | `--sref`、`--sw 0–1000` 默认 100、`--sv`（V7 默认 6 / V6 默认 4）、风格码与 `random`、Styles 菜单、与 Moodboard 互斥 |
| Moodboards | https://docs.midjourney.com/hc/en-us/articles/39193335040013-Moodboards | 情绪板经 Styles 菜单或 `--p mID`；不可与 `--sv`/`--sw`；stylize 控制其强度 |
| Personalization | https://docs.midjourney.com/hc/en-us/articles/32433330574221-Personalization | `--p` / `--p pID` / `--p code`；V8.X/V9 无 Global Profile，`--p` 用最近创建档案；多档案混合；stylize 控制强度 |
| Raw | https://docs.midjourney.com/hc/en-us/articles/32634113811853-Raw | Raw 关闭自动审美层；V5.1+；Settings 开关 |
| Stylize | https://docs.midjourney.com/hc/en-us/articles/32196176868109-Stylize | 0–1000、默认 100；Personalization 菜单底部滑块 |
| Chaos | https://docs.midjourney.com/hc/en-us/articles/32099348346765-Chaos | 0–100、默认 0；Settings 菜单 |
| No | https://docs.midjourney.com/hc/en-us/articles/32173351982093-No | 等价 -0.5 权重；逐词审核风险（"modern clothing" 反例） |
| Seeds | https://docs.midjourney.com/hc/en-us/articles/32604356340877-Seeds | 0–4294967295；不是风格书签；跨会话不稳定；More options → Copy → Seed |
| Remix | https://docs.midjourney.com/hc/en-us/articles/32799074515213-Remix | 网页 Remix 为 Creation action（Subtle/Strong）；Remix 可改参数需相互兼容；改 AR 只拉伸 |
| Organizing Your Creations | https://docs.midjourney.com/hc/en-us/articles/33329462451469-Organizing-Your-Creations | 时间轴、筛选、保存搜索、批量选择（点赞/垃圾桶/下载/stealth/移入文件夹）、垃圾桶可恢复、无法删除单图 |
| Video | https://docs.midjourney.com/hc/en-us/articles/37460773864589-Video | 5 秒起、最多 21 秒；仅 `--motion/--raw/--loop/--end/--bs`；批量成本表；Extend Auto/Manual；视频分辨率表；套餐门槛 |
| Legacy Features | https://docs.midjourney.com/hc/en-us/articles/33329788681101-Legacy-Features | `--cref/--cw` 仅 V6；V7 引入 Omni Reference；Retexture V7 及更早；`--stop` 仅 V6 及更早；Draft 在 V7 的旧形态；已弃用参数清单 |
| Terms of Service（版本生效 2026-05-27） | https://docs.midjourney.com/docs/terms-of-service | 第 1 条：不得用自动化工具访问、交互或生成素材；禁止逆向、转售、共享账号；Midjourney 可随时暂停或封禁 |
| Community Guidelines | https://docs.midjourney.com/docs/community-guidelines | 规则 4：未经授权的自动化与第三方应用不允许；官方不提供 API；账号仅限单人使用 |

## 3. 未能直接读取 / 仅间接确认

| 项 | 情况 | 处理 |
|---|---|---|
| docs.midjourney.com 部分页面对脚本请求返回 403（Cloudflare） | 用可执行的页面读取通道逐篇读取，内容来自官方页面正文 | 记录在案，不影响结论 |
| 旧版 "Image Prompts" 旧 URL | 已更名 Inspiration Images，旧链接跳转 | 使用新名 |
| `--sv` 在 V9 的行为、`--repeat` / `{}` 在 V9 的细则、`--exp` 的数值范围 | 官方现行页未单独说明 | 标"未单独核验"，不作为默认推荐 |

## 4. 引用规范

- 对外文档提到参数/数字时，优先注"官方文档（2026-12-30 核验）"。
- 不引用第三方教程作为事实依据；第三方内容只在"社区经验"语境下出现并明确标注；具体来源、日期、版本、步骤、优势、局限与验证状态统一记录在 `references/creator-methodology.md`（其中两篇 Reddit 帖因 403/登录墙未能读取正文，未引用）。
- 人物一致性专项的官方口径汇总见 `references/v9-official-capabilities.md`；与本节链接同日（2026-12-30）核验。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
