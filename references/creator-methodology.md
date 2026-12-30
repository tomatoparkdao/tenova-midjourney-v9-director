# 创作者方法研究报告（人物一致性）

调研截止：**2026-12-30**。范围：官方现行机制之外的创作者方法论。**本文件所有第三方内容均为社区经验或第三方教程，不是 Midjourney 官方能力**；不允许将其写成官方参数或官方承诺。

> 本报告的方法论已转写为可执行攻略：`references/character-playbook.md`（16 条，每条含触发条件/参考图分工/网页步骤/模板/失败修复/验收/来源/验证状态）。攻略只继承方法论，不继承旧版本参数；本报告的来源、日期、版本与限制仍是可信度依据。

## 0. 证据分级与调研限制

| 级别 | 含义 | 在本技能中的用法 |
|---|---|---|
| O₍now₎ 官方现行 | 官方文档/公告直接陈述 | 可作事实引用，见 `references/v9-official-capabilities.md` |
| O₍old₎ 官方历史 | 官方文档确认仅旧版本可用 | 只提取方法论，参数不得进入 V9 提示词 |
| C₍test₎ 社区实测 | 有具体版本与测试过程的公开反馈 | 作为经验参考，标注来源与日期 |
| C₍opi₎ 社区观点/教程 | 教程、博主经验、未复现 | 只作启发；写进技能时必须改写成"本技能规则" |

**限制说明（如实记录）**：

- 指令指定的两篇 Reddit 帖（r/aifilmmaking `1ysxhae`、r/midjourney `1yvkzv7`）在当前网络环境返回 403 / 登录墙，**未能直接读到正文**；本报告不引用其具体说法，只把它们列在待核清单，不把搜索摘要当原文。见第 5 节。
- 未执行任何真实 Midjourney 生成；所有方法均未在本机实测，验证状态一律写"未实测（静态/逻辑验证）"。
- 未使用第三方付费 API、未新增数据源。

## 1. 官方现行方法（基线，不展开）

官方只给机制，不给"人物一致性教程"：

1. Edit Model 附件最多 4 张参考图（"Edit with prompt"），取代 Omni/Character Reference。
2. 角色特征互相串时，把角色合成到一张参考图里（官方 Pro tip）。
3. 用自然语言指令换装/换景/换视角（官方示例 `let's see this image from the front`）。
4. `--raw` 让指令更算数；Edit 沿用首图 AR；`--tile` 不兼容、结果不支持 Remix。
5. V9 的更新点是 Edit Model 跨场景保持脸和角色"更好"，属于比较级。

**推论（本技能规则，非官方）**：官方没有提供"固定人物 ID"的机制，所以人物一致性必须是 **资产管理 + 参考图编排 + 指令约束 + 验收返修** 的流程问题，而不是找一个"锁脸参数"。

## 2. 历史方法：哪些还能迁移，哪些必须废弃

| 方法 | 来源 / 版本 / 日期 | 原始做法 | 仍有效的部分 | 已失效部分 | 验证状态 |
|---|---|---|---|---|---|
| Character Reference 多特写法 | Midjourney Compendium「Consistent Stile and Characters」，V6 `--cref` 时代，页面未标日期 | 同一角色生成多张特写，上传 4–5 张都标 `--cref`；`--cw 100` 锁脸+衣，`--cw 0` 主要锁脸；配合 `--style raw` | "多张独立清晰参考比一张糊图强"；"服装/脸分开控制"的思想 | `--cref`/`--cw` 仅 V6；现在用 Edit Model 的 4 图 + 指令保留项 | 未实测；仅方法迁移 |
| 多角度拼图法 | 同上（V6 旧编辑器时代） | 先生成角色，扩画布到 16:9，用 "same subject, seen in multiple angles, front and side view" 生成多角度；擦掉一半再加参考迭代；得到 4–5 张 | 用一张拼板承载多个角度；逐张挑选、逐张扩展 | 依赖旧 Editor 的 Move/Resize/擦除；V9 的 Select/Reframe/Add 是另一套操作 | 未实测 |
| 模板场景法 | 同上 | 先生成空场景/构图，擦除人物区域，再放入角色参考重绘 | **先定场景与光，再放人**；局部重绘控身份 | 旧编辑器的擦除+cref；V9 用 Edit 指令 + Select | 未实测 |
| 固定提示词结构 | 同上 | 所有镜头复用同一段人物描述结构 | 人物档案逐字复用，不每次改写（社区高度一致的经验） | 靠 `--cref` 锁身份 | 未实测 |
| 角色助手式提示词标准化 | Glibatree「Consistent Character Assistant」页面，日期未标，ChatGPT GPT；所属时代以 `--cref` 教程为主 | 用 GPT 把角色设定转成固定格式提示词，建议先有 base image，再做变体 | 提示词模块化、角色档案固定；先定 base 再扩展 | 它不是 Midjourney 官方工具，也不是 V9 专用；不能当能力依据 | 未实测 |

## 3. V9 时代的社区实测与教程（优先采信带日期、带版本的）

### 3.1 Fast Hours Podcast Ep.94（2026-12-18，V9/V8.2，圆桌实测）

- 来源：http://fasthourspodcast.com/episodes/94-unfiltered-midjourney-v9-teardown-with-6-power-users （2026-12-30 读取）
- 性质：6 位 Midjourney 重度用户（含品牌设计、创意总监）的公开实测/观点，**C₍test₎ + C₍opi₎**。
- 可引用结论：
  1. 圆桌认为 V9 在人脸、织物、光线、构图上比前代更好。
  2. Thinking 模式"用审美换提示词服从"（"better prompt adherence, but usually at the cost of not as cool aesthetics"）——适合难构图/多对象/文字，不是人物一致性的默认开关。
  3. 现场用真人人脸做面部一致性测试，结论是仍不理想（"The facial consistency doesn't work... You still need a banana"——意指仍需要更强的图像编辑模型）。**这是社区对上限的判断，不是官方参数结论**。
  4. Jamey Gannon 的参考分工经验：颜色/光线/氛围交给 Style Reference，构图/视角交给 Moodboard（"give each reference one job"）。
  5. 个人参数习惯：Drew 把 EXP 放在 5–15；Marco 用 stylize 37；Jamey 在 V8 常用 500。**这些是个人偏好，不是推荐默认值**，本技能不写进默认方案。
- 采纳：参考图"一图一职责"；Thinking 不作人物编辑默认；对用户明示"V9/Edit Model 仍非 100% 锁脸"。

### 3.2 sureprompts：V9 时尚/人像工作流（更新于 2026-12-23，V9）

- 来源：https://sureprompts.com/blog/midjourney-v7-for-fashion-editorial （标题旧，正文已按 V9 更新；2026-12-30 读取）
- 性质：第三方教程，**C₍opi₎**，但与官方文档高度一致，可交叉验证。
- 步骤：先生成并挑定 master portrait → 附件最多 4 张（master + 服装图 + 场景图）→ 每条都显式写 `--ar`（Edit Model 忽略默认 AR，沿用首图）→ 用 `--sref`/Moodboard 锁摄影气质 → 每次指令重复显式身份特征（发色、发型、瞳色、辨识特征）→ 两角色同框各附一张肖像，串脸就按官方建议合成一张。
- 优点：可操作、与官方一致。局限：作者未展示 V9 实测样张；"更强参考权重"只是教程表述，官方未给 Edit Model 权重参数。
- 采纳：母版先行；`--ar` 显式；文字锚点与参考图并用；两角色备选路径与合成兜底。

### 3.3 aistheticos：角色设定表与静帧优先（2026-10，跨工具）

- 来源：http://www.aistheticos.ai/blog/consistent-ai-characters/ （文章提到 2026-10 的 Nano Banana 2.1 / Kling 4.0，**跨工具，不是 Midjourney 专用**）**C₍opi₎**
- 可迁移做法：角色设定表 = 正面/3-4/侧面脸部特写 + 一张全身 + 2–3 个表情 + 服装/配饰单图 + 文字角色圣经；设定表一次批准后锁定；剧情改发型就新建一版设定表，不混用新旧参考；先批准关键帧再图生视频；放大/重打光后要重新对照设定表。
- 不适用：其提到的 "LoRA / 角色训练" 不适用于 Midjourney，本技能不引入。
- 采纳：资产清单与"母版版本化"；改发型/换装 = 新版本而非覆盖；4K 放大/改光后复检身份。

### 3.4 aeliavision：身份锚点与场景变量分离（未标日期，2026 年社区文章）

- 来源：https://aeliavision.com/?p=539 （2026-12-30 读取）**C₍opi₎**
- 可迁移做法：先写一页以内的身份简报（年龄区间、脸型、肤色、发型、眼睛、辨识特征、体格、基础服装、姿态）；把"身份锚点"与"场景变量"分开；建"参考包"而不是一张神图；服装按剧情段落做连续性系统；先对脸再谈情绪；用剪辑/选帧掩护不完美。
- 采纳：身份档案字段；Lock/可变二分；跨镜服装状态表；"先锁脸再谈氛围"。

### 3.5 其它信号（仅记录，不依赖）

- act3ai / aistheticos 等跨工具文章推荐 LoRA 训练：不适用于 Midjourney，拒绝引入。
- kblip 转述的 Reddit 视频身份块技巧（固定 25–40 词身份块逐字复用、动作句逐镜改写）：与"人物档案逐字复用"一致，可作为旁证；原文未直接核验。
- 中文教程（如 midjourney30、toolnavs）仍在教 `--cref`/`--cw` 作为主路径：属过时信息，不采纳其参数部分，只保留"固定角色描述 + 参考图并用"的思路。

## 4. 本技能采纳 / 拒绝清单

| 结论 | 来源类型 | 采纳方式 |
|---|---|---|
| 参考图走 Edit Model，最多 4 张，首图定 AR | O₍now₎ | 写成硬规则与校验逻辑 |
| 角色特征串 → 先合成到一张参考图 | O₍now₎ | 写入多角色工作流路径 A |
| `--raw` 提高指令服从 | O₍now₎ | **V1.3 修订**：改为"漂移或保真复现时才加"（默认不写），避免把 V9 的审美压平；理由见 `references/aesthetic-freedom.md` §4.3 |
| 一图一职责（身份 / 服装 / 场景分开） | C₍test₎ + 本技能推论 | 写入参考图编排策略 |
| 母版先行，人物档案逐字复用 | 社区共识（B/C） | 写入数字演员资产与模板 |
| 不连续链式编辑超过 2 代，回母版重开 | C₍opi₎（danex 等）+ 漂移原理 | 写成内部规则（明确非官方） |
| 先静态关键帧验收再做视频 | C₍opi₎ + 制作常识 | 写入影视连续性工作流 |
| 改发型/大改造型另建版本，不覆盖母版 | C₍opi₎ | 写入资产版本规则 |
| 放大/改光后复检身份 | C₍opi₎ | 写入验收流程 |
| `--cref`/`--cw`/`--oref`/`--ow` | O₍old₎ | 只保留"多参考/分角度"的方法论，参数禁用 |
| LoRA / 身份模型训练 | 跨工具社区 | 拒绝：Midjourney 不提供，不引入付费外部模型 |
| Thinking 提升换脸 | 无来源 | 拒绝：官方未说明 Edit Model 支持 |
| 用 seed 锁人物 | 已被官方否定 | 拒绝：seed 不是人物书签 |

## 5. 来源清单与访问状态（2026-12-30）

| 来源 | URL | 日期/版本 | 读取情况 |
|---|---|---|---|
| Midjourney Compendium | https://www.midjourneycompendium.ch/advanced/consistent-stile-and-characters | 未标日期；V6 `--cref` 时代 | 已读；方法迁移，参数作废 |
| Glibatree Consistent Character Assistant | https://glibatree.com/?p=1173 | 未标日期；ChatGPT GPT | 已读；仅作提示词标准化参考 |
| Fast Hours Ep.94 | http://fasthourspodcast.com/episodes/94-unfiltered-midjourney-v9-teardown-with-6-power-users | 2026-12-18；V9/V8.2 | 已读节目页要点与引语 |
| sureprompts | https://sureprompts.com/blog/midjourney-v7-for-fashion-editorial | 更新 2026-12-23；V9 | 已读 |
| aistheticos | http://www.aistheticos.ai/blog/consistent-ai-characters/ | 2026-10；跨工具 | 已读；LoRA 部分不采用 |
| aeliavision | https://aeliavision.com/?p=539 | 未标日期 | 已读 |
| Reddit r/aifilmmaking `1ysxhae` | https://www.reddit.com/r/aifilmmaking/comments/1ysxhae/what_i_learned_about_keeping_ai_characters/ | — | **未读到正文**（403/登录墙，r.jina.ai 亦失败）；待人工核对 |
| Reddit r/midjourney `1yvkzv7` | https://www.reddit.com/r/midjourney/comments/1yvkzv7/v9_back_to_creating_weird_characters/ | — | **未读到正文**（重定向登录页）；待人工核对 |

> 后续若用户提供这两帖正文/截图，可再评估是否更新本报告；在此之前不引用、不归纳其内容。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
