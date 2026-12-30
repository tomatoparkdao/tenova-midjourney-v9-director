# 工作流：商业视觉（人像 / 个人 IP / 品牌 / 餐饮 / 产品 / 时尚 / 海报 / 封面）

适用：所有"要拿去商用/投放"的静物与人物画面。核心差异：**先定用途与版位，再定光与构图，最后才是风格**。

## 1. 通用前置（30 秒）

| 问题 | 决定 |
|---|---|
| 用在哪（信息流 / 海报 / 菜单 / 官网 banner / 头像 / 封面） | `--ar` 与留白位置 |
| 是否放文字/logo | 画面里生成文字（双引号）还是后期排版？后期排版 → 留负空间 |
| 品牌调性 | 色彩、材质、光的软硬 |
| 必须出现/禁止出现 | 主体清单、`--no` |
| 系列还是单张 | 系列 → 固定 sref/风格码/`--p mID`，固定 `--s` |

**默认写实起点**：`--raw`，`--s 50–150`，需要高细节时 `--hd` 或出图后 4K 放大。

## 2. 六类骨架与示例

### A. 商业人像（棚拍/环境）
```
editorial portrait of a woman in her early thirties wearing a tailored charcoal blazer,
calm confident expression, turned three-quarters to the camera,
large octabox key light at 45 degrees camera left, subtle reflector fill, hair light from behind,
neutral warm grey seamless backdrop, 85mm lens f/2, natural skin texture with visible pores
--ar 4:5 --s 100 --raw
```
要点：光型先写；脸朝向（3/4）比"漂亮"有用；皮肤写 pores。

### B. 个人 IP 形象（口播/头像/封面三件套）
```
medium close-up of a friendly [age] Chinese man, short black hair, thin metal glasses,
wearing a dark olive knit polo, sitting in a warm home studio with a bookshelf softly blurred behind,
soft window light from the left, 50mm lens, natural skin texture, approachable expression
--ar 9:16 --s 100 --raw
```
- 同一人做三件套：先用上面生成 1 张满意形象 → 之后的头像/封面/背景图以它为 Edit 图做变体（保身份与服装），只改景别、场景与光。
- 留出上方或侧边放标题。

### C. 品牌宣传 / 广告海报
```
a craft pouring hot espresso into a ceramic cup on a dark walnut counter,
steam catching the backlight, barista's hands in frame, warm pendant lamp glow and cool window ambience,
35mm lens, environmental shot, shallow depth of field, large negative space on the upper left
--ar 3:4 --s 150
```
- 标题区留白：`large negative space at the top for headline`。
- 若画面内要文字：`a small hand-painted sign reading "TENOVA"`（双引号，短词）。

### D. 餐饮摄影
```
overhead shot of a steaming bowl of braised beef noodles on a dark stone table,
glossy broth, tender beef slices, fresh green scallions, chili oil sheen,
side-backlight outlining the steam, chopsticks resting on a ceramic rest, 100mm macro, shallow depth of field,
dark moody background, appetizing warm tones
--ar 4:5 --s 120 --raw
```
要点：**侧逆光**出蒸汽与油光；写"温度/湿润/焦边"（steam, glossy, crisp, juicy）；顶拍给菜单，45° 给社媒；背景深色出高级。

### E. 产品摄影
```
hero product shot of a matte black ceramic mug on a pale limestone plinth,
hard directional key from top-left creating one crisp specular highlight, soft cool gradient background,
50mm lens, subtle contact shadow, fine surface texture, centered composition, negative space above
--ar 1:1 --s 80 --raw
```
- 高光形状 = 光源形状：`long softbox reflection along the bottle`。
- 金属：`brushed steel with fine linear grain`；玻璃：`clear glass with refractions and caustic light`。
- 电商主图 → `--ar 1:1`，纯白/浅灰背景，主体居中占 80%。

### F. 时尚 / 杂志大片
```
fashion editorial, full-body shot of a model in an oversized camel wool coat striding across a concrete plaza,
hard midday sun from the side, crisp shadow on the ground, dutch angle, 35mm lens, bold compact composition,
muted earth palette
--ar 2:3 --s 200
```
要点：造型 + 姿态动势 + 布料反应；硬光 + 冷峻背景；`--s` 可高，允许风格化。

## 3. 系列感（品牌一致性）

1. 先做 1 张"基准图"。
2. 固定：风格码（`--sref 码 --sw 150`）或 Moodboard（`--p mID --s 150`）、`--s`、`--ar`、调色词。
3. 之后只改主体与文案位。
4. 不要每张都用"基准图"作 Inspiration 强权重（`--iw 2+` 会把构图也抄过去），只挂风格。
5. 记录每张提示词与参数，方便复盘与复现（`--seed` 仅做单轮 A/B，不当风格书签）。

## 4. 文字与海报

- V9 文本渲染更强，可排段落，但：短词最稳；中文长句风险高；双引号内精确拼写；`--raw` 或低 `--s` 更贴字。
- 重要海报仍建议"画面生图 + 后期设计软件排版"：提示词留白，文字交给设计软件（可编辑、无错字）。
- 若坚持画面内出字：生成后放大逐字读，发现错字用 Edit Model `rewrite the sign text to exactly "…"` 修。

## 5. 商用验收清单

- [ ] 主体清晰、无多指/畸形/多余物体
- [ ] 画面文字拼写正确（放大读）
- [ ] logo/品牌元素未被篡改或捏造
- [ ] 画幅与版位正确、留白够放文案
- [ ] 色温统一、品牌色不跑
- [ ] 分辨率够（HD 或 4K：16:9 4K 约 5824×3264）
- [ ] 无真人肖像/版权风险（见 `references/platform-compliance.md`）
- [ ] 关键交付物保留提示词与参数记录

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
