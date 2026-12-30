# 已知问题与未验证功能清单

核验日期：2026-12-30。原则：不编造、不掩盖；官方文档互相矛盾处如实标注并给出采用口径。

## 0. V1.1 人物一致性专项的已知限制（先看）

| # | 项 | 现状 | 本技能处理 |
|---|---|---|---|
| C1 | 两篇指令指定的 Reddit 帖无法读取 | r/aifilmmaking `1ysxhae`、r/midjourney `1yvkzv7` 直接访问返回 403/登录墙，r.jina.ai 代理亦失败（2026-12-30） | **未引用其正文与观点**；保留链接待人工核对；不把搜索摘要当原文 |
| C2 | 人物方法全部未实测 | 18 个模板、五个人物工作流、资产体系均只完成静态规则/逻辑校验；未真实出图、未真实操作网页 | 报告分列 S/B/G 三种状态；G 全部写"未执行"；要求用户授权后手动生成回传 |
| C3 | Edit Model 无官方参考权重 | 官方没有类似 `--cw`/`--ow` 的 Edit Model 权重参数；社区教程里的"权重"多为旧版或主观感受 | 不发明参数；用锚点、指令保留项、`--raw`、参考图数量控制；校验器拦截旧权重参数 |
| C4 | Thinking 与 Edit Model 的关系未说明 | 官方只把 Thinking 作为 V9 生成模式（Image 菜单/`--thinking`），未说明对 Edit Model 的作用 | Edit 指令默认不加 `--thinking`；validator 对 edit+thinking 给 WARN |
| C5 | 槽位约定/八模块/闸门/评分/重试上限为内部规则 | 非 Midjourney 官方机制 | 所有相关文件明确标注"本技能规则/内部标准，非官方" |
| C6 | 社区来源版本不一致 | Compendium（V6 `--cref` 时代）、Glibatree（旧助手）、sureprompts（V9 更新）、aistheticos（跨工具）、Fast Hours Ep.94（2026-12-18 V9 实测） | `references/creator-methodology.md` 逐条记录来源/日期/版本/验证状态；旧参数不迁移，只迁移方法论 |
| C7 | 4 图上限与 3 人以上同框 | Edit Model 上限 4 张（含原图），多人只能靠拼板或逐人替换；拼板会降低单脸分辨率 | `workflows/multi-character.md` 明示上限与三条路径；真实效果待验证 |
| C8 | 人脸相似度不可量化 | 官方无相似度指标；本技能不输出百分比 | 用"像 / 有漂移 / 不像 + 证据"与内部 100 分表；无法看图写"待人工验收" |
| C9 | 官方未提供"正脸→90° 侧面"稳定转换保证 | V9 文档只给出视角指令示例，未承诺身份保持率 | 角度逐级建资产（正面→45°→侧面）；大角度后复检；不承诺一次成功 |
| C10 | 提示词模板为英文占位符 | 未填占位符不能直接提交；部分 `[X / Y]` 选项需人工择一 | 模板头部写明替换规则；测试中填值后校验通过，不代表真实生成效果 |

## 0.3 V1.4 品牌标准化与开源发布的已知限制（先看）

| # | 项 | 现状 | 本技能处理 |
|---|---|---|---|
| B1 | **X（Twitter）主页未能在本次自动化校验中直接打开** | Threads 主页、Discord 邀请（Discord API 返回 guild "Omni AiLab"）、官网与 GitHub 仓库均核验可访问；X 页面在本次抓取环境下连接失败 | 按用户提供的公开资料原样写入 README；发布前请人工点开一次确认，若失效按"记录问题、不编造替代链接"处理 |
| B2 | **上游仓库无许可证** | `pbotsaris/midjourney-skill` 经 GitHub API 查询 `license` 为 `null`，无 LICENSE 文件 | 不复制、不再分发上游文本或代码；本项目为对照官方文档的独立重写（n-gram 重叠 0.015%，均为通用术语）；上游署名以自愿致谢形式保留在 `SOURCE-LICENSE.md` |
| B3 | **官网域名口径与历史仓库不同** | 既有 OmniAiLab 开源仓库页面写的是 omniailabx.com；本技能按 V1.4 指令统一使用 www.omniailab.cn | 只在本仓库使用 omniailab.cn；不改动其他仓库；两站实际归同一生态，以官网当前线上为准 |
| B4 | **未列 WhatsApp** | 旧 OmniAiLab 仓库 README 列有 WhatsApp 社区链接；V1.4 指令明确不添加 WhatsApp | 本仓库 README 与文档只列 Discord、Threads、X、邮箱、微信 |
| B5 | **B/G 验证仍未执行** | V1.4 只做品牌、文档与开源卫生增量，未做真实网页操作或真实出图 | 对外只声称 S 级；`tests/regression-report.md` 明确写 B/G 未执行 |
| B6 | **v1.4.0 首次发布时项目名误写** | 首次推送把正式名称误写成 "TENOVA Media Journey V9 Director"（仓库名、README、SKILL.md、文档、Release 同步出错），经开发者指出后已全量改回 **TENOVA Midjourney V9 Director**（`tenova-midjourney-v9-director`）并重建 Release 资产 | 校验器 8f 段把误写形式列为禁止残留字符串；正式名称以本文件、README、SKILL.md 与仓库名为准 |

## 0.2 V1.3 审美自由度的已知限制（先看）

| # | 项 | 现状 | 本技能处理 |
|---|---|---|---|
| F1 | **审美自由度为内部规则** | 不是 Midjourney 官方功能；官方无"少写约束更好看"的承诺 | 全部相关文件标注"本技能内部规则"；不改写官方能力口径 |
| F2 | **无真实 A/B 数据** | 未对比"最小约束 vs 堆镜头参数"在 V9 上的身份保真与画面质量差异 | 不声称已实测；只按原则与已验证的旧参数/4 图机制给规则；真实对比待用户授权出图后补 G 记录 |
| F3 | **模式判定可能边界模糊** | 用户说"要高级感/像杂志"时 A 与 C 难分 | 默认判 A 或 C 均可，写明判定依据；用户点名具体风格→C；不确定时少加约束、不加未点名项 |
| F4 | **`--raw` 默认关闭的风险** | `--raw` 原本被用作"提高指令服从"手段；改为条件化后，首轮漂移概率可能略升 | 漂移即按 `workflows/identity-drift-recovery.md` 加 `--raw`/降 `--s`/回母版；身份仍是硬门槛；`W_OVERSPEC` 只提示不阻断 |
| F5 | **过度约束 lint 为关键词计数** | 用户点名要 `85mm`/`f/1.4` 时也会触发 `W_OVERSPEC` | 只作 WARN 不阻断；hint 明示"用户未点名时"才需要删；不因告警判失败 |
| F6 | **攻略库旧条目与新基线并存** | P01–P16 正文仍写有旧参数建议 | 头部 §0.1 声明"冲突以本基线为准"；validator 检查基线存在；未逐条重写以避免破坏既有测试与来源记录 |
| F7 | **"不因审美偏好重生成"依赖执行者自律** | 智能体无法确知用户口味；用户可能确实不满意 | 只要不触犯硬失败/点名项/技术缺陷就不判返工；用户若要另一种风格，按模式 C 作为"新要求"重做一轮，不叫修复 |

## 0.1 V1.2 Operator 的已知限制（先看）

| # | 项 | 现状 | 本技能处理 |
|---|---|---|---|
| O1 | **Operator 未做真实网页执行** | 17 步、G0、提交前确认、保存归档只通过文档与脚本校验；未在真实登录网页跑过任何一步，无 B 级证据（2026-12-30） | 报告只写 S；`tests/operator-cases.json` 仅证明规则/指令/参数合法；首次真实运行需用户授权并逐轮回传 |
| O2 | **ToS 仍限制自动化工具** | 官方第 1 条原文未变；本技能不声称官方已允许自动化 | `references/platform-compliance.md` 如实声明；G0 风险确认；低速单步、每次提交前确认、遇验证码/风控即停、不批量/并发；风险由用户判断 |
| O3 | 通卡解析依赖视觉能力 | 无图像查看能力就无法解析 12 项属性或判断 AI 通卡 | 一律标"待人工"；给用户补图/裁切清单；不伪造属性与裁切结果 |
| O4 | 无损裁切依赖本地图像工具 | 环境无裁切工具时不能产出派生图 | 只裁不缩规则写明；无工具时输出"待人工裁切"清单（源图/裁切框/产出名），不拉伸不 AI 补全 |
| O5 | 网页文案漂移 | 官方仍在改版，DOM 标签/药丸名可能与 `workflows/web-operation.md` 不一致 | 语义按钮名 + 页面状态识别，以实际界面为准，记差异到本文件；不写死坐标；无法确认即停 |
| O6 | 提交前确认增加操作摩擦 | 每次消耗 GPU 的提交都要用户确认 | 有意设计（防误耗额度）；不提供"跳过确认"开关；用户可在任务单把预算调低/调高，但每次提交仍确认 |
| O7 | 三类验收状态未混写但 B/G 全空 | 网页操作（B）与真实出图（G）均未执行 | S/B/G 分列；任何"已验证/已通过"只能指 S；用户回传后才能升级 |
| O8 | 案例实验库无真实案例 | `templates/case-log.json` 只有 schema 与示例结构 | 不预填假数据；首次真实任务后由用户确认写入；`prioritized` 需 2 个不同任务 G 通过 |
| O9 | 视频/多人 3+ 仍为高成本或高不确定项 | 视频默认不授权；3 人以上拼板效果未实测 | 攻略 P10/P16 标 P1/P2；视频默认关闭、`--bs 1` 起、逐项授权 |

## 1. 官方文档内部差异（已按一种口径采用，待官方澄清）

| # | 差异 | 涉及页面 | 本技能采用口径 | 影响 |
|---|---|---|---|---|
| D1 | Change Style 的成图版本：Modifying 文章写 "restyled images will be generated in V8.2"，但 V9 已是默认版本 | Modifying Your Creations | 视为旧文残留；实际操作以界面显示的模型/版本为准，不承诺 V9 或 V8.2 | 低：只影响"一键换风格"结果归属 |
| D2 | Edit Model 兼容版本：Modifying 文章写 "works with V8.1 and V8.2 images"；Edit Model 文章写 "compatible with versions 8.X and 9" | Modifying / Edit Model | 采用"V8.X 与 V9；V9 的编辑由更新后的 V8.2 Edit Model 执行" | 低 |
| D3 | Live Preview 版本归属：Prompt Basics / Version 写 "New for V9"；12/16 改版日志写 "On V9 and V8.2" | Prompt Basics / Version / Changelog | 采用"V9 与 V8.2 均有"（改版日志时间更晚） | 低 |
| D4 | Editor 状态：Version 对照表 V9 列写 "UI Replaced"；Edit Model 文章仍指向 `/editor` 上传外部图 | Version / Edit Model / Modifying | 采用"旧 Editor 界面已被图片详情页取代；`/editor` 仅作为上传外部图进入编辑的入口" | 中：回答"Editor 在哪"时需解释 |
| D5 | `--quality` 的替代：Legacy 文章提到 "--fast (replaced with Quality)" 属远古关系；现行对照表 Quality 在 V7/V8/V9 均不支持 | Legacy Features / Version | 采用对照表：Quality 仅 V7 支持，V9 用 Draft/SD/HD | 低 |

## 2. 官方未单独说明（V9 下的行为未核验）

| # | 项 | 现状 | 技能中的处理 |
|---|---|---|---|
| U1 | `--sv` 在 V9 的行为 | Style Reference 文章只按 V6（默认 4）与 V7（默认 6，`--sv 4` 为旧模型）描述 | 不默认写 `--sv`；validator 给出 WARN；需复现老风格码时建议小成本实测 |
| U2 | `--repeat` / 排列组合 `{}` 在 V9 的档位限制与计费 | 参数列表仍有 `--repeat`，对照表仍列 Vary 等；旧细则（Fast only、Basic 4 / Standard 10 / Pro-Mega 40）未见更新 | 视为可用但未复核；validator 提示 WARN 并说明逐条计 GPU |
| U3 | `--exp` 的数值范围与语义 | 对照表 V9 ✅；现行文章无范围说明 | 默认不推荐；validator 给 WARN |
| U4 | `--weird` 的细则 | 仅对照表 V9 ✅；现行参数页无 2026-12 更新细节 | 沿用 0–3000 默认 0（多版本一致） |
| U5 | `--profile` 长写 | 参数列表写 "`--profile` or `--p`"；各功能文章只用 `--p` | 两者皆接受；文档以 `--p` 为主 |
| U6 | Draft 图能否被 Edit Model 编辑后的最终分辨率 | Resolution 写 "Edits to a Draft image are created in SD"；未明说是否随后可 4K | 采用"编辑出 SD，可再走 4K 放大" |
| U7 | Thinking 与 `--draft` 同用 | 无说明 | validator 给 WARN，不建议同用 |
| U8 | `--tile x` / `--tile y` 的可用版本 | Tile 文章写 "V8.X and later"；Version 对照表把 x/y 归于 V9 列 | 采用"V8.X 及以上"（文章更具体） |

## 3. 未执行的测试（不冒充已验证）

| 项 | 状态 | 原因 |
|---|---|---|
| 真实网页操作（点击、上传、生成、放大、视频） | **未执行** | ① 不消耗用户 Midjourney GPU 额度；② Midjourney ToS 第 1 条与社区准则禁止自动化工具访问/交互/生成；③ 未获得用户手动操作截图/授权 |
| 真实出图视觉验收（人物替换、三人合影、光影修正等） | **未执行** | 同上；`tests/regression-report.md` 中"视觉测试"列全部为"未执行" |
| Live Preview 实际刷新行为与 Describe and send 可用性 | 未实测 | 依据官方文章与改版日志 |
| 4K 放大实际像素输出（如 16:9 → 5824×3264） | 未实测 | 官方 Upscalers 表数据 |
| 新版界面按钮位置的截图核对 | 未做 | 无用户截图；文字依据官方文章与 12/16 改版日志 |
| 账号档位相关的 Relax/视频限制、GPU 余额 | 未实测 | 依赖用户账号 |

> 若需补齐真实测试：由用户本人手动生成并把截图/原图回传，本技能可做"截图判读 + 质检 + 修复指令"，仍不代操作。

## 4. 打包与安装相关

| # | 项 | 说明 | 处理 |
|---|---|---|---|
| P1 | 目录名与 `name` 不一致（历史问题） | V1.4 已统一：目录名、`name`、GitHub 仓库名均为 `tenova-midjourney-v9-director` | **已关闭**；`validate_skill.py` 现在把不一致报为 error |
| P2 | 压缩包在 Windows 资源管理器解压后可能多一层同名目录 | 不同解压工具行为不同 | `INSTALL.md` 明确"SKILL.md 必须在文件夹根部" |
| P3 | 旧版 Codex 只识别 `~/.codex/skills`，新版文档写 `~/.agents/skills` | 路径随版本变化 | `INSTALL.md` 给出两处 + `/skills` 自检法 |

## 5. 内容层面的已知局限

- 人物一致性方法基于官方 Edit Model 能力与通用摄影/造型经验，**无成功率数据**；不承诺任何相似度指标。
- 电影光影/摄影/构图为通用导演知识，不来自 Midjourney 官方；不同模型版本对同一词的反应可能有差异。
- 成本数字均为官方"约数"，实际按账号、并发、分辨率浮动；`--bs`、HD、Thinking 可能更高。
- 平台规则会变；ToS 引用以 2026-05-27 生效版为准，使用前请复核。

## 6. 反馈与维护建议

1. 每月复核 `references/official-sources.md` 的链接与关键数字（版本、默认值、成本、界面名）。
2. 官方一旦更新 `--sv`、`--repeat`、`--exp` 说明，优先补 `references/v9-parameters.md` §3/§2 与 validator 规则。
3. 收到用户真实截图后，把界面差异补进 `references/web-interface.md` 并在本文件关闭对应条目。

## 7. 下一版候选（不晚于 V9.x 变化时）

- 真实网页回归：截图驱动的新版 UI 校验记录（需用户手动）。
- 人物专项真实对比：M1/M2/M3 各跑 T01/T04/T05/T11，用用户回传成图更新 `tests/regression-report.md` 的 G 状态。
- Operator 首跑：用户授权后按 O01→O03→O05→O10→O11 实跑一遍网页 17 步（只读→解析→方案→1 次提交→验收→保存），把 B 级证据补进 `tests/regression-report.md`；同步校准 `workflows/web-operation.md` 的界面文案。
- 审美自由 A/B 实测（G）：同一人物母版分别在"最小约束"与"旧版堆参数"下各出 1 轮（模式 A），记录身份相似度的人工判断与画面质量，用用户回传成图更新 `tests/regression-report.md`；未授权前不跑。
- 若官方后续为 Edit Model 增加参考权重/角色档案，优先复核 `references/v9-official-capabilities.md` 与 `references/v9-character-consistency.md`。
- 多语言提示词对照（中/英/日）与中文提示词质量说明。
- 风格码库示例清单与本地项目模板（品牌色板 → Moodboard 搭建 SOP）。
- 开源发布后：把首个真实 Operator 会话与首轮真实出图证据补入 `tests/regression-report.md`（B/G），并把 X 主页等外部链接做一次人工复核。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
