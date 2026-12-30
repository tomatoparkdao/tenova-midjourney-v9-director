# V9 人物一致性官方能力矩阵

核验日期：**2026-12-30**。本文件只记录官方文档/官方公告能直接支持的事实；社区方法见 `references/creator-methodology.md`，操作方法见 `references/v9-character-consistency.md`。

官方来源（均于 2026-12-30 读取）：

- Version：https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version
- Edit Model：https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model
- Parameter List：https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameter-List
- Omni Reference：https://docs.midjourney.com/hc/en-us/articles/36285124473997-Omni-Reference
- Legacy Features：https://docs.midjourney.com/hc/en-us/articles/33329788681101-Legacy-Features
- Modifying Your Creations：https://docs.midjourney.com/hc/en-us/articles/33329329805581-Modifying-Your-Creations
- Creating on Web：https://docs.midjourney.com/hc/en-us/articles/33390732264589-Creating-on-Web
- Version 9 公告：https://www.midjourney.com/updates/version-9
- 网站改版日志 2026-12-16：https://www.midjourney.com/updates/website-changelog-12-16-26

## 1. 一句话结论

V9 **没有**任何名为"人物锁定"的独立参数或开关。官方现行唯一主路径是：**用 Edit Model 的 "Edit with prompt" 参考图（最多 4 张）**，由随 V9 更新过的 **V8.2 Edit Model** 执行；官方对这次更新的表述是 "does a better job keeping details like faces and characters consistent between scenes"。这是比较级描述，不是"100% 像本人"的保证。

## 2. 官方原文要点（逐条可引用）

| # | 官方结论 | 来源 |
|---|---|---|
| 1 | V9 于 2026-12-09 成为默认版本；提示词长度可达 V8.2 的四倍（4,096 字符） | Version / Version 9 公告 |
| 2 | "Edits on V9 images use the V8.2 Edit Model. The Edit Model has been updated with the V9 release, and it now does a better job keeping details like faces and characters consistent between scenes." | Version |
| 3 | Edit Model 有两种用法：按文字指令改已有图；**用最多 4 张参考图生成新图（replacing Omni Reference and Character Reference）** | Edit Model |
| 4 | 兼容版本：V8.X 与 V9；可与 Inspiration Images、Style Reference、Moodboards、Personalization、HD 图同用 | Edit Model |
| 5 | 不兼容 `--tile`；Edit Model 结果**不支持 Remix** | Edit Model / Version 对照表 |
| 6 | 自动沿用**第一张 Edit 图**的宽高比；默认 AR 设置不会自动套用，需要时用 `--ar` 或 Image 菜单改 | Edit Model |
| 7 | 多人物：Edit Model 包含旧 Omni Reference / Character Reference 的功能，但可带 4 张参考图；"If certain features or attributes are getting mixed up between your characters, it can be helpful to combine your characters into a single Edit image." | Edit Model |
| 8 | 换视角：`let's see this image from the front` / `let's see this image from behind` 是官方示例指令 | Edit Model |
| 9 | 提高指令服从：`--raw` 减少额外创意发挥，让文字对 Edit Model 结果影响更大 | Edit Model |
| 10 | 网页端：Attachments 菜单最多 4 张 Edit 图，默认 "Edit with prompt"；有附件时提示词预览（Live Preview）关闭 | Edit Model / Creating on Web |
| 11 | 图片详情页：`Describe changes to make...` + Select / Reframe / Add；Add 可再加图（原图 + 最多 3 张 = 4 张） | Modifying Your Creations |
| 12 | Discord：`--edit` 后接图片 URL，多张用空格分隔 | Edit Model |
| 13 | Omni Reference（`--oref` / `--ow`）**仅兼容 V7**；V8.X 与 V9 改用 Edit Model | Omni Reference |
| 14 | `--ow` 取值 1–1000，默认 100；非高 stylize 时建议低于 400；V7 用 Omni Reference 约 2 倍 GPU，且不与 Draft、`--q 4` 同用 | Omni Reference |
| 15 | Character Reference（`--cref` / `--cw`）仅兼容 Midjourney / Niji **V6**；V7 被 Omni Reference 取代，V8.X 起被 Edit Model 取代；`--cw` 默认 100，越低越只看脸 | Legacy Features |
| 16 | Parameter List 现行条目中**没有** `--cref`、`--cw`、`--oref`、`--ow`；V9 对照表中 Omni Reference 与 Omni Reference Weight 两行均不支持 | Parameter List / Version |
| 17 | Thinking 仅 V9：`--thinking` 或 Image 菜单 → Thinking；SD 约 2.5 分钟、HD 约 3.5 分钟 GPU | Version / GPU Speed |
| 18 | Seed 可让同 prompt 约 99% 一致，但官方明确 seed 不是风格/人物书签 | Seeds |
| 19 | 旧版 Character Reference 文章地址已指向 Edit Model 文章；官方不再单列 `--cref` 教程 | Legacy Features / 旧链接跳转 |

## 3. 人物一致性功能兼容矩阵（V9 视角）

图例：✅ 官方支持；❌ 官方不支持；⚠️ 有限制或官方未单独说明；"—" 不适用。

| 能力 | V9 | V8.X | V6 / V7 历史 | 说明 |
|---|---|---|---|---|
| 人物/角色参考生成 | ✅ Edit Model 最多 4 图 | ✅ Edit Model 最多 4 图 | V6 `--cref`（1 图）；V7 `--oref`（1 图） | V6/V7 参数不得写入 V9 提示词 |
| 参考图权重（类似 `--cw` / `--ow`） | ❌ 无官方权重 | ❌ 无官方权重 | V6 `--cw` 0–100；V7 `--ow` 1–1000 | 用指令中的保留项、锚点、`--raw` 控制；官方未给 Edit Model 权重参数 |
| 多人物同框 | ✅ 最多 4 图；特征串时先合成一张 Edit 图 | ✅ | V7 单张 Omni 图可含多人（官方称为实验性） | 见 `workflows/multi-character.md` |
| 人物换视角 | ✅ Edit Model 指令（front / behind 等官方示例） | ✅ | — | 大角度仍可能改变身份，需复检 |
| 局部重绘（只改一块） | ✅ Select（点选或涂抹） | ✅ | V6/V7 旧编辑器 / Vary Region | Select 属于图片详情页操作，不是参数 |
| 整体指令编辑 | ✅ `Describe changes to make...` | ✅ | V7 旧 Editor 的 Retexture（仅 V7 及更早） | Retexture 在 V8.X/V9 不适用 |
| 参考图数量上限 | 4 张（含原图） | 4 张 | 1 张（`--cref` 或 `--oref`） | 图片详情页 Add 最多再加 3 张 |
| 参考图与 AR 的关系 | 自动沿用**第一张** Edit 图比例 | 同左 | `--cref`/`--oref` 跟随提示词 `--ar` | 想改比例必须 `--ar` 或 Image 菜单 |
| `--raw` | ✅ 建议用于提高指令服从 | ✅ | ✅ | 不改变身份本身 |
| Style Reference / 风格码 | ✅ 可与 Edit Model 同用 | ✅ | ✅（V6 起） | 只迁移风格/光/色，不迁移身份 |
| Moodboards | ✅ 可与 Edit Model 同用 | ✅ | ✅（V7 起） | 情绪板不锁定人物身份 |
| Personalization | ✅（V8.X/V9 无 Global Profile） | ✅ | ✅ | 影响审美倾向，不保证脸 |
| Seed | ✅ 约 99% 同 prompt 一致 | ✅ | ✅ | 不能当人物书签，跨场景无效 |
| Thinking | ✅ 仅 V9 图片生成 | ⚠️ 仅 Rerun | ❌ | 官方未说明 Edit Model 支持 `--thinking`；质检/修复阶段默认不加 |
| `--tile` / `--tile x` / `--tile y` | ✅（x/y 为 V9 新增） | ✅ | ✅（x/y 需 V8.X+） | **与 Edit Model 不兼容** |
| 视频 Animate（首帧/尾帧） | ✅ 图生视频 | ✅ | — | 源图调参会被剥离；身份连续性靠首帧验收（见 `workflows/cinematic-continuity.md`） |
| 4K 放大 | ✅ SD×4 / HD×2，1:1 达 4096×4096，约 2.5 分钟 | ✅ | V7 用 V6.1 放大 | 放大后仍需对照身份母版复检 |

## 4. 四张参考图：官方机制与边界

1. **入口**：Imagine bar 下 Attachments 药丸 → 上传/图库/已赞 → 默认即 "Edit with prompt"；最多 4 张 Edit 图。图片详情页也可点开成图 → `Add` 追加（原图 + 3 张）。
2. **顺序**：官方只明确了 **第一张决定宽高比**。第一张之外没有官方定义的"槽位语义"（谁是脸、谁是服装由你的指令说明，不是界面约定）。
3. **组合**：Edit 图可与 Style Reference、Inspiration、Moodboards、Personalization 混用，但它们各自算各自的附件类型，不要以为"4 张 Edit 图 + 2 张 sref"都算在 4 张内。
4. **指令**：Edit Model 要的是"改什么 / 保留什么"的自然语言指令，不是文生图式画面堆词。官方示例包括换装、换背景、加物体、多图合成、换视角。
5. **结果**：Edit 结果不能 Remix；编辑 V9 图得到的是 V8.2 Edit Model 的产出；编辑后不会再继承"V9 原生"标签。需要继续迭代时，从详情页继续 Edit 或回母版重开。

## 5. 官方没有承诺什么（不要替官方加戏）

| 常见误传 | 官方实际口径 | 本技能的处理 |
|---|---|---|
| "V9 能 100% 锁定同一个人" | 只说 Edit Model "does a better job" keeping faces/characters consistent | 验收时说"像 / 有漂移 / 不像"，不报相似度百分比 |
| "有隐藏的人物权重参数" | 现行参数表没有 Edit Model 权重；`--cw`/`--ow` 只属 V6/V7 | 不发明参数；用指令保留项 + `--raw` 控制 |
| "`--cref`/`--oref` 在 V9 只是不推荐" | V8.X/V9 已不支持；`--oref` 只能 V7，`--cref` 只能 V6/Niji 6 | 校验器直接拦截并给替代 |
| "`--seed` 可以锁脸" | Seed 只是同一 prompt 的随机起点，不是人物书签 | 跨场景只认 Edit 图 + 已批母版 |
| "细节（痣、雀斑、logo）能完全还原" | 官方在 Omni Reference 文档就提示精细细节未必完全一致 | 身份锚点只取 3–5 个稳定、显眼的特征；不拿小痣当唯一依据 |
| "Thinking 能让换脸更像" | Thinking 是 V9 生成模式，官方未说明适用 Edit Model | Edit 指令不加 `--thinking`；只用于纯文生图关键帧 |

## 6. 网页端真实操作路径（2026-12-16 改版后的语义位置）

| 要做的事 | 入口（以界面文字为准） | 要点 |
|---|---|---|
| 带人物参考图生成 | Imagine bar 下方 **Attachments** 药丸 → 选图 → 保持 **Edit with prompt** | 最多 4 张；第一张定 AR；有附件时预览关闭 |
| 改已有图的脸/局部 | 点开图片 → **Describe changes to make...** / **Select** / **Add** | Add 最多再加 3 张；Select 只重绘选区 |
| 改画幅/扩图 | 图片详情页 **Reframe**，或 Image 药丸 → Aspect Ratio，或 `--ar` | 编辑默认沿用首图比例，必须显式覆盖 |
| 选模型版本 | **Settings** 药丸 → Version | 不要为"统一版本"手动切模型；V9 编辑自动走 V8.2 Edit Model |
| 加风格/情绪板 | **Styles** 药丸 | 与人物参考分开加；不要拿风格图当身份图 |
| 开 Raw | **Settings** 药丸 → Raw，或 `--raw` | 人物替换/多角色建议开 |
| 开 Thinking | **Image** 药丸 → Thinking，或 `--thinking` | 只用于 V9 文生图；Edit 流程不用 |
| 出图后放大 | 图片详情页 **Upscale**（4K 单按钮） | 先验收身份，再花 2.5 GPU 分钟 |
| 存合格图 | 图片 → More options / 下载；或 Organize 批量选择 | 合格的母版资产单独归档，命名见 `templates/character-asset-manifest.json` |

> 界面会持续改版：用"页面状态 → 按钮文字 → 结果判断"识别，不记固定坐标。无法确认当前界面时，让用户发截图或按 `workflows/web-operation.md` 的截图判读流程处理。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
