# 工作流：电影分镜 / 概念设计 / 古装人物

适用：短片分镜、广告片分镜、剧情概念图、角色概念、时代/古装题材视觉开发。输出是"一组有镜号、可拍、可生成"的画面。

## 1. 分镜三件套

先定三样，再写任何单镜：

1. **影调基准**：一句话风格（如"南方潮湿夏夜，钨丝暖光对冷月光，低饱和，35mm 胶片颗粒"）。
2. **角色母板**：每个主要角色 1 张标准像（正脸/半身/全身）+ 3–5 个身份锚点 → 后续每镜以它为 Edit 图保一致。
3. **场景基调**：每个场景 1 张空镜/气氛图（光线、色调、材质），固定 `--sref` 或 Moodboard。

系列参数：固定 `--ar`（如 `--ar 239:100` 宽银幕 或 `--ar 16:9`）、固定 `--s`、固定 `--raw` 与否；同一系列不要混风格。

## 2. 分镜表（先表格后排图）

| 镜号 | 景别 | 机位/角度 | 焦段 | 画面内容与动作 | 光线 | 运镜 | 时长感 | 声音/台词 |
|---|---|---|---|---|---|---|---|---|
| 01 | EWS | 高机位 | 24mm | 雨夜老街全景，主角撑伞入画 | 蓝调 + 暖灯 | 缓慢下摇 | 4s | 雨声 |
| 02 | MS | 平视 | 50mm | 主角停步，回头 | 侧逆光 | 静 | 2s | — |
| 03 | CU | 平视 | 85mm | 眼神特写，雨水沿伞沿滴落 | 眼神光清晰 | 微推 | 2s | 台词 |

写完表，每镜转成一条 V9 提示词（见第 4 节模板）。

## 3. 分镜语言（写作要点）

- 建立镜头 → 关系镜头 → 情绪镜头 → 细节插入；不要连续 3 个同景别。
- 相邻镜头遵守 30° 规则与轴线；正反打保持视线方向。
- 每镜只表达一个信息（一个动作、一个情绪或一个细节）。
- 光线要有"场景内的动机"（窗、灯、火、屏幕、月亮），不要凭空的"电影光"。
- 色彩可以有推进：开头冷 → 结尾暖（或反过来），写进各镜提示词。

## 4. 单镜提示词模板

```
cinematic film still, [景别], [机位/角度], [焦段] lens,
[主体 + 动作/情绪],
[服装/道具],
[环境 + 时间/天气],
[光线：主光方向 + 光质 + 光比 + 色温/实用光],
[构图：主体位置 + 前景/留白],
[色调/胶片/颗粒],
--ar 239:100 --s 180
```
示例（镜 02）：
```
cinematic film still, medium shot, eye level, 50mm lens,
a worn-out courier in a wet olive raincoat stops and glances back over his shoulder,
holding a black umbrella, rain streaks lit by a warm street lamp,
backlit rim on the umbrella and hair, cool blue environment, shallow depth of field,
subject on the left third looking into negative space on the right, 35mm film grain, muted teal and amber grade
--ar 239:100 --s 180
```

## 5. 角色一致性（跨镜）

- 先用 V9 生成角色母板（正脸 + 半身 + 全身可选），挑最满意的一张；后续按 `workflows/cinematic-continuity.md` 的十阶段三闸门执行。
- 每一镜：母版作为 R1 + 场景板作为 R2（见 `workflows/character-consistency.md`、`templates/cinematic-prompt-templates.md` 模板 14），**不用上一镜成图当身份源**。
- 服装在多镜中必须同款：把服装写成固定短语（`a worn olive waxed raincoat with a corduroy collar`），每镜复制粘贴，别每镜换说法。
- 系列风格统一：固定 `--sref 码 --sw 120` 或 `--p mID --s 150`。

## 6. 古装 / 时代题材要点

- 形制先于华丽：写清朝代/地域的服装结构（交领右衽、圆领袍、褙子、马面裙、冠帽、发式），不要写"古装"两个字了事。
- 材质写真实织物：`raw silk, hand-woven linen, brocade with subtle gold thread, aged leather`。
- 光走东方美学：`soft north window light, warm paper tones, smoke haze diffusing backlight`，少用硬朗的现代棚光。
- 场景避免现代穿帮：`--no modern objects, plastic, electric wires, glasses`（注意 `--no` 逐词读，别写奇怪组合）。
- 妆发：`natural traditional makeup, hair tied in a low bun with a jade hairpin`。

## 7. 概念设计（非写实）

- 说清"世界规则"：时代/科技水平/材质/气候（如 `weathered retro-futurist fishing village, rusted metal and patched canvas`）。
- 概念图常用 `--ar 16:9 --s 250–400`，允许风格化；但要与后续分镜的影调一致，别概念图一套色、分镜另一套。
- 可加 `--tile x` 做长卷轴式环境延伸（V8.X+；铺砖图不要放大）。

## 8. 交付与自检

- [ ] 分镜表完整（镜号/景别/机位/焦段/内容/光/运镜）
- [ ] 每镜提示词可直接粘贴，参数统一
- [ ] 角色母板与各镜一致性方案写明
- [ ] 影调/色调有整体设计而非每镜随机
- [ ] 标志性镜头（海报帧）单独给 1 张高精度版本（HD/4K）
- [ ] 准备做视频的镜头标注"首帧候选"（见 `workflows/image-to-video.md`）

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
