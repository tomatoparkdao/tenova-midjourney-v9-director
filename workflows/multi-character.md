# 工作流：多人物同框与身份隔离（2–4 人）

适用：合影、全家福、团队照、双人/三人剧情同框、多人商业海报（T11 双人、T12 三人）。目标：**每个人像各自的母版、左右位置对、服装归属对、光线统一**。

## 1. 平台上限与硬约束

- Edit Model 单次最多 **4 张 Edit 图**（含原图）；3 人以上不可能"一人一图 + 原图"。
- 官方 Pro tip：角色特征/属性互相串时，**先把角色合成到一张 Edit 图（角色拼板）**再生成。
- 首图决定 AR；`--tile` 不兼容；结果不支持 Remix；V9 无 `--oref`，不要用多张旧参考参数。
- 多人物是"隔离"问题，不是"参考图越多越像"：4 张单人照硬塞通常比 1 张合格拼板更爱串脸。

## 2. 身份隔离八条规则（本技能规则）

1. **一个角色一张母版**：每人有唯一 Character ID 与已批准母版，先各自验收，再合体。
2. **能拼板先拼板**：≥3 人、或 2 人特征接近（同龄、同发型、同性别）→ 必须走角色拼板；2 人且特征差异大可直接双人参考。
3. **每人 1–2 个强辨识锚点**：写进指令，逐个点名（`the man on the far left with ...; the woman in the middle with ...`），不要只写"the three people"。
4. **左右顺序写死**：`from left to right: image 1's person, image 2's person, image 3's person`；拼板本身也要标明顺序。
5. **拉开造型差异**：同框角色避免同款同色服装、同发型、同体型；用不同色块/轮廓（深蓝西装 vs 米白针织 vs 黑色皮衣）。
6. **一次只动一个人**：逐人替换时，每轮只替换一位，并明确 `keep the other people unchanged`。
7. **降动作复杂度**：优先站定、正面/微侧、非接触姿势；避免拥抱、搭肩、握手、递物、复杂手势（易融合肢体/串衣）。
8. **统一光与比例**：最后做一次全画面光色统一；前后排透视合理，不出现"左边棚拍、右边户外"。

## 3. 三条路径（按推荐度）

| 路径 | 做法 | 适合 | 风险 / 成本 |
|---|---|---|---|
| **A 角色拼板法（首选）** | 先用 Edit Model 把 N 人放进一张干净拼板（纯背景、并排、标清左右）→ 用拼板当 R1（或 R1 场景 + R2 拼板）生成合影 | 3–4 人；任何人数 ≥3；特征接近的 2 人 | 拼板需一次合格（每张脸都像且够大）；多 1 轮 |
| **B 逐人替换法** | V9 先生成多人底图（只写体型/发型/服装轮廓，不写具体长相）→ 每轮 Edit 只替换一人 | 2–3 人；底图构图/姿势/光已满意 | 每轮 4 张筛选；后替换者可能扰动前面的人；约 2–6 轮 |
| **C 双人直出** | 2 人：R1 场景/姿势板（或双人拼板）+ R2 另一人母版；或 R1 双人拼板 + 文字定场景 | 2 人合影，特征差异大 | 顺序/左右必须在指令写死 |

### 3.1 路径 A：角色拼板法步骤

1. **各自母版验收**（`workflows/character-consistency.md`）：每人一张正脸清晰母版（A02），最好再有一张 3/4（A03）。
2. **做拼板**：Edit Model 上传 N 张母版（≤4）→ 指令：
```
place these people side by side in one image, standing shoulder to shoulder,
facing the camera, neutral expressions, even soft studio lighting, plain light grey background.
Keep each person's own face, hair and identity; do not blend features between them, do not swap clothes.
From left to right: the person from image 1, the person from image 2, the person from image 3.
--ar 3:1 --raw
```
   验收：每张脸像本人 ✓ 顺序对 ✓ 无串脸 ✓ 无多余/缺失人物 ✓ 每张脸清晰够大 ✓ → 将拼板登记为 `A08` 资产（若任一失败，重做拼板，不要带着坏拼板往下走）。
3. **生成合影**：把拼板作为 **R1**（它决定 AR），需要场景/构图时加 **R2 空场景板**（不含人）：
```
a group photo of the three people from image 1 standing in [场景], [景别/机位],
[光：主光方向/光质/色温], wearing [每人服装，按左右顺序写清楚],
keep their identities and left-to-right order exactly; do not blend features between them.
--ar 3:2 --raw
```
4. 若串脸：每人加 1–2 个锚点、拉大服装色差、减少动作；仍串 → 回到路径 B 逐个替换。

### 3.2 路径 B：逐人替换法步骤

1. **V9 生成底图**（不写具体长相，只写体型/发型轮廓/服装；人数、站位、姿势、场景、光定死）：
```
a group photo of three colleagues standing in a bright modern office lobby,
left to right: a tall man in a navy suit, a woman in a cream blazer, a man in a grey sweater,
natural window light, 35mm, eye level, medium wide shot
--ar 3:2 --raw
```
2. 点开底图 → `Add` 加角色 A 的母版 → `replace the man on the far left with the person from image 2, keep the pose, clothing, the other two people and the background unchanged. --raw`（原图自动为 image 1，A 的母版为 image 2）。
3. 挑满足"新人像 + 其余人不变"的一张 → 打开它 → 再 `Add` 角色 B 的母版 → `replace the woman in the middle with the person from image 2, keep everyone else unchanged. --raw`。
4. 角色 C 同上。**每轮只换一个人，只保留全过的那张进入下一轮。**
5. 最后整体统一：`unify the lighting and color temperature across all faces, keep all identities and positions unchanged --raw`。

### 3.3 路径 C：双人直出

- 方案 C1（推荐）：先做双人拼板（`--ar 3:2` 或 `4:5`）→ R1 拼板 + 指令给场景/光/服装 → 一次成型。
- 方案 C2：R1 场景底图（一人或两人）+ R2 目标人物母版 → 只替换指定位置的那个人。另一人必须显式 `keep the person on the right unchanged`。
- 两人特征差异小（双胞胎/同款造型）→ 必须用拼板，并在指令里给每人不同锚点与不同服装色。

## 4. 双人 / 三人测试场景速查

| 用例 | 推荐路径 | 关键指令点 | 参数 |
|---|---|---|---|
| **T11 双人同框** | 双人拼板（首选）或 C2 | 左右顺序 + 每人锚点 + 服装色区分 + 统一光 | `--ar 3:2` 或 `4:5 --raw` |
| **T12 三人同框** | 路径 A 拼板（首选）；或 B 逐人替换 | 拼板先验收；每人 1–2 锚点；避免接触动作 | `--ar 3:2` 或 `16:9 --raw` |

## 5. 参数与成本

| 项 | 建议 |
|---|---|
| 分辨率 | 先 SD 筛（Edit 约 1 分钟/轮），定稿 HD 或 4K 放大 |
| `--raw` | 必加，提升"不要改别人"的服从度 |
| `--ar` | 合影 3:2 / 16:9；竖版双人 4:5；三人竖版 4:5 慎用（易挤） |
| `--s` | 50–120，避免高 stylize 把多张脸"平均化" |
| 轮数预算 | 2 人约 1–3 轮；3 人约 3–6 轮（拼板 1 轮 + 合影 1–2 轮）；4 人只用拼板法 |
| Thinking | 不用（Edit 流程） |

## 6. 多人翻车专项（特征混淆修复）

| 症状 | 原因 | 最小修法 |
|---|---|---|
| 串脸（A 的脸长到 B 头上） | 多人特征互相污染；参考图过多 | 拼板重做（每张脸更大）；指令逐人锚点；一次只换一人；降复杂度 |
| 服装串位（A 穿 B 的衣服） | 服装未按左右写死 | 指令按位置写服装：`the man on the left wears navy, the woman in the middle wears cream`；颜色差异拉大 |
| 人物少一个 / 多一个 | 生成时数量漂移 | 首句写 `exactly three people`；拼板人数写清；底图先锁人数 |
| 左右顺序反了 | 未写 left-to-right / 拼板未标 | 指令加 `from left to right: ...`；拼板阶段就标顺序；仍反则检查拼板本身 |
| 光照不统一（某人像贴上去） | 逐人替换后光色漂移 | 整体统一指令；Select 只改该人的面颈；必要时重做拼板一次性生成 |
| 后排头太大/前排过小 | 透视/站位描述不清 | 写明 `standing in a row at the same depth` 或 `front row seated, back row standing`；避免广角贴脸 |

修不动时按 `workflows/identity-drift-recovery.md` 的升级路径：同类错误 ≤2 次 → 换路径（B→A 或 A→B）→ 请用户确认，不自动继续消耗。

## 7. 质检重点（验收权重同人物专项）

- 每人身份：逐个对照母版打勾（不是只看"整体像"）；一票否决：任一人明显不像 / 串脸。
- 顺序与站位：与要求一致；无多出/缺失人物；服装归属正确。
- 光线统一：所有人主光方向、光比、色温一致；无"棚拍 + 户外"混搭。
- 比例：头身比彼此协调，前后排透视合理；手/肢体无融合。
- 详见 `templates/character-quality-review.md` 多人检查项。

## 8. 合规

合影中每一位真实人物均需本人或授权；公众人物用于代言/商业宣传必须已获授权；不得生成误导性合影或虚假背书。见 `references/platform-compliance.md`。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
