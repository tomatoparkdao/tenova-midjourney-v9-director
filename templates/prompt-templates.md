# 模板：提示词（填空即用）

所有模板为**V9 画面描述式提示词**（不是 Edit Model 指令）。`[ ]` 为必填槽位，`( )` 为可选槽位。填完按语义换行，参数放最后一行。V9 上限 4,096 字符。

> **V1.3 用法**：先判模式（`references/aesthetic-freedom.md`）。**模式 A（默认自由创作）从 `T0` 起手，25–60 词、只写 `--ar`**；`T1–T9` 用于**模式 C（用户点名要光/镜头/风格）或系列统一**，其中镜头/光线/调色行**按需选填**，不是默认必写；不要把所有作品套进同一套光色模板。`--raw`/`--s` 是漂移或明确风格意图时的加强项，不是默认。

## T0 自由创作（模式 A 默认，最简）

```
[who + what they are doing + one emotional or narrative intent]
keep [3–5 identity anchors], the same person as image 1, same apparent age and face structure
(optional) [one atmosphere phrase, only if you actually want it]
--ar [W:H]
```
人物任务走 Edit Model 附件（`templates/cinematic-prompt-templates.md` 中的身份句可直接复用）；无人物或不挂参考图时删去第二行。

## T1 通用文生图（模式 C / 需要明确光与镜头时）

```
[subject + action/state]
[outfit / props / materials]
[environment: foreground, midground, background]
(lighting: direction + quality + color temperature)   ← 仅用户点名或场景需要时
(camera: lens + angle + depth of field + composition) ← 仅用户点名或需要稳定透视时
(style / medium / color)                              ← 仅用户点名风格时
--ar [W:H] (--raw) (--s [50–300]) (--no [x, y])
```
默认参数只有 `--ar`；`--raw` 在漂移/复现/用户要求时加，`--s` 默认不动。

## T2 商业人像

```
editorial portrait of [person: age, ethnicity, features], [expression], [wardrobe with fabric],
[pose / head angle], [backdrop or environment],
[key light: e.g. large octabox at 45 degrees camera left], [fill], (hair light / rim light),
[lens: 85mm] f/[aperture], natural skin texture with visible pores, [mood]
--ar 4:5 --s 100 --raw
```

## T3 餐饮

```
[angle: overhead shot / 45-degree shot] of [dish], [key ingredients visible], [vessel],
[side-backlight outlining steam], [table surface + props], [garnish / action detail],
[garnish], [lens: 100mm macro], shallow depth of field, [dark moody / bright airy] background,
appetizing warm tones
--ar 4:5 --s 120 --raw
```

## T4 产品

```
hero product shot of [product] on [surface/plinth], [background],
[key light shape: hard directional key from top-left creating a crisp specular highlight],
[rim/edge light], [lens: 50–100mm], [contact shadow], [material cue],
[composition: centered + negative space], [color palette]
--ar 1:1 --s 80 --raw
```

## T5 建筑 / 室内

```
[kind: exterior / interior] of [building/room], [key design elements + materials],
[time and weather], [light sources: daylight direction + artificial layers], [human touches],
[24mm / tilt-shift], two-point perspective, vertical lines perfectly straight, [depth of field: deep focus],
[color palette]
--ar 3:2 --s 100 --raw
```

## T6 电影分镜单镜

```
cinematic film still, [shot size], [camera angle], [lens] lens,
[character + action + emotion], [wardrobe + props], [location + time/weather],
[lighting with motivated source], [composition: placement + foreground], [color grade / film stock]
--ar 239:100 --s 180
```

## T7 风格化 / 概念

```
[concept in one sentence], [world rules: era / tech / materials / climate],
[key visual motif], [lighting], [lens or illustration medium], [palette],
[intended feeling]
--ar 16:9 --s 300 (--sref [code/URL] --sw 150)
```

## T8 系列主视觉（第 2 张起复用）

```
[new subject] in the same visual world: [fixed style block copied verbatim from the hero image],
[only change the subject, action and one compositional variable]
--ar [fixed] --s [fixed] --sref [code] --sw [fixed]
```
固定块（示例）：`warm tungsten practicals against cool dusk ambient, muted olive and amber palette, 35mm film grain, soft halation`。

## T9 带文字的海报

```
[scene], large negative space at [top/left] for headline,
[sign / board / label] with the text "[SHORT TEXT]" in [typeface style],
[lighting], [lens], [palette]
--ar 3:4 --s 120 --raw
```
文字原则：双引号；1–3 个短词最稳；关键文字交付前放大逐字核对。

## 参数选择小抄

| 目的 | 加 |
|---|---|
| 默认（模式 A） | 只 `--ar`；不写 `--raw`/`--s` |
| 身份漂移、要贴图式保真（模式 B） | `--raw`；仍不稳再 `--s 50–80` |
| 已有氛围/作者性需求（用户点名） | 少写细节多写情绪；`--s 150–300`，不额外压参数 |
| 探索多方案 | `--c 10–30`；Draft（`--draft`，仅网页） |
| 统一风格 | `--sref 码 --sw 120–250` 或 `--p mID` |
| 排除干扰 | `--no text, watermark, extra fingers` |
| 难构图/多约束/复杂文字 | `--thinking`（SD 约 2.5 分钟、HD 约 3.5 分钟） |
| 大图交付 | `--hd` 或出图后 4K 放大 |

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
