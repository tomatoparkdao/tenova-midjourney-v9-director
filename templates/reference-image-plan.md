# 模板：参考图编排单（Reference Image Plan）

用法：每次人物任务开工前填一页；先定"这组图各管什么"，再写指令。完整策略见 `references/reference-image-strategies.md`。**不凑满 4 张；首图定 AR；Edit 流程不用 `--thinking`。** V1.3 口径：模式 A 默认只带 `--ar`，`--raw` 仅在漂移 / 模式 B 复现 / 用户要求时加（`references/aesthetic-freedom.md`）；下表的 `--s` 为漂移时可选项。

## 1. 任务定义

| 字段 | 填写 |
|---|---|
| 任务 / 用例编号 | （如 T05 换装 / S01-02 关键帧） |
| Character ID + 母版版本 | `CHR-___` / `v__`（必须是 approved） |
| 目标画面（景别·机位·动作·情绪） | |
| 场景 / 光线（方向·光质·光比·色温） | |
| 目标画幅 `--ar` | |
| 必须保留（默认：脸、发型、头身比、体型；换人再加图一全部项） | |
| 本次允许改变（只写这一类） | |
| 禁止改变 | |
| 策略（A–J / M1–M3） | |

## 2. 参考图槽位

| 槽位 | 资产 ID / 文件 | 职责（一句话） | 为什么需要它 | 潜在冲突 / 回退 |
|---|---|---|---|---|
| R1（定 AR） | | | | |
| R2 | | | | |
| R3（可空） | | | | |
| R4（可空） | | | | |

## 3. 开关与参数

| 项 | 勾选 / 值 | 说明 |
|---|---|---|
| `--raw` | [ ] 不加（默认）/ [ ] 加 | 仅在漂移、模式 B 复现或用户要求时加；写明理由 |
| `--sref` / `--sw` | | 只锁风格/光色，不锁脸 |
| Moodboard / `--p mID` | | 全系列审美锚点；不要与 `--sv`/`--sw` 混用 |
| `--thinking` | [ ] 不加（Edit 流程） | 仅纯 V9 文生图探索时才考虑 |
| `--ar` | | 与目标一致；不等于 R1 时必须显式写 |
| 分辨率 | SD 先筛 / HD 定稿 | Edit：SD≈1、HD≈2.3 GPU 分钟 |
| 其他 | `--s`（默认不动；漂移时 50–80）、`--no`（≤3 个单词） | 非必要不写 |

## 4. 冲突预案（写下来再开工）

| 可能冲突 | 触发信号 | 预案（先减图还是先改词） |
|---|---|---|
| 身份图抢脸 / 抢服装 | | 先删 R2/R3，只留 R1 |
| 首图 AR 不对 | | 调整首图或加 `--ar` |
| 场景板带人 | | 换空景板 |
| 服装图带脸 | | 换无脸服装图 / 指令 take only the garment |
| 光影不融合 | | 配光五要素 + `--raw`，仍不行转 `workflows/lighting-correction.md` |

## 5. 示例（T05 换装）

| 项 | 内容 |
|---|---|
| 任务 | T05 同人物换装（商务西装） |
| 母版 | `CHR-LM-001_A02_v01`（approved） |
| 目标 | 中景、平视、室内窗光；换深灰羊毛西装 |
| 策略 | D 换装 / M2 |
| R1 | `CHR-LM-001_A02_v01`：脸 + 发型 + 头肩比例（定 AR 4:5） |
| R2 | 无脸服装参考 `W-LM-002`：只取西装版型/颜色/材质 |
| R3 / R4 | 空 |
| 参数 | `--ar 4:5 --raw`，先 SD 筛 |
| 指令要点 | `take only the outfit from image 2; keep face, hair, body proportions from image 1` |
| 冲突预案 | 若 R2 的脸/姿势带过来 → 换无脸服装图，或改为 Select 局部换衣 |

**指令示例**
```
keep the exact identity, face, hairstyle and body proportions of the person from image 1: [anchors].
change only the outfit to a charcoal wool suit jacket with a white crew-neck shirt.
take only the garment design from image 2; ignore any face or pose in image 2.
keep the pose, head angle and framing of image 1; do not change the face or hair.
soft window light from camera left, natural fabric texture and skin texture.
--ar 4:5 --raw
```

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
