# 工作流：V9 文生图（Text-to-Image）

适用：从零写提示词、优化/改写已有提示词、旧提示词迁移、主题探索。人物任务先按 `references/aesthetic-freedom.md` 判模式；有底图要复现时改走 `workflows/face-replacement.md` 或 `workflows/image-editing.md`。

## 0. 先判创作模式（V1.3，自动判定、输出首行写明）

| 模式 | 触发 | 约束什么 | 默认参数 |
|---|---|---|---|
| **模式 A 自由创作**（默认） | 没有底图，用户没点名具体视觉 | 只锁身份（有人物时）+ 主题/情绪/叙事；其余 13 项交给 V9 | 只 `--ar` |
| **模式 C 定向创作** | 用户点名要场景/动作/服装/文字/风格/情绪等 | 身份 + 点名项；**未点名部分自由** | `--ar`（`--raw` 仅漂移或用户要求） |
| **模式 B 参考图复现** | 用户给了底图要保留 | 见 `workflows/face-replacement.md`（图一负责视觉，身份图负责身份） | `--ar` + `--raw` |

**不要在模式 A 里替 V9 指定镜头/布光/调色/胶片**；用户没提就不写。

## 1. 先问自己（缺的按合理默认，不反复问用户）

1. **身份**：有没有人物身份源？有 → 后续走 Edit Model + 3–5 个身份锚点；没有 → 纯文生图，不假装锁脸。
2. **画幅**：用途决定 `--ar`（社媒 4:5 / 9:16、横图 16:9 / 3:2、方图 1:1）。
3. **点名项**：用户明确要出现的东西（文字放双引号、指定道具/服装/场景/风格）。
4. **必须排除**：只放会破坏画面的具体实物 → `--no`（≤3 个单词；非必要不写）。
5. **意图**：一句话情绪或叙事（"quiet confidence"、"a slow morning"），不是形容词堆。

## 2. 提示词结构（默认最小约束）

**模式 A（25–60 词，模板见 `templates/prompt-templates.md` T0）**
```
[who + what they are doing + one emotional / narrative intent]
(identity line when a character reference exists: keep [3–5 anchors], the same person as image 1)
--ar [W:H]
```
**模式 C（40–90 词）**：在 A 之上，**只加用户点名的项**，每项 1 短句。

- 按语义换行，一段一个意思；Midjourney 把换行当空格，参数仍在最后一行。
- 不写未点名的 `85mm`、`f/1.4`、`three-point lighting`、`teal and orange`、`film grain`；不写 `masterpiece, 8k, hyperrealistic, ultra detailed, award winning`；不把 `cinematic` 当默认前缀。
- 想给方向时给**意图/情境**而不是**齿轮**：`late-afternoon window light`、`a dim garage at night`、`overcast seaside town`。
- 只有这些情况才补视觉细节：① 用户点名；② 系列统一需要固定风格块；③ 上一轮有具体缺陷需要定点修（最小改动，不重写整幅）。
- 精确数量用英文数词（`three bowls of noodles`）；画面里的字放英文双引号；中文提示词交付时英文为主、中文作对照。

## 3. 参数预算（默认只有一个 `--ar`）

| 参数 | 默认 | 何时加 |
|---|---|---|
| `--ar` | **必写** | 交付画幅；`--hd` 时最大 4:1，SD 最大 14:1 |
| `--raw` | **不写** | 出现身份漂移（变美/年轻化/磨皮/不听指令）；模式 B 复现；用户要"忠实/纪实"时 |
| `--s` | **不动（100）** | 漂移时加 `--raw` 后仍不稳 → 降 50–80；用户明确要氛围/作者性时不动或交给 V9 |
| `--no` | 不写 | 只写会毁画面的实物（≤3 个单词，如 `--no glasses`） |
| `--sref` / `--sw` | 不写 | 系列统一或用户给风格码时；`--sw 100–200` 起 |
| `--p` / Moodboard | 不写 | 用户要个人审美倾向 / 整组片子统一方向时 |
| `--thinking` | 不写 | 复杂构图、多主体、海报文字；先报成本（SD ≈2.5 / HD ≈3.5 GPU 分钟） |
| `--draft` | 不写 | 网页端快速探方向（24 张 / 0.5 分钟）；只能放大到 HD |
| `--hd` / 4K / 视频 | 不写 | 定稿或用户明确要求；成本先说明 |

**同时出现 ≥4 个参数先删**；默认配置是"只有一个 `--ar`"。写完自检：这条约束删了，身份/点名要求还成立吗？成立 → 删。

## 4. 变体（只在需要时给）

- 模式 A 默认给 **1 版**，让 V9 发挥；用户要比较或方向不确定时才给 2 版（2 版差异写"意图差异"，不是换一套镜头参数）。
- 需要 A/B 时用：A 贴近用户点名意图；B 更大胆/更简，少写细节多给情绪。

## 5. 旧提示词迁移（V8.2 → V9 / 更早 → V9）

1. 删掉：`--cref --cw --oref --ow --quality --q --turbo --stop --sameseed --uplight --style <tuner code>`、`::` 权重、`--niji` 混用。
2. 删空泛词（`masterpiece / 8k / hyperrealistic / ultra detailed`）与未点名的镜头/布光/调色堆砌——它们既被 V9 削弱，也在锁死审美。保留有信息量的具体描述。
3. 人物参考意图：改写成"Edit Model 附件 + 身份句"（`workflows/face-replacement.md`），不要只给纯文生图提示词。
4. `--q 2` → `--hd` 或 4K 放大；`--q 4` 无等价；`::` 权重 → 自然语言语序 + `--no`；`--oref`/`--cref` → Edit Model 附件；`--turbo` → `--fast`。
5. 字符数：原超 1,024 的提示词 V9 可保留（上限 4,096），但先按最小约束原则删减，不要原样搬。
6. 迁移后跑 `scripts/validate_parameters.py`（含过度约束告警）。

## 6. 步骤

1. 判模式（第 0 节）→ 2. 拆需求（身份 / 画幅 / 点名项 / 排除 / 意图）→ 3. 写最小提示词（第 2 节）→ 4. 只加必要参数（第 3 节）→ 5. 自检：≤4096 字符、无失效参数、无矛盾（如 `shallow DOF` + `everything in focus`）、无未点名的镜头/光/调色 → 6. 输出（首行标模式）→ 7. 告诉用户：Imagine bar 粘贴 → Image 药丸确认 AR/Resolution → 发送。

## 7. 交付自检

- [ ] 首行标了创作模式 A/B/C 与依据
- [ ] 模式 A 用 T0 正文 ≤60 词，没有未点名的镜头/布光/调色/胶片/空泛词
- [ ] 提示词单独代码块，可直接复制；参数在末尾、无标点、`--` 前有空格
- [ ] 参数只有必要的（默认只有 `--ar`）；加了 `--raw` 要写明理由
- [ ] 无 V9 不支持参数；画面文字用双引号
- [ ] 说明 GPU 成本档位（普通 / Thinking / HD）
- [ ] 附 1 条"第一轮看什么"的筛选标准（先看身份是否像，再看画面是否成立，不先看是否符合个人偏好）

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
