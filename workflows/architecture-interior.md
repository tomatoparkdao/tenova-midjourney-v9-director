# 工作流：建筑与室内空间摄影

适用：建筑外观、室内空间、餐饮空间、商业空间、展陈、地产/酒店物料。核心：**几何正确、光线可信、材质真实、有人味**。

## 1. 三条铁律

1. **竖线要直**：`vertical lines perfectly straight, two-point perspective, tilt-shift lens`；不要写会引入夸张畸变的超广角近距离仰拍（除非要张力）。
2. **光要有来源**：每一处亮都应有窗、灯、天光或反射；写"混合光关系"（窗外日光 + 室内暖灯）。
3. **空间要有尺度与人味**：家具、灯具、织物、书、杯子、植物；避免样板间塑料感。

## 2. 五类配方

### A. 建筑外观（日光/蓝调）
```
modern timber-and-concrete pavilion by a lake, two-point perspective, vertical lines perfectly straight,
tilt-shift lens, late afternoon warm sunlight raking across the facade, long soft shadows,
reflection in still water, clear sky with faint clouds, 24mm lens, f/8, everything in sharp focus
--ar 3:2 --s 100 --raw
```
蓝调版：`blue hour, warm interior lights glowing through floor-to-ceiling glass, deep cobalt sky, tripod long exposure, crisp architectural detail`。

### B. 室内空间（日景）
```
sunlit living room with floor-to-ceiling windows, natural daylight flooding in, soft bounce off pale plaster walls,
warm oak floor, linen sofa, a ceramic vase with branches, sheer curtain diffusing light,
24mm lens, eye-level, vertical lines straight, calm quiet atmosphere, interior photography
--ar 4:3 --s 100 --raw
```
要点：写窗的位置与光的方向（`sunlight from the left casting soft window-frame shadows on the floor`）。

### C. 餐饮 / 商业空间（氛围）
```
warm restaurant interior at dusk, walnut tables, brass pendant lamps glowing at 2700K, arched alcoves,
terracotta wall, green velvet banquette, cool blue window light mixing with warm practicals,
shot from a low corner, 24mm lens, vertical lines straight, lived-in details, moody inviting atmosphere
--ar 3:2 --s 140
```

### D. 材质与细部（节点/特写）
```
close-up detail of a fluted oak panel meeting a brushed brass trim, raking sunlight revealing wood grain,
fine dust in the light beam, 100mm macro lens, shallow depth of field, warm neutral palette
--ar 1:1 --s 80 --raw
```

### E. 概念/方案图（未建成项目）
- 明确写"未建成"的表达方式：`architectural visualization, photoreal render` 或反向要"实拍感"：`photographed architecture, natural imperfections`。
- 方案概念可用图示语言：`axonometric diagram, clean linework, muted color blocks`（V9 支持简单图示，但标注文字仍要验收）。

## 3. 材质词库（写具体，不写"高级"）

| 材质 | 写法 |
|---|---|
| 混凝土 | `board-formed concrete with tie holes and subtle tonal variation` / `fair-faced concrete` |
| 石材 | `travertine with natural pitting and honed finish` / `terrazzo with fine aggregate` |
| 木材 | `white oak with visible grain, matte oil finish` / `walnut veneer, warm brown` |
| 金属 | `brushed brass, warm specular highlights` / `blackened steel, matte` |
| 玻璃 | `low-iron glass with faint green edge` / `fluted glass diffusing the light` |
| 织物 | `bouclé upholstery` / `heavy linen curtain` / `hand-knotted wool rug` |
| 涂料/墙面 | `lime wash wall with cloudy texture` / `warm off-white plaster` |

## 4. 参数与成本

| 项 | 建议 |
|---|---|
| `--ar` | 建筑 3:2 / 16:9；室内 4:3 / 3:2；竖版海报 2:3 或 9:16 |
| `--s` | 60–150（写实可控）；概念氛围可 200+ |
| `--raw` | 建议开；几何与材质更贴提示词 |
| `--hd` / 4K | 交付级大图用 HD 或 4K（3:2 4K 约 5824×3264 级别；实际尺寸见 Upscalers 表） |
| 编辑 | 线条歪/多加家具/改材质 → Reframe 或 Select 局部修；不要整图重 roll |

## 5. 验收清单

- [ ] 竖线直、水平线平（无意外倾斜）
- [ ] 透视合理：近大远小、层高与家具比例正常（门高约 2.0–2.4m，椅座约 0.45m）
- [ ] 光源可解释；窗与灯的方向一致
- [ ] 材质连续、无"融化"家具腿、无重复纹理错位
- [ ] 无多余楼梯/门洞/悬浮物
- [ ] 有人味但不杂乱；版位留白够

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
