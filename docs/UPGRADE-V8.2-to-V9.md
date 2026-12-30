# 升级对照报告：V8.2（原项目）→ V9（TENOVA Midjourney V9 Director V1.0）

日期：2026-12-30。原始项目：`pbotsaris/midjourney-skill`（V8.2 基线，2026-07 核验）。新技能：`tenova-midjourney-v9-director` V1.0。

## 1. 原项目能力清单（逐文件审查）

| 原文件 | 原内容 | 有效部分 | 过时/冲突部分 |
|---|---|---|---|
| `README.md` | 技能定位、安装（Claude Code `~/.claude/skills/`、Claude.ai 上传 zip）、使用示例 | 提示词直接可粘贴、旧参数会被标记 | 只写 Claude 安装路径；只覆盖 V8.2；"`--oref` 给 V8.2 用"已过时 |
| `SKILL.md` | 提示词解剖（`[图] [文] [参数]`）、写法 6 条、V8.2 参数速查、V8.x 移除项、尺寸、输出格式 | 语法规则、描述而非指令、双引号文字、`--raw`、输出格式 | 默认 V8.2；`--oref/--ow` 列为可用；无 Thinking / Live Preview / 4K / `--tile x/y` / Edit Model / 新网页；`--sd/--hd` 语义被 4K 放大取代；`--oref` 在 V8.X 已移除 |
| 原项目 `parameters.md` | 参数详解、版本兼容、移除项表 | 参数范围/默认值的多数事实（`--s` 0–1000、`--c` 0–100、`--w` 0–3000、`--seed`、`--sref/--sw`、`--iw`、`--p`、`--exp`）、语法三条 | "V8.2 3 处边缘：`--oref` 可用 + 强制 V7"、`--quality` 替代说法、Upscalers 为 Subtle/Creative、无 `--draft` 新形态、无 `--thinking`、无 `--tile x/y` |
| 原项目 `image-references.md` | 五种用图方式（Image Prompt / SRef / Omni Reference / Describe / Editor）、规则、技巧 | 四类输入的功能差异、`--iw`、`--sref` 写法与禁忌、Describe 的非确定性 | "Omni Reference 用于 V8.2" 已过时（V8.X/V9 移除，由 Edit Model 取代）；无 Inspiration 新名；无 Edit Model 四图机制；Style Reference 的 `--sv` 说明不完整（缺 V6/V7 版本数与默认） |
| 原项目 `editing.md` | Editor（Light / Full Edit tab）、Layers、Retexture、Pan、Zoom Out、Vary Region、Variations、Remix、Upscalers | 编辑思路、Pan/Zoom Out 语义、Remix 概念、放大尺寸思路 | "V8.x 的 Editor/Vary Region 跑在 V6.1" 已被新架构替代；Retexture 仅 V7 及更早；Layers/Smart Select 的旧 UI 描述不再适用；Subtle/Creative 放大被 4K 取代；无 Edit Model 指令框、Select、Reframe、Add、Change Style、Animate |
| 原项目 `video.md` | 图生视频、参数、批量成本、Extend、分辨率表、提示写法 | 几乎全部仍然有效（参数集、时长、成本、分辨率表） | 需补充新网页入口（Image 药丸切 Video、Animate 面板、Extend Auto/Manual）、Draft/HD 交互、套餐细节与"原始图参数被剥离" |

## 2. 官方事实变化（V8.2 → V9）对照

| 主题 | 原项目（V8.2 时代） | 2026-12-30 官方事实 | 新技能落在哪 |
|---|---|---|---|
| 默认模型 | V8.2（2026-07-24 起） | V9（2026-12-09 起）；V8.2 为上一代默认 | `SKILL.md` 硬规则、`references/v9-model.md` |
| 提示词长度 | 1,024 字符，超出自动缩短改写 | 4,096 字符 | `SKILL.md` 速查、`workflows/text-to-image.md` |
| 文本渲染 | 双引号短词，建议 `--raw` | 更可靠，可排段落文字与简单图示；仍需验收 | `references/v9-model.md` |
| 深度生成 | V8.2 "Thinking" 仅 Rerun | V9 `--thinking` / Image 药丸 Thinking；成本 SD 2.5 / HD 3.5 分钟 | `references/v9-parameters.md`、`workflows/web-operation.md` |
| 实时预览 | 无 | Live Preview（V9 首发，V8.2 亦有；不兼容附件与 seed） | `references/web-interface.md` |
| 放大 | Subtle / Creative 2K | 4K Upscaler（V8.X/V9），SD×4、HD×2，1:1 达 4096×4096、16:9 达 5824×3264，约 2.5 分钟；单按钮 4K；Draft 只能升 HD | `workflows/web-operation.md`、`references/v9-parameters.md` |
| 分辨率 | `--sd`/`--hd` | Draft（24 张/0.5 分钟/512 级/仅网页）/ SD / HD（2 分钟） | `references/v9-parameters.md` §1 |
| 铺砖 | `--tile` | `--tile` + `--tile x`（左右）+ `--tile y`（上下），V8.X+ | `references/v9-parameters.md` §1 |
| 人物一致性 | `--oref`（V7 强制、2× GPU） | Edit Model（最多 4 图，V8.X/V9），V9 图由更新后的 V8.2 Edit Model 编辑 | `references/character-consistency.md`、`workflows/face-replacement.md` |
| 角色参考 | `--cref/--cw`（V6）→ `--oref` | 统一为 Edit Model | `references/v9-parameters.md` §6 |
| 画质参数 | `--quality` 已移除 | 仍不支持（V7 为最后） | 同上 |
| 速度 | Fast/Relax，无 Turbo | Fast/Relax，无 Turbo（V7 及更早才有）；Relax 视频仅 Pro/Mega 且 SD | `references/v9-parameters.md` §4 |
| 网页形态 | 旧 UI（Edit 按钮、Organize 页、Settings 面板） | 新 UI：提示栏五药丸、Create/Organize 合一、图片详情页 Creation actions、文件夹共享、旧 UI 仍可切回 | `references/web-interface.md`、`workflows/web-operation.md` |
| 编辑工具 | Editor + Layers + Retexture + Vary Region | Edit Model 指令框 + Select + Reframe + Add + Change Style + Animate；Retexture 已下线 | `references/edit-model.md` |

## 3. 结构对照

| 原项目 | 新技能 | 说明 |
|---|---|---|
| `SKILL.md`（约 85 行，含全部速查） | `SKILL.md`（规则 + 路由 + 速查 + 输出契约） | 不把长知识堆在入口；description ≤1024 字符 |
| 4 个 references | 15 个 references | 每个主题独立可加载；新增 V9 模型、版本兼容、网页地图、Edit Model、风格参考、个人化、光影、摄影、构图、人物一致性、合规、来源清单 |
| 无 workflows | 12 个 workflows | 端到端流程 |
| 无 templates | 5 个 templates | 可填模板 |
| 无 scripts | 2 个 scripts（+ 离线测试 runner） | 规则自检、结构自检，纯标准库、无网络 |
| 无 tests | 20 项用例 / 23 条离线断言 / 回归报告 | 离线与真实测试分开记录 |
| README 只讲 Claude | README + INSTALL + CHANGELOG + SOURCE-LICENSE + docs | 覆盖 Windows 11 + Codex 安装、升级报告、已知问题、许可与来源 |

## 4. 保留 / 升级 / 清理清单

**保留（事实或方法仍有效）**
- 提示词三段式 `[图] [文] [参数]` 与三条语法规则。
- 描述而非指令、具体名词与数量、用 `--no` 而非"不要"、双引号文字、`--raw` 提升服从/写实。
- 参数核心区间：`--s` 0–1000 默认 100；`--c` 0–100 默认 0；`--w` 0–3000 默认 0；`--seed` 0–4294967295；`--sw` 0–1000 默认 100；`--iw` 默认 1；`--exp` 存在。
- 视频：5 秒起、每次 Extend +4 秒至 21 秒、仅 6 个参数、批量成本表、分辨率表。
- `--sref` 写法与"文字保持简单、别打架"原则；`--sref random`；风格码不可自造。
- 旧参数需被标记并给出替代的思路。

**升级（V8.2 → V9）**
- 版本、长度、Thinking、Live Preview、4K、`--tile x/y`、Draft 新形态、HD 成本、Relax/视频套餐限制。
- 用图体系改为 Edit Model / Inspiration / Style Reference / Moodboard / Personalization 五类。
- 网页手册全部重写为新版；旧称（Vary Region / Zoom Out / Image Prompts）附注。
- 文案从"prompt 写作助手"升级为"视觉导演"：新增光影、摄影、构图、人物一致性、质检、合规、商业场景。

**清理（不再建议）**
`--cref --cw --oref --ow --quality --q --turbo --stop --sameseed --uplight --style(code) --creative --test --testp --niji(V9 混用) ::权重 Retexture Subtle/Creative 放大 Draft 的 V7 旧形态 Editor 旧标签页流程`。

## 5. 结论

原项目的语法与参数知识约 60% 仍成立，但版本默认、人物一致性路径、编辑工具链、放大与网页 UI 都已换代；若只改版本号会导致：给出已失效的 `--oref`、让人找不到不存在的 Editor 按钮、漏掉 Thinking/Live Preview/4K、仍按 1,024 字符限制提示词。V1.0 已按 2026-12-30 官方文档逐项重写，未验证项集中列入 `docs/KNOWN-ISSUES.md`。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
