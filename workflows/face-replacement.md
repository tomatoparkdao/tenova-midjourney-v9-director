# 工作流：精确人物替换（身份替换 / Identity Replacement）

适用：把图一的人物换成图二的人（换脸、换演员、把某人放进商业图/剧照）。**本工作流即创作模式 B（参考图复现）的标准路径**（V1.3）：图一负责视觉基准（构图/姿势/镜头/服装/场景/光影/画幅），图二/通卡负责身份（人物身份、五官、真实面部结构）；默认只改身份，用户点名项才解锁。

> 模式 B 是"默认高度约束"的合法例外：`--raw` 默认加（保真复现）、`--s` 不写、指令只写改动句 + keep 句 + 必要配光；不写未点名的风格/氛围/镜头修饰。模式 A/C 的"最小约束"口径见 `references/aesthetic-freedom.md`。

平台机制（2026-12-30 核验）：V9 图片编辑由更新后的 V8.2 Edit Model 执行；最多 4 张 Edit 图；**首图定 AR**；不用 `--cref/--cw/--oref/--ow`；`--tile` 不兼容；结果不支持 Remix。

> **V1.2 Operator 接入**：当用户提供"目标视觉图 + 人物通卡/身份照"并授权网页操作时，默认启动本模式。执行顺序：通卡解析（`references/character-card-parsing.md`）→ 攻略 **P07**（`references/character-playbook.md`）→ 参考方案（`templates/reference-image-plan.md`）→ 按 `workflows/operator-session.md` 17 步执行（提交前确认、预算封顶）。只改用户点名的项；其余 22 项保护清单全锁。

## 1. 输入检查

| 输入 | 要求 | 不合格怎么办 |
|---|---|---|
| 图一（底图/场景） | 人物完整、姿势清楚、分辨率高；光线可读；未被裁掉头/肩 | 分辨率太低先换图；人物被遮挡则说明哪些不可控 |
| 图二（身份图） | 单人、正脸或 ≤45°、五官清晰、平光、无遮挡、无重滤镜；年龄与目标一致 | 先做身份母版（`workflows/character-consistency.md` 第 1 步），用母版替换图二 |
| 保留/解锁清单 | 用户点名"必须保留"与"允许修改"的项 | 用户未说 → 默认全部保留（见下表） |

## 2. 默认保护清单（22 项，未点名就全部锁定）

| 组 | 保护项 | 常见误改信号 |
|---|---|---|
| 画幅 | 01 图片尺寸与宽高比；02 原始构图 | 变成方图/新构图；人物位移 |
| 镜头 | 03 镜头焦段与透视关系；19 景深 | 广角感变长焦、背景虚化变了 |
| 人物 | 04 人物姿势；05 头部角度；06 视线方向；07 头身比例；08 人物在画面中的大小 | 姿态被"摆正"、头转向镜头、头变大/变小 |
| 造型 | 09 服装；10 发型；11 妆容；12 配饰；13 道具 | 领型/发型/耳环变；图二的眼镜帽子被带过来 |
| 环境 | 14 场景；15 背景 | 背景被重新想象、物件消失 |
| 光影 | 16 光源方向；17 明暗关系；18 环境反射光；20 色彩分级 | 脸是平光、双影、脸颈色温不一致、肤色偏色 |
| 质感 | 21 材质表现；22 摄影质感 | 皮肤塑料感、布纹变糊、胶片颗粒丢失 |

**解锁规则**：用户要求改发型/服装/其他属性时，只解除对应限制，并在指令里明确写 `the only allowed change is ...`；其余仍写 `keep ...`。不要因为解锁一项就顺便重设计其他项。

## 3. 默认禁止的擅自操作

禁止把下列行为当"优化"：人物年轻化；网红脸美化；面部过度磨皮；头部放大；下颌变形；人物姿态重构；背景重新设计；服装重新设计；摄影光影重新设计。用户没提就不做。

## 4. 标准步骤

1. **读图一**（写指令前）：按 `templates/photography-analysis.md` 记录画幅/景别/机位/焦段感/景深、主光方位与高度、光质、光比、色温、暗侧反光色、眼神光位置、服装/发型在场景里的状态、背景结构。
2. **筛图二**：按 `references/character-consistency.md` §2 摘 3–5 个锚点（只取稳定特征；图二有眼镜/帽子而图一没有 → 明确 "take only the face and hair from image 2"）。
3. **排参考图**：图一排第一张（决定 AR）→ 图二排第二张；需要第二角度时图三只放同人另一角度；第 4 位默认留空。若目标画幅 ≠ 图一，如 `--ar 16:9` 显式写出。
4. **写指令**（只写改动 + 保留 + 配光，见第 5 节）。
5. **SD 先跑**（约 1 GPU 分钟）→ 4 张里按"身份 / 保留项 / 光"三项筛 1 张。
6. **最小修复**：只修坏的那一项（Select 面颈或补一句指令），不重写整段；见第 6 节。
7. **验收**（`templates/character-quality-review.md`）→ 通过后才 HD / 4K 放大（约 2.5 GPU 分钟）→ 放大后再复检身份。
8. **归档**：成图、指令、参考图版本、重试记录写入资产清单；未确认的图不得当母版。

## 5. 指令模板

**商业级完整版（默认用这个）**
```
replace only the person in image 1 with the person from image 2.
Keep everything else from image 1 unchanged: aspect ratio and framing, camera angle, lens and perspective,
exact pose, head angle and gaze, head-to-body ratio, size in frame, outfit, hair, makeup, accessories,
props, background, depth of field and color grade.
Match image 2's identity: [3–5 anchors, e.g. square jawline, side-parted short black hair, thick eyebrows,
straight nose with rounded tip, early thirties]. Do not beautify, do not change age.
Relight the new face to match image 1's scene: key light from camera left at 45 degrees, soft falloff,
warm tungsten practicals, gentle fill on the shadow side, cool ambient bounce on the right jaw.
Keep natural skin texture with visible pores, consistent skin tone across face, neck and hands,
realistic catchlights. Adult head-to-shoulder proportions.
--raw
```

**只解锁发型/服装时（示例）**
```
replace only the person in image 1 with the person from image 2, keeping image 1's pose, framing,
lighting, background and [outfit/props].
The only other allowed change is [the hairstyle / the outfit]: [describe the new hair/outfit precisely].
Keep the new person's exact facial structure and apparent age; do not change head size or gaze.
--raw
```

**局部修复版（第二轮只改坏的地方）**
```
refine only the face and neck: match the shadow direction of image 1, remove the flat front light,
blend the jawline with the collar shadow, keep the identity and everything else identical.
--raw
```

**顺序硬规则**：第一句永远是"replace ... with ..."；第二句永远是 `Keep ... unchanged`（列保留项）；然后身份锚点；最后配光与质感。指令里不要写"整张画面描述"。

## 6. 六类典型问题：原因与专项修法

| 问题 | 主要原因 | 修法（先最小） |
|---|---|---|
| **换脸后面部像贴纸** | 缺环境反射色与阴影过渡；边缘生硬；景深不匹配 | 指令加 `add subtle bounce light from [场景物] on the shadow side; blend the jawline and neck naturally with the scene lighting`；Select 下颌-颈-衣领过渡带；仍不行回母版换一张图二 |
| **脸部与场景曝光不一致** | 图二平光/白背景曝光被带进来 | 明确 `match image 1's exposure and contrast, no flat studio light`；写光比与主光方向；`--raw` |
| **面部光线过于均匀** | 只写"natural light"没写光位；参考图是棚拍平光 | 写配光五要素（主光方位/高度/光质/光比/色温 + 暗侧反光）；Select 面颈重打光 |
| **头部比例过大** | 图二脸占比大；图一为半身/全身但指令没锁比例 | `match the head-to-body ratio and head size of image 1, adult proportions`；确认图一在第一位；Select 头颈区域微调 |
| **五官相似但整体不像本人** | 只看了局部五官；骨相/脸宽/年龄/气质没锚定 | 加 3–5 个高辨识锚点（脸型、下颌、眉眼距、发际线）；换更清晰的同角度图二；必要时第二角度参考；接受需多轮筛选 |
| **面部角度与原图不一致** | 图二角度与图一冲突（图一 3/4、图二正脸），模型强行"摆正" | 指令 `keep image 1's exact head angle and gaze direction`；换与图一同角度的图二；或先用图二做"同角度母版"再生图二 |

通用兜底：以上任一问题，**先检查参考图是否冲突**（删到只剩图一 + 图二），再检查指令是否漏写保 留项，最后才加锚点。

## 7. 可控与不可保证（对用户说清楚）

| 能通过指令明显改善 | 只能尽量、无法保证 |
|---|---|
| 身份总体相似度、年龄感、发型/肤色基调 | 像素级五官复刻、精确骨相测量、"100% 是本人" |
| 保持姿势、构图、画幅、服装、背景、道具 | 极端角度、遮挡、复杂手势下的完全保持 |
| 光线方向、色温、光比、面部与场景融合 | 复杂多光源场景的精确逐灯匹配 |
| 皮肤质感（减少磨皮、保留毛孔） | 参考图本身已糊/已磨皮时的"无中生有" |
| 头身比明显错误的纠正 | 极端透视下的精确比例 |

**模型不保证 = 验收必须人工确认**；不输出"相似度 92%"之类伪精确值。

## 8. 重试上限与升级路径

- 同一失败类型最多修 **2 次**；仍不过 → 换策略（换更清晰的图二/同角度图二/降为单身份图/重建母版）或请用户确认，**不自动继续烧 GPU**。
- 指令越改越长仍无效 → 回退到最短版（replace + keep + relight），问题通常在参考图而不是词。
- 细节见 `workflows/identity-drift-recovery.md`。

## 9. 验收与合规

- 三项一票否决：身份明显不像；要求保留项被改；光影明显不融合（另含五官变形、头身比异常、串脸）。细则见 `templates/character-quality-review.md`。
- 仅处理用户有权使用的图一/图二；真实人物需本人或授权；禁止用于欺骗、色情化、诽谤或误导性代言。见 `references/platform-compliance.md`。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
