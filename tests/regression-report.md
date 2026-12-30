# 回归测试报告

- 技能：TENOVA Midjourney V9 Director **V1.4（品牌标准化与开源发布）**；基线 V1.3（其下 V1.2/V1.1/V1.0 历史记录保留）
- 日期：2026-12-30
- 环境：Windows 11（Git Bash / PowerShell 可用），Python 3.13（仅标准库）
- 范围：**S 静态离线回归（已执行）** + **B 浏览器操作验证（未执行）** + **G 真实生成视觉验证（未执行）**。三种状态分开记录，互不替代；文档核验（D）另列于 `references/official-sources.md`。

## 0. V1.4 增量回归结果（最新，实际执行）

日期：2026-12-30｜增量主题：正式更名 TENOVA Midjourney V9 Director、品牌标准化、中英文 README、MIT 许可与开源卫生校验｜范围：**仅 S 静态离线**；B/G 未执行。

| 命令 | 结果 |
|---|---|
| `python tests/run_offline_tests.py` | **94/94 offline cases PASSED across 7 suites**（基础 23 + 人物 30 + Operator 14 + 审美自由 15 + 开源卫生 12） |
| `python scripts/validate_skill.py` | **PASS，0 error / 0 warning**；78 个文件约 700 KB；SKILL.md 正文 199 行 / 17,947 字符，description 625 字符（≤1024）；10 个 JSON 可解析；18 个电影模板；攻略库 16 条 × 13 字段；新增 8f 开源卫生检查通过 |
| `python scripts/validate_parameters.py --help` | 正常（ZIP 复验目录执行） |

### 0.1 套件明细（V1.4）

| 套件文件 | 断言数 | 结果 | 覆盖 |
|---|---:|---|---|
| `tests/offline-cases.json`（V1.0 基线） | 23 | 23/23 PASS | 20 项基础用例 + 反例；V1.4 未回退 |
| `tests/character-consistency-cases.json`（V1.1） | 16 | 16/16 PASS | T01–T07、T13–T15；未回退 |
| `tests/identity-replacement-cases.json`（V1.1） | 7 | 7/7 PASS | T08–T10；未回退 |
| `tests/multi-character-cases.json`（V1.1） | 7 | 7/7 PASS | T11、T12、T18；未回退 |
| `tests/operator-cases.json`（V1.2） | 14 | 14/14 PASS | O01–O14；未回退 |
| `tests/aesthetic-freedom-cases.json`（V1.3） | 15 | 15/15 PASS | F01–F15；未回退 |
| `tests/open-source-cases.json`（V1.4 新增） | 12 | 12/12 PASS | OS01–OS12：中英文 README、LICENSE、SOURCE-LICENSE、CONTRIBUTING、SKILL 品牌页、INSTALL |
| **合计** | **94** | **94/94 PASS** | — |

### 0.2 校验器新增（8f 开源卫生段）

- 名称必须为 `tenova-midjourney-v9-director` 且 frontmatter 声明 `license: MIT`；SKILL.md 含品牌标题、开发者、两个官网。
- `README.md` 与 `README.zh-CN.md` 各 ≥21 个编号章节且数量相等，互相包含语言切换；含全部生态/社区要素；不得出现旧域名与未批准的即时通讯链接。
- `LICENSE` 含 MIT 标题、版权行、开发者、官网。
- 全部 60+ Markdown 文件必须带品牌页脚；除历史记录文件（`CHANGELOG.md`、`docs/KNOWN-ISSUES.md`）外不得残留旧名称、旧域名与未批准的即时通讯链接。
- 全仓扫描：疑似密钥模式（`ghp_`、`github_pat_`、`sk-`、`AKIA`、私钥、Bearer 令牌）命中即 error；个人绝对路径模式只告警；不得提交图片、压缩包、`.har`、`.pem` 等二进制/敏感文件。

### 0.3 品牌与链接核验（2026-12-30 实际执行）

| 项 | 方式 | 结果 |
|---|---|---|
| `https://www.omniailab.cn` | HTTP 请求 | 200 |
| `https://tenova.vorvi.cn` | HTTP 请求 | 200 |
| `https://github.com/tomatoparkdao` | HTTP 请求 | 200 |
| Discord `https://discord.gg/vdgTEpXMh3` | Discord Invite API | 有效（guild "Omni AiLab"，描述含 omniailab.cn） |
| Threads `https://www.threads.com/@mochiballai` | 页面抓取 | 可访问（Mochiball / mochiballai） |
| X `https://x.com/BinlyYap29649` | 页面抓取 | **本次环境连接失败，未直接核验**；按用户资料写入，已记入 `docs/KNOWN-ISSUES.md` B1 |
| 上游 `pbotsaris/midjourney-skill` | GitHub API | `license: null`，无 LICENSE 文件；与本技能 n-gram 重叠 0.015%（均为通用术语） |
| 生态仓库 `omniailab-ai-director`、`omniailab-ai-architect`、`registered-architect` | GitHub API | 均存在、公开、MIT |

## 0A. V1.3 增量回归结果（历史记录，保留）

日期：2026-12-30｜增量主题：审美自由度机制（Identity Consistency × Aesthetic Freedom）｜范围：**仅 S 静态离线**；B/G 未执行。

| 命令 | 结果 |
|---|---|
| `python tests/run_offline_tests.py` | **82/82 offline cases PASSED across 6 suites**（基础 23 + 人物 30 + Operator 14 + 审美自由 15） |
| `python scripts/validate_skill.py` | **PASS，0 error / 0 warning**；71 个文件约 608 KB；SKILL.md 正文 194 行 / 17,320 字符，description 581 字符（≤1024）；校验器自测 7 例；9 个 JSON 可解析；18 个电影模板；攻略库 16 条 × 13 字段；新增 8e 审美自由检查通过 |
| `python scripts/validate_parameters.py --help` | 正常（ZIP 复验目录执行） |

### 0.1 套件明细（V1.3）

| 套件文件 | 断言数 | 结果 | 覆盖 |
|---|---|---|---|
| `tests/offline-cases.json`（V1.0 基线） | 23 | 23/23 PASS | 20 项基础用例 + 反例；V1.3 未回退 |
| `tests/character-consistency-cases.json`（V1.1） | 16 | 16/16 PASS | T01–T07、T13–T15；未回退 |
| `tests/identity-replacement-cases.json`（V1.1） | 7 | 7/7 PASS | T08–T10；未回退 |
| `tests/multi-character-cases.json`（V1.1） | 7 | 7/7 PASS | T11、T12、T18；未回退 |
| `tests/operator-cases.json`（V1.2） | 14 | 14/14 PASS | O01–O14；未回退 |
| `tests/aesthetic-freedom-cases.json`（V1.3 新增） | 15 | 15/15 PASS | F01–F08/F15 文档与口径；F09/F10/F14 合法提示词（无过度约束告警）；F11 过度约束告警 `W_OVERSPEC` + `W_NO_MANY`；F12/F13 旧参数反例被拒 |
| **合计** | **82** | **82/82 PASS** | — |

### 0.2 审美自由专项状态（F01–F15）

| 用例组 | 静态离线（S） | 浏览器（B） | 真实生成（G） |
|---|---|---|---|
| F01–F08、F15（规则/文档/口径覆盖） | 通过 | 未执行 | 未执行 |
| F09、F10、F14（合法最小提示词/指令） | 通过（仅参数合法，无 `W_OVERSPEC`） | 未执行 | 未执行 |
| F11（过度约束 lint） | 通过（触发 2 条 WARN，0 error） | 未执行 | 未执行 |
| F12、F13（旧参数反例） | 通过（被拒） | — | — |

### 0.3 新旧规则冲突检查（脚本 + 人工）

| # | 冲突点（V1.2 旧口径） | V1.3 处理 | 校验方式 |
|---|---|---|---|
| 1 | 人物任务"`--raw` 默认加"（`workflows/character-consistency.md`、`references/v9-character-consistency.md`、`references/character-playbook.md`、`templates/reference-image-plan.md`、`references/character-consistency.md`） | 默认不写；漂移 / 模式 B 复现 / 用户要求才加；攻略库新增 §0.1 基线声明覆盖条目旧值 | 8e 禁止串：`--raw` 默认加 / 默认开 / `**默认用**` / 人物任务默认加 必须不出现；F07/F08/F15 正向检查 |
| 2 | `--s` 默认 50–150（SKILL.md、攻略库、参考图编排单） | 默认不动（100）；漂移时再降 50–80 | 8e 禁止串 `` `--s` 50–150 ``；F15 检查"默认不动（100）"；参考图编排单标注为可选项 |
| 3 | 提示词结构默认含光线块 + 镜头块（`workflows/text-to-image.md`、`templates/prompt-templates.md`、`templates/cinematic-prompt-templates.md`） | 光/镜头/调色行改为可选块；新增 T0；电影模板定位为模式 B/C 与漂移修复专用 | F03/F04 检查 T0 与"按需选填"；F09/F10 无 `W_OVERSPEC` |
| 4 | 通用验收"艺术表现"易按个人偏好判 | 审美按成立/自洽评；身份合格且画面优秀时不因风格偏好重生成 | F05 检查按模式取分/不是固定模板/不重生成；`character-quality-review.md` §2.5/§4 已写判据 |
| 5 | Operator 必须实看并打分 | 保留实看与打分；但只对硬失败、点名项未达、技术缺陷修复；"只是不喜欢风格"列"不修" | F06 检查"审美不是硬失败 / 审美偏好不构成修复理由" |
| 6 | 保留项（**不得削弱**）：身份 35 分硬门槛、6 条硬性不合格、22 项保护清单、4 图上限、旧参数禁用、Expr/ToS 红线、17 步与 G0 预算 | 未改动 | 旧 67 条断言仍全部通过；`validate_skill.py` 8b/8c/8d 检查仍通过 |

### 0.4 本轮人工复核要点（非脚本可证）

- 通读 `SKILL.md`：规则 0（最高原则）与规则 1–7 不冲突；规则 5 的参考图分工、规则 6 的 Operator 授权红线、规则 7 的不编造均保持原样。
- `references/aesthetic-freedom.md` 的模式 A/B/C 与 `workflows/operator-session.md` 的"人工辅助 / Operator 授权"已显式声明为正交维度，并在 `README.md` 分两表呈现，避免字母 A/B 混淆。
- T0 与 T01–T18 不冲突：T0 是模式 A 的最小自由模板；T01–T18 头部已注明供模式 B/C 与漂移修复使用，光/镜头行按需。
- "不因审美偏好重生成"写成可执行判据（硬失败 / 点名项 / 技术缺陷 / 否则直接 A 通过），不是口号。
- 新增 lint 仅产生 WARN，不改变任何既有断言 exit code；旧反例仍报 ERROR。

### 0.5 校验器新增检查（`scripts/validate_skill.py` 8e）

- 必需文件清单加入 `references/aesthetic-freedom.md` 与 `tests/aesthetic-freedom-cases.json`（71 文件）；JSON 解析数增至 9。
- `aesthetic-freedom.md`：原则、三模式、默认不约束、约束清单、提示词预算、审美偏好、不重生成、如实报告、V1.2→V1.3、默认不写、只写 `--ar` 共 12 个锚点。
- `SKILL.md`：Aesthetic Freedom、模式 A/B/C、aesthetic-freedom.md、最小约束、最小参数、不重生成 7 个锚点。
- **被取代口径不得残留**：对 5 个文件检查旧默认语句（见 §0.3 第 1、2 行）。
- 跨文件 9 处内容：文生图、人物一致性、身份替换（模式 B）、Operator、提示词模板、电影模板、人物验收单、任务单、攻略库基线。

---

## 1. V1.2 增量回归结果（实际执行）

| 命令 | 结果 |
|---|---|
| `python tests/run_offline_tests.py` | **67/67 offline cases PASSED across 5 suites**（基础 23 + 人物 30 + Operator 14） |
| `python scripts/validate_skill.py` | **PASS，0 error / 0 warning**；69 个文件，约 548 KB；SKILL.md 正文 183 行 / 15,410 字符，description 514 字符（≤1024）；校验器自测 7 例通过；攻略库 16 条 × 13 字段通过；8 个 JSON 可解析 |
| `python scripts/validate_parameters.py --help` | 正常（在 ZIP 复验目录执行） |

### 1.1 套件明细

| 套件文件 | 断言数 | 结果 | 覆盖 |
|---|---|---|---|
| `tests/offline-cases.json`（V1.0 基线） | 23 | 23/23 PASS | 20 项基础用例 + 反例（旧参数、`::`、`--tile`、视频混参）；V1.2 未回退 |
| `tests/character-consistency-cases.json`（V1.1） | 16 | 16/16 PASS | T01–T07、T13–T15；旧参数反例；模板库 18 模板、资产字段、连续性覆盖 |
| `tests/identity-replacement-cases.json`（V1.1） | 7 | 7/7 PASS | T08–T10；`--cref`/`--q`/`--turbo` 反例；22 项保护清单、六类问题、官方矩阵覆盖 |
| `tests/multi-character-cases.json`（V1.1） | 7 | 7/7 PASS | T11、T12、T18；`--oref`/`::` 反例；三路径、八规则、A–J 与 M1–M3 覆盖 |
| `tests/operator-cases.json`（V1.2 新增） | 14 | 14/14 PASS | O01–O09 文档规则覆盖 + O10/O11 合法编辑指令 + O12–O14 旧参数/`--tile` 反例 |
| **合计** | **67** | **67/67 PASS** | — |

### 1.2 Operator 专项状态（O01–O14）

| 用例 | 静态离线（S） | 浏览器操作（B） | 真实生成（G） |
|---|---|---|---|
| O01 攻略库 16 条 × 13 字段 | 通过 | 未执行 | 未执行 |
| O02 通卡解析规则 | 通过 | 未执行 | 未执行 |
| O03 17 步与闸门 | 通过 | 未执行 | 未执行 |
| O04 参考图六类角色 | 通过 | 未执行 | 未执行 |
| O05 平台合规声明 | 通过 | 未执行 | 未执行 |
| O06 网页手册语义映射 | 通过 | 未执行 | 未执行 |
| O07 WorkBuddy/Codex 适配 | 通过 | 未执行 | 未执行 |
| O08 任务单授权与预算 | 通过 | 未执行 | 未执行 |
| O09 通卡解析单 | 通过 | 未执行 | 未执行 |
| O10 替换指令合法 | 通过 | 未执行 | 未执行 |
| O11 换装指令合法 | 通过 | 未执行 | 未执行 |
| O12 反例 `--cref/--cw` | 通过 | — | — |
| O13 反例 Edit+`--tile` | 通过 | — | — |
| O14 反例 `--quality/--turbo` | 通过 | — | — |

### 1.3 人物专项状态（T01–T15，V1.1 起，V1.2 未回退）

| 用例 | S 静态 | B 浏览器 | G 真实生成 |
|---|---|---|---|
| T01–T07（单人物特写/45°/侧面/全身/换装/换景/日夜） | 通过 | 未执行 | 未执行 |
| T08–T10（真人替换 / 保留构图光影 / 古装替换） | 通过 | 未执行 | 未执行 |
| T11–T12（双人 / 三人同框） | 通过 | 未执行 | 未执行 |
| T13（连续 5 镜）、T18（多人混淆修复） | 通过 | 未执行 | 未执行 |
| T14 比例修复、T15 漂移修复 | 通过 | 未执行 | 未执行 |

### 1.4 三种状态汇总

| 状态 | 结果 | 说明 |
|---|---|---|
| **S 静态离线** | **通过**：67/67 | 提示词/指令/参数合法性、文档章节与字段覆盖、JSON 结构、脚本自测；**不证明画面质量或网页可操作性** |
| **B 浏览器操作验证** | **未执行** | 未在真实登录网页执行 17 步；无授权会话与截图证据；ToS 自动化条款风险已写入合规章节 |
| **G 真实生成视觉验收** | **未执行** | 未出图、未耗 GPU；攻略优先级（P0/P1/P2）与评分只是内部规则 |

### 1.5 V1.2 本轮人工复核要点（非脚本可证）

- `references/character-playbook.md`：16 条攻略逐条核对——每条 13 字段齐全；来源只指向官方文档或 `creator-methodology.md` 已记录条目；未出现 `--cref/--cw/--oref/--ow` 作为推荐方案；验证状态全部停在 S，未写 B/G 通过。
- `workflows/operator-session.md`：17 步与 `workflows/web-operation.md` §2 动作名一一对应；提交前确认、预算表、9 条停止条件、降级话术、报告 9 段齐全。
- `references/platform-compliance.md`：保留 ToS 第 1 条原文要点与"不声称官方允许自动化"；授权请求（B 模式）与仍拒绝请求（代登录/批量/绕验证/第三方 API）分列。
- `references/character-card-parsing.md` / `templates/character-card-intake.md`：AI 通卡不得直接当母版；只裁不缩、不得拉伸；权利未确认不生成；看不了图标"待人工"。
- `docs/OPERATOR-ADAPTER.md`：WorkBuddy 走官方 `browser-use`（DOM 语义优先、连接失败报告、不自动降级桌面键鼠）；Codex 无工具时默认人工辅助；不新增插件/MCP/API。
- 未发现新增绝对路径、凭证、虚构案例或虚构测试结果；`templates/case-log.json` 为空样例。

### 1.6 本轮校验器新增检查（`scripts/validate_skill.py` 8d）

- 必需文件清单加入 8 个 V1.2 新文件（2 references、1 workflow、3 templates、1 docs、1 tests）。
- 攻略库：正则解析 `## Pnn｜` 条目 ≥16（实测 16），每条 13 个字段标签齐全。
- Operator 工作流：17 步、G0 授权门、提交前确认、停止条件、降级、待人工、case-log、检查当前模型版本、保存合格图 9 个锚点。
- `SKILL.md`：Operator 入口、攻略库、通卡解析、适配说明、提交前确认、验证码 6 个锚点。
- 跨文件：通卡解析（只裁不缩/不得拉伸/原始通卡/AI 通卡/选图矩阵）、六角色、合规（不声称官方允许自动化/验证码/不批量/风险自担/G0）、网页映射（设置 Edit/Inspiration/Style Reference、保存合格图）、适配（WorkBuddy/Codex/browser-use/人在环/不新增/能力自检）、任务单与通卡单字段、`case-log.json` 三个顶层键。
- JSON 可解析数由 6 增至 8（新增 `tests/operator-cases.json`、`templates/case-log.json`）。

## 2. 文档核验清单（D，2026-12-30）

| 主题 | 来源 | 用途 |
|---|---|---|
| V9 版本与功能矩阵 | Version 文章；V9 公告；12/16 网站改版日志 | 默认版本、Thinking、Live Preview、4K、`--tile x/y` |
| 参数与兼容 | Parameter List；Aspect Ratio；Resolution；Tile；Video；Upscale；GPU Speed | 参数矩阵、成本、网页位置 |
| 编辑与人物 | Edit Model；Modifying Your Creations；Omni Reference（仅 V7）；Legacy Features | 4 图机制、首图定 AR、旧参数失效 |
| 网页操作 | Creating on Web；web changelog 12/16；Organizing Your Creations | 17 步语义映射、五个药丸、保存归档 |
| 合规 | Terms of Service（2026-05-27 生效）；Community Guidelines | 自动化限制、授权门、降级 |

社区来源（Fast Hours Ep.94、sureprompts、aistheticos、aeliavision、Compendium、Glibatree 等）仅作方法论参考并在 `references/creator-methodology.md` 标注日期/版本/可信度；两篇指定 Reddit 帖因 403/登录墙未读取、未引用。

## 3. 未执行项与原因

| 项 | 状态 | 原因 | 补做条件 |
|---|---|---|---|
| Operator 17 步实跑（B） | 未执行 | 未获用户授权的真实登录会话；不在测试中触碰账号 | 用户填写 `templates/operator-task-brief.md` 后授权一次只读+1 次提交的会话 |
| 真实出图人物专项（G） | 未执行 | 不消耗用户 GPU | 用户授权并按 T01→T02/T04→T05/T07→T08→T11/T12 小样回传成图/截图 |
| 通卡解析真图实测 | 未执行 | 尚无用户通卡素材 | 用户提供通卡（已授权）后实跑解析单与裁切清单 |
| 视频/4K/Thinking | 未执行 | 高成本、未授权 | 单独授权并报成本 |
| 4K 放大后身份漂移、视频 Extend 连续性 | 未执行 | 同上 | 同上 |

### 如何补齐（用户手动或授权，低风险顺序）

1. 先做母版：用模板 01 以真实照片生成 A02，确认"像本人"后再继续（约 1 GPU 分钟/轮）。
2. 跑 T02（45°）与 T04（全身）验证角度/头身比；失败按 `workflows/identity-drift-recovery.md` 最小修复，不叠加链式编辑。
3. 跑 T05（换装）与 T07（日夜换光）验证只改一类变量；再跑 T08（换人）检查 22 项保护项。
4. 跑 T11（双人）→ T12（三人）验证拼板法；用 T13 的 S01-01…S01-05 做五镜小样，检查跨镜漂移。
5. Operator 首跑：用户授权会话后按 O01→O03→O05→O10→O11 走一遍只读→解析→方案→1 次提交→验收→保存；回传截图补齐 B 级证据。
6. 把成图回传，本技能按 `templates/character-quality-review.md` 做对照质检并更新本报告（不代提交、不耗 GPU）。

## 4. 变更影响（增量回归）

- V1.0 基础 23 条、V1.1 人物 30 条全部保持通过，未修改其断言含义；未删除任何旧文件。
- 修改的旧文件：`SKILL.md`、`README.md`、`CHANGELOG.md`、`INSTALL.md`、`SOURCE-LICENSE.md`、`references/platform-compliance.md`、`references/reference-image-strategies.md`、`references/creator-methodology.md`、`workflows/web-operation.md`、`workflows/face-replacement.md`、`workflows/visual-quality-control.md`、`docs/CHARACTER-CONSISTENCY-ENGINE.md`、`docs/KNOWN-ISSUES.md`、`tests/test-cases.md`、`tests/regression-report.md`、`scripts/validate_skill.py`、`tests/run_offline_tests.py`。
- 新增 8 个文件：`references/character-playbook.md`、`references/character-card-parsing.md`、`workflows/operator-session.md`、`templates/operator-task-brief.md`、`templates/character-card-intake.md`、`templates/case-log.json`、`docs/OPERATOR-ADAPTER.md`、`tests/operator-cases.json`。

## 5. 历史记录

### 5.1 V1.1（2026-12-30，人物一致性增量）

- `run_offline_tests.py`：53/53 PASS（4 套件）；`validate_skill.py`：PASS（0/0，61 文件约 426 KB，正文 156 行 / 12,142 字符，description 454 字符，6 JSON，18 模板）。
- 未执行 B/G；两篇指定 Reddit 帖 403/登录墙未读取、未引用。
- 当时完成的修复：`--cref/--cw/--oref/--ow/--q/--turbo/--tile/::` 反例全部被拒；通用与人物专项两套评分权重并列说明。

### 5.2 V1.0（2026-12-30，V9 基线）

- `run_offline_tests.py`：23/23 PASS（覆盖 20 项基础用例）；`validate_skill.py`：PASS（0/0，45 文件约 270 KB，正文 117 行 / 7,769 字符，description 371 字符）。
- 用例：01 文生图、02 商业人像、03 电影级人物、04 双参考图替换、05 三人合影、06 保姿势、07 保服装、08 保背景、09 修头身比、10 修面部光、11 去磨皮、12 古装、13 餐饮、14 建筑室内、15 分镜、16 参数兼容、17 旧提示词迁移、18 Edit Model、19 网页按钮识别、20 高清放大与视频。

## 6. 压缩包复验（实际执行）

- 交付包：`tenova-midjourney-v9-director-v1.4.0.zip`（78 个条目，约 344 KB，顶层目录 `tenova-midjourney-v9-director/`，`SKILL.md` 位于根部，`testzip()` 无坏条目）。
- 解压到临时目录（2026-12-30 实跑）：`validate_skill.py` → PASS（0 error / 0 warning，78 文件）；`run_offline_tests.py` → **94/94 PASS**（7 套件）；`validate_parameters.py --help` 正常；复验后已删除临时目录。
- 包内无 `__pycache__`、无 `.git`、无绝对路径、无凭证、无图片与虚构案例数据；V1.0–V1.3 历史交付包保留未动。
- 解压后目录约 0.70 MB，压缩包约 0.34 MB。

## 7. 结论

- 静态离线回归（最新 V1.4）：**94/94 通过**（基础 23 + 人物 30 + Operator 14 + 审美自由 15 + 开源卫生 12）；`validate_skill.py` PASS（0/0）；新增 8f 开源卫生检查与双语 README 21 章节对齐检查通过；V1.3 的 82/82 未回退。
- 浏览器操作验证：**0 项执行**；真实生成与视觉验证：**0 项执行**。不声称任何真实效果、网页可操作性或"少约束更好"的结论已通过。
- 官方依据、社区方法、已知局限分别见 `references/official-sources.md`、`references/creator-methodology.md`、`docs/KNOWN-ISSUES.md`。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
