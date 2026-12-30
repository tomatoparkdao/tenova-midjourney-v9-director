# 工作流：身份漂移识别与恢复（Identity Drift Recovery）

适用：人物生成/替换后不像本人、越改越偏、头身比或光影不融合、多人串脸。原则：**先诊断模块，再做最小修复；不重写整段提示词；不无差别重生成；不自动消耗 GPU。**

## 1. 重试预算（开始前先定，防烧额度）

| 规则 | 阀值 | 到达后 |
|---|---|---|
| 同类错误最小修复 | 每条错误类型最多 **2 次** | 第 3 次不再修 → 换参考图/换策略 |
| 单张图总修复轮次 | 最多 **3 轮**（每轮只修 1 个主缺陷） | 停止该图，归档为失败案例 |
| 连续同类失败 | 2 次同样症状 | 立即停手，判断是否为参考图冲突或母版问题 |
| 策略切换 | 换参考组合 / 重建母版 / 换生成路径（拼板↔逐人） | 仍失败 → 请用户确认（提供 A/B 方案与 GPU 预算） |
| 自动提交 | **任何情况下都不自动提交** | 每轮由用户手动触发，输出里写明预计 GPU 分钟 |

## 2. 诊断表（先对症状，不猜）

| 症状 | 最可能模块 | 先查什么 | 最小动作 |
|---|---|---|---|
| 不像本人，但五官局部都对 | Identity Lock | 参考图是否清晰、是否被多图稀释 | 回到母版；只留 1 张身份图；加 3–5 个高辨识锚点；`--s` 降到 ≤120 |
| 脸被"平均化"/网红脸 | Identity Lock + 审美层 | `--s` 是否高、是否写了 beauty/smooth 类词 | 加 `--raw`，删美化词，写 `natural skin texture, visible pores`；锚点具体化 |
| 越改越不像（累积漂移） | Identity Lock（链式编辑） | 是否在上一张结果上连续 Edit | 停止链条；以母版重开；同一缺陷最多再修 1 次 |
| 五官相似但整体不像 | Identity Lock | 缺骨相/脸宽/年龄锚点；图二角度与图一冲突 | 补 `face shape / jawline width / apparent age`；换同角度母版 |
| 脸型变了 / 下颌变窄或变宽 | Identity Lock | 参考角度差 >45°；多张身份图冲突 | 删多余参考；保持同角度；指令 `keep image 2's jawline width and face shape` |
| 年龄偏大/偏小 | Identity Lock | 参考图年代、光线；模糊年龄词 | 写 `same apparent age as image 2, early thirties`；换近期图；去掉 young/old 等模糊词 |
| 头大 / 头身比失衡 | Anatomy Lock | 首图是不是特写；指令有没有锁比例 | 全身母版排第一；`match head-to-body ratio of image 1, adult proportions`；只 Select 头颈 |
| 颈肩/手部结构错 | Anatomy Lock | 姿势过复杂、透视过广 | 降动作复杂度；裁掉手；Select 局部；重出而非叠加修复 |
| 姿势/头角度/视线被改 | Composition Lock | 首图不是底图；没写 keep | 底图排第一；首句 `keep exact pose, head angle and gaze` |
| 服装/配饰/发型被换 | Costume Lock | 身份图自带帽子/眼镜/衣服；没写 take only | `take only the face and hair from image 2`；换无配饰母版；`--no glasses` |
| 脸是平光 / 曝光不一致 / 贴纸感 | Lighting Match | 指令是否复述了光位/光比/色温；是否沿用平光母版 | 写配光五要素；`--raw`；Select 面颈过渡带；仍有问题 → `workflows/lighting-correction.md` |
| 肤色/色温与场景脱节 | Lighting Match | 只写 natural light；缺环境反射色 | 写明 `match image 1's color temperature`、暗侧反光色；脸颈手统一 |
| 塑料皮肤/过度磨皮 | 材质 | 参考图带美颜；写了 smooth/flawless | 换掉磨皮参考；`natural skin texture with visible pores, no airbrushing` |
| 多人串脸 / 衣服串位 / 人多人少 | Multi-character Separation | 是否 3 人以上没拼板；是否没写左右顺序 | 按 `workflows/multi-character.md`：先拼板、逐人锚点、一次只换一人 |

## 3. 身份漂移修复阶梯（从低到高，不跳级）

- **L0 回源**：把当前成图与母版并排看；确认身份源是不是母版（不是上一张生成图）。
- **L1 减冲突**：参考图砍到 2 张（R1 母版 + R2 目标/底图）；删掉所有兼任多职的图；别凑满 4 张。
- **L2 加锚点**：只加 2–3 个最独特、可粘贴的锚点（脸型/下颌/眉眼/发型/年龄）；不加长串形容词。
- **L3 降审美**：`--raw`；`--s` 50–120；去掉 beauty / flawless / cinematic glow 等压身份的审美词；必要时降 `--c 0`。
- **L4 重建参考**：母版不合格就重建母版（`workflows/character-consistency.md` §1）；换同角度、同年代、无遮挡的图二。
- **L5 换策略/停下**：换路径（整图 Edit ↔ 拼板 ↔ 逐人替换）；或向用户确认，附 A/B 方案与成本，不自动继续。

**单点修复示例（一轮只改一处）**

| 缺陷 | 追加指令（不要重写整段） |
|---|---|
| 身份偏 | `refine only the face toward image 2: keep the same square jawline, thick straight eyebrows and rounded nose tip; do not change the face shape. --raw` |
| 头偏大 | `refine only the head and neck: slightly reduce head size to match the adult head-to-body ratio of image 1; keep the face identical. --raw` |
| 平光贴脸 | `refine only the face and neck: relight to match image 1's shadow direction, add gentle bounce light from the dark wooden table on the shadow side, unify skin tone across face, neck and hands. --raw` |
| 过于磨皮 | `refine only the skin texture: keep visible pores and fine lines, remove the airbrushed look, keep the face unchanged. --raw` |
| 年龄偏小 | `refine only the face: raise the apparent age to early forties as in image 2, keep the same identity and lighting. --raw` |

> 修复优先用整体指令 + 明确"refine only ..."；只有定位明确的小区域（下颌-颈过渡、单侧阴影）才用 Select。**Select 不要用于连续改脸超过 2 次**。

## 4. 停止条件（任一满足即停）

1. 同一症状修复 2 次仍出现；
2. 修复后出现新的硬性不合格（如新的五官变形）；
3. 累计 3 轮仍无法通过硬性门槛；
4. 用户未授权继续消耗 GPU；
5. 参考图本身不合格（糊、遮挡、重滤镜、角度冲突）且没有合格母版可替换。

**停止时的输出**：① 失败类型与证据（"下颌变窄 + 眼距变宽"）；② 已尝试的 2 次修法；③ 原因判断（参考冲突 / 母版质量 / 模型上限）；④ 两条可选路径（A 换母版重开；B 换参考策略/换路径）及各自成本；⑤ 不建议继续做什么。

## 5. 记录

每次恢复写入资产清单的 `recovery_log`：`attempt, symptom, module, action, result, gpu_estimate, stop_reason`。不输出伪造的相似度分数或百分比，只写可观察证据与结论（通过 / 返工 / 停止）。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
