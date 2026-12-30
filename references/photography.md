# 摄影语言手册（给提示词用的"真参数"）

核验日期：2026-12-30（相机/光学为通用摄影知识；平台参数见文末）。目标：把"电影感、8K、大师作品"这类空话替换成有画面后果的具体词。

## 1. 画幅与器材气质

| 画幅 | 观感 | 提示词 |
|---|---|---|
| 全画幅 35mm | 标准、商业通用 | `shot on a full-frame camera` |
| 中画幅（645 / 6×7） | 细腻、压缩感、棚拍高级 | `medium format photography, 80mm lens` |
| 大画幅 4×5 | 极致细节、透视可调、建筑 | `large format 4x5 film photograph` |
| 35mm 胶片 | 颗粒、宽容度、纪实 | `35mm film photograph, Kodak Portra 400, fine grain` |
| 手机/计算摄影 | 锐化、HDR、日常 | `shot on a smartphone, natural HDR`（慎用，易廉价） |
| 电影机（Super 35 / 全画幅电影机） | 宽银幕、浅景深、柔高光 | `cinematic still, anamorphic lens, subtle lens flare` |

## 2. 焦段：写"焦段 + 后果"，不要只写数字

| 焦段 | 视角/透视 | 人像后果 | 常见用途 |
|---|---|---|---|
| 14–24mm | 超广、夸张近大远小 | 不适合近距离人像（鼻大脸变形） | 建筑、室内空间、环境史诗 |
| 28–35mm | 广角纪实、环境人像 | 带环境、有现场感 | 街拍、餐厅空间、旅行 |
| 50mm | 接近人眼 | 自然、亲和 | 日常人像、品牌故事 |
| 85mm | 中长焦、轻压缩 | 最"好看"的商业人像 | 头肩、美妆、产品特写 |
| 100mm 微距 | 1:1 放大 | 细节 | 食材质感、珠宝、材质纹理 |
| 135mm | 强压缩、背景奶油化 | 电影感人像 | 压缩背景、特写 |
| 200mm+ | 强压缩 | 体育、舞台、远摄窃视感 | 叙事偷窥视角 |

写法示例：`85mm lens at f/1.8, compressed background, creamy bokeh`。

## 3. 景深与光圈

| 光圈 | 景深 | 提示词 |
|---|---|---|
| f/1.2–1.8 | 极浅，只眼在焦内 | `shallow depth of field, only the eyes in sharp focus` |
| f/2.8–4 | 浅，主体清楚背景化开 | `subject in sharp focus, softly blurred background` |
| f/5.6–8 | 中等，群体/产品清楚 | `everything from front to back in focus` |
| f/11–16 | 深，建筑/风景 | `deep focus, sharp from foreground to horizon` |

不要同时写 `shallow depth of field` 与 `everything in focus`。

## 4. 快门与运动

`frozen motion, crisp droplets`（1/1000 以上）｜`slight motion blur in the walking crowd`（1/30–1/60）｜`long exposure, silky water, light trails`（数秒）｜`panning shot, background streaked`。

## 5. 感光与颗粒

`clean low-ISO image`｜`fine film grain`｜`high-ISO noise in the shadows, candid documentary feel`。

## 6. 机位与视角（与构图配合）

平视（eye level）｜低机位仰拍（low angle，显气场）｜高机位俯拍（high angle，显脆弱/全局）｜鸟瞰/顶拍（overhead / flat lay，餐饮与产品常用）｜过肩（over-the-shoulder）｜主观视角（POV）｜荷兰角（dutch tilt，不安）｜贴地（ground-level）。

## 7. 色彩与调色词汇

| 意图 | 写法 |
|---|---|
| 干净商业 | `clean color grade, true-to-life color, neutral white balance` |
| 电影青橙 | `teal and orange color grade, warm skin against cool shadows` |
| 胶片复古 | `Kodachrome colors, warm highlights, slightly faded shadows` |
| 低饱和高级 | `muted desaturated palette, soft contrast` |
| 高对比黑白 | `high-contrast black and white, silver gelatin print` |
| 柔和粉彩 | `pastel palette, airy low-contrast` |
| 冷峻科技 | `cool monochrome palette, steel blue and graphite` |

## 8. 材质与真实感（写"物理属性"）

- 皮肤：`natural skin texture, visible pores, fine peach fuzz, subtle blemishes, realistic sheen`（忌 `smooth skin` / `flawless`）。
- 布料：`matte heavyweight cotton twill, visible weave`｜`raw silk with soft sheen`｜`oxblood full-grain leather with patina`｜`brushed wool`.
- 金属：`brushed stainless steel, fine directional grain`｜`polished brass with warm specular highlights`。
- 玻璃/水：`condensation droplets on chilled glass`｜`clear ice with internal fractures`｜`caustic light patterns through water`。
- 食物：`glossy glaze, visible steam, crisp charred edges, moist tender interior, fresh herbs`。
- 木材/石材：`oak with visible grain and matte oil finish`｜`travertine with natural pitting`｜`board-formed concrete with tie holes`。

## 9. 八类商业场景的提示词骨架

| 类型 | 骨架（主体 → 环境/道具 → 光 → 镜头 → 质感 → 氛围） | 要点 |
|---|---|---|
| 商业人像 | 人物+服装+表情 → 背景/环境 → 布光 → 85mm f/2 → 皮肤质感 → 情绪 | 先定光型，再定表情；不要堆"漂亮、精致" |
| 个人 IP 形象 | 人物+职业线索（工具/服装/场景）→ 半身/中景 → 柔和窗光或棚光 → 50mm → 可信质感 → 亲和/专业 | 要"可复用的头像/封面/口播背景"三件套；脸部留一致性 |
| 品牌宣传 | 产品/人物+品牌场景 → 真实使用瞬间 → 电影感光 → 35mm 环境带景 → 材质 → 品牌情绪 | 留出文案负空间 |
| 餐饮摄影 | 菜品+摆盘+道具（蒸汽/餐具/桌面）→ 45° 或 90° 顶拍 → 侧逆光勾边 → 100mm 微距 → 油光/热气/焦边 | 暗调背景 + 侧逆光最出"高级感"；汤/饮品类加蒸汽与冷凝水 |
| 产品摄影 | 产品+场景/纯背景 → 主高光形状 → 50–100mm → 材质 → 反射/倒影 | 高光形状=光源形状；金属写渐变，玻璃写通透与折射 |
| 建筑摄影 | 建筑/空间+天气/时间 → 两点透视、竖线垂直 → 移轴/广角 → 材质与尺度 → 冷暖 | 写 `vertical lines perfectly straight, two-point perspective, tilt-shift lens` |
| 室内空间 | 空间+家具+生活痕迹 → 自然窗光+暖灯混合 → 24mm → 材质 → 安静氛围 | 写"有人居住的痕迹"（书、杯子、织物）避免样板间假 |
| 时尚摄影 | 造型/姿态 → 强造型光或硬光 → 85mm 或广角夸张 → 面料 → 态度 | 强调"姿态动势 + 布料反应" |

## 10. 关于"8K / masterpiece / hyperrealistic"

- 这些词不提供视觉信息，V9 也不会因为它们变好；用**具体光线、焦段、材质、构图**代替。
- 要更写实：`--raw` + 低 `--s` + 具体摄影词。
- 要更有想象力：提高 `--s`、写清创意概念本身，而不是堆 `masterpiece`。

## 11. 来源

摄影与光学为通用导演知识；平台侧参数（`--raw`、`--s`、`--ar`、`--hd`、4K 放大后的分辨率）见 `references/v9-parameters.md` 与 `references/official-sources.md`（2026-12-30 核验）。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
