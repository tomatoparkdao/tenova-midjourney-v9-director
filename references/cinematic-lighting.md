# 电影级光影分析框架

核验日期：2026-12-30（摄影方法论为通用导演知识；平台参数事实见文末来源）。用途：读图、写光、做人物与场景的光线融合。

## 1. 读光只看五件事

| 变量 | 观察点 | 可写进提示词的英文词 |
|---|---|---|
| ① 主光方位（azimuth） | 鼻影偏向哪侧、哪侧脸颊更亮、眼神光在瞳孔几点钟方向 | `key light from camera left` / `from the right at 45 degrees` / `backlit from behind` / `side-lit` |
| ② 主光高度（elevation） | 鼻下阴影长度、眼窝阴影、额头高光位置 | `high overhead key` / `slightly above eye level` / `low upward light` |
| ③ 光质（hard / soft） | 阴影边缘是刀切还是渐变、高光是否油亮 | `hard direct sunlight` / `large softbox` / `window light with soft falloff` / `diffused overcast light` |
| ④ 光比（key : fill） | 暗部还能不能看清纹理；测光差几档 | `high-contrast lighting`（约 4:1 以上）/ `low-contrast soft fill`（约 2:1 以内）/ `deep shadows with gentle fill` |
| ⑤ 色温与色彩 | 皮肤偏黄/偏青、环境是钨丝/日光/阴天/霓虹 | `warm 3200K tungsten practicals` / `cool overcast daylight 6500K` / `teal-and-amber mixed lighting` |

## 2. 经典布光样式速查

| 样式 | 主光位置 | 视觉特征 | 适合 | 提示词写法 |
|---|---|---|---|---|
| Butterfly / Paramount | 正前偏上 30–45° | 鼻下蝴蝶形小阴影，双颊对称，最"美妆" | 美妆、时尚封面、甜品 | `butterfly lighting, key light centered above the face, soft beauty-dish shadow under the nose` |
| Loop | 前侧 30–45°，略高于眼 | 鼻子一侧投射小环状影，自然 | 商业人像、访谈 | `loop lighting from camera left, classic studio portrait` |
| Rembrandt | 侧 45–60°，高于眼 | 暗侧脸颊出现三角形亮区 | 电影感、叙事人像 | `rembrandt lighting, triangular highlight on the shadow-side cheek` |
| Split | 侧 90° | 半脸亮半脸暗，戏剧冲突 | 黑色电影、悬疑 | `split lighting, one side of the face in shadow, hard edge down the nose` |
| Broad / Short | 光源打向"离镜头更宽/更窄"的那侧脸 | 宽光显脸宽、短光显脸窄立体 | 修脸型、角色塑造 | `short lighting, the side of the face turned toward the camera falls into shadow` |
| Backlight / Rim | 主体后方 135–180° | 发丝、肩线亮边，氛围强 | 逆光人像、黄昏、英雄镜头 | `strong backlight from behind, glowing rim light on hair and shoulders, lens flare` |
| Kicker | 后侧 45° 的窄光 | 只勾一条边 | 暗场人物分离 | `a narrow kicker light separates the subject from the dark background` |
| 环境实用光 | 画面内灯具、霓虹、屏幕、烛火、窗 | 有"光源可见"的动机 | 夜戏、餐厅、街景 | `motivated by warm tungsten pendant lamps visible in frame` / `lit by the glow of a neon sign` |

## 3. 光比：数值化写法

| 光比（主:辅） | 光比差（档） | 观感 | 词汇 |
|---|---|---|---|
| 1:1–2:1 | 0–1 | 干净、平、商业 | `soft even lighting, gentle fill` |
| 3:1–4:1 | 1.5–2 | 有立体但不失细节 | `soft directional key with moderate fill` |
| 8:1 | 3 | 电影感、阴影重 | `dramatic low-key lighting, deep shadows, subtle fill` |
| 16:1+ | 4+ | 黑色电影、低调 | `chiaroscuro, high-contrast low-key, only the face lit` |

## 4. 色温坐标（写"冷暖关系"而不是乱写滤镜）

| 光源 | 约略色温 | 提示词 |
|---|---|---|
| 烛光/篝火 | 1800–2000K | `candlelight, warm orange glow` |
| 钨丝灯/家居暖光 | 2700–3200K | `warm tungsten interior light` |
| 黄金时刻 | 3000–4000K（低角度） | `golden hour sunlight, long warm shadows` |
| 蓝调时刻 | 7000–9000K（环境）+ 3200K 实用光 | `blue hour dusk with warm window lights, blue-and-amber contrast` |
| 正午日光 | 5500K | `hard midday sun, short shadows` |
| 阴天/天光 | 6500–7500K | `overcast diffused daylight, cool soft shadowless light` |
| 霓虹/赛博 | 混合 | `magenta and cyan neon practicals reflecting on wet surfaces` |
| 屏幕/手机光 | 冷白 | `face lit by the cold glow of a phone screen in a dark room` |

要点：**冷暖并存**（暖主光 + 冷环境，或冷主光 + 暖实用光）比单一色温更有电影感。写"关系"：`warm key against cool ambient fill`。

## 5. 皮肤光的细节（决定"真不真"）

- 高光：额头、鼻梁、鼻尖、颧骨、下巴、下唇中央；油脂区高光面积小、过渡软。
- 阴影：眼窝、鼻侧、鼻底、下唇下方、下颌缘、颈侧；**阴影里仍要有纹理与微弱反射**，不能死黑。
- 次表面散射：耳缘、鼻翼、指缝在逆光下透红；写 `subsurface scattering in the ears and fingertips`。
- 眼神光：位置与主光方向一致；大小对应光源尺寸（大窗=大面积柔光；小灯=小亮点）。写 `catchlights at ten o'clock` 可暗示主光在左前上。
- 皮肤质感：写 `visible pores, fine vellus hair, natural skin texture, subtle imperfections`；避免 `smooth skin`、`flawless`、`airbrushed`（塑料感来源）。

## 6. 人物替换时的"配光"五步（核心方法）

以**目标场景图（图一）**为准，逐项读出它的光，再把图二人物"放进"这套光里：

1. **定方位**：看图一人物鼻影偏向往哪边 + 亮侧脸颊 + 眼神光方位 → 得出主光在左/右、约几度。
2. **定高度**：看鼻下阴影长度与眼窝暗度 → 主光高于眼平还是平光/低位。
3. **定光比**：比暗侧脸颊与亮侧脸颊的可读细节 → 判断 2:1 还是 4:1/8:1，暗部是否还有反光。
4. **定色温与反射**：看图一肤色相对白平衡的偏向、环境色（墙面/桌面/霓虹/窗）；人物暗侧是否带环境色反光（如木桌暖反光、窗侧冷反光）。
5. **写指令**：在 Edit Model 指令里只写"把图二的人放进图一，并匹配图一光线"，并显式强调不要保留图二的原始光线：

```
replace the person in image 1 with the person from image 2, keep the exact pose,
outfit, framing, background and aspect ratio of image 1; relight the new face to
match image 1: key light from camera left at about 45 degrees, soft falloff,
warm tungsten practical light, gentle fill on the shadow side, natural skin
pores and realistic catchlights, consistent color temperature with the scene
```

反例：`put this face on the model`（没有保留项、没有配光，容易得到平面证件照光贴在场景上）。

## 7. 光影故障诊断表

| 症状 | 根因 | 修法（优先用 Edit Model 指令 / Select 局部） |
|---|---|---|
| 脸是平的、像贴上去 | 新脸沿用了参考图的正面平光 | 指令加配光五要素；`--raw`；必要时先降低参考图对光的影响 |
| 脸亮场景暗（或相反） | 光比/曝光不匹配 | 明确 `match the exposure and contrast of the scene, face falls into shadow on the far side` |
| 两侧有两个方向的影子 | 参考图自带影 + 场景影叠加 | Select 选中面颈重打光；指令 `remove the original shadow under the chin, keep only the scene shadow` |
| 脸偏黄/偏青与脖子脱节 | 只改了脸没统一色温 | 指令写 `unify skin tone and white balance between face, neck and hands`；Reframe/Select 处理颈手 |
| 人物边缘有白边/抠图感 | 换背景或合成边缘未融合 | 用 Select 选边缘带过渡；或用 Reframe/原图重编，避免硬切 |
| 逆光人物没有轮廓光 | 新人物没吃到背光 | 指令加 `rim light along hair and shoulder line matching the backlight` |
| 眼睛没神/眼神光位置错 | 缺高光或方向反了 | `add natural catchlights consistent with the key light direction` |
| 皮肤塑料感 | 参考图磨皮 + 提示词写了 smooth | 指令 `keep natural skin texture, visible pores, no beauty retouching`，去掉 smooth/flawless |

## 8. 常见场景的光线配方（可直接抄进提示词）

| 场景 | 一句话配方 |
|---|---|
| 高端商业人像（棚拍） | `large octabox key at 45 degrees camera left, subtle fill from a reflector on the right, hair light from behind, neutral grey seamless backdrop, soft gradual falloff` |
| 餐饮氛围（暖调） | `warm tungsten pendant lights overhead, soft directional key from the left window, gentle shadows on the table, steam catching backlight` |
| 建筑室内（日景） | `natural daylight through floor-to-ceiling windows, soft fill from bounced light off pale walls, cool ambient mixed with warm interior lamps` |
| 夜景街拍 | `neon and shop-window practicals, wet asphalt reflections, cool ambient with warm face light, shallow depth of field` |
| 冷静科技产品 | `hard directional key from top-left creating a crisp specular highlight, cool white gradient background, subtle rim on the right edge` |
| 古装/东方美学 | `soft north window light, low-contrast, warm paper tones, smoke haze diffusing the backlight, gentle rim on silk` |

## 9. 来源

光影方法论为本技能内置导演知识；平台侧事实（V9 对光线的理解、`--raw`、`--style` 相关参数）见 `references/v9-parameters.md` 与 `references/official-sources.md`（2026-12-30 核验）。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
