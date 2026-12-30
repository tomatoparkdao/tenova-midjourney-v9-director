# 构图与镜头语言

核验日期：2026-12-30。用途：把"好看/大气/电影感"翻译成景别、机位、焦段、画面结构的具体选择。

## 1. 景别（shot size）

| 景别 | 画面范围 | 叙事作用 | 提示词 |
|---|---|---|---|
| 大远景 EWS | 环境为主，人极小 | 交代地点、尺度、孤独感 | `extreme wide shot, tiny figure in a vast landscape` |
| 远景 WS | 全身 + 大片环境 | 人物与环境关系 | `wide shot, full body in the environment` |
| 全景 FS | 全身入画 | 造型、服装、姿态完整 | `full body shot, head to toe` |
| 中景 MS | 膝/腰以上 | 对话、动作 | `medium shot, from the waist up` |
| 中近景 MCU | 胸以上 | 表情 + 手势 | `medium close-up, chest up` |
| 近景 CU | 肩以上/脸部 | 情绪 | `close-up portrait, face filling the frame` |
| 大特写 ECU | 眼/唇/手/物件局部 | 强调细节与隐喻 | `extreme close-up of an eye, iris detail` |

## 2. 机位与角度

- 高度：低机位仰拍（power, heroic）｜平视（neutral, intimate）｜高机位俯拍（vulnerable, overview）｜顶拍 flat lay（food, product）｜贴地（dramatic foreground）。
- 方向：正面（confrontational）｜3/4 侧（classic, dimensional）｜正侧 profile（graphic）｜背面（mystery）｜过肩 OTS（dialogue, connection）｜POV（immersion）。
- 倾斜：荷兰角 10–20°（unease）；水平线保持水平是"高级商业感"的底线（建筑尤其）。

## 3. 焦段即语言

广角近拍 = 夸张、压迫、临场；标准 35–50mm = 真实、纪实；85–135mm = 亲密、压缩、隔离；长焦 200mm+ = 远观、命运感；微距 = 质感与发现。写法：`35mm environmental portrait`、`135mm telephoto compression`。

## 4. 画面结构

| 手法 | 怎么写 | 适合 |
|---|---|---|
| 三分法 | `subject placed on the left third, looking into negative space on the right` | 通用，留文案位 |
| 中心对称 | `centered symmetrical composition` | 建筑、仪式感、海报 |
| 引导线 | `leading lines of the corridor converging toward the subject` | 纵深、建筑、道路 |
| 框架构图 | `framed through a doorway / window / arch` | 偷窥感、层次 |
| 前景/中景/背景三层 | `soft out-of-focus foreground leaves, subject in midground, hazy city skyline behind` | 电影感、空间深度 |
| 留白 | `large negative space on the upper right for text` | 海报、封面、广告 |
| 重复与节奏 | `rhythm of repeating arches` | 建筑、图案 |
| 遮挡 | `partially hidden behind a glass partition` | 叙事张力 |

## 5. 画幅与平台

| 比例 | 参数 | 典型用途 |
|---|---|---|
| 1:1 | `--ar 1:1` | 头像、产品主图、帖子 |
| 4:5 | `--ar 4:5` | 小红书/Instagram 竖版、信息流 |
| 3:4 | `--ar 3:4` | 人像、封面备选 |
| 2:3 | `--ar 2:3` | 印刷照片、竖版海报 |
| 9:16 | `--ar 9:16` | 短视频封面、竖屏口播背景、故事 |
| 16:9 | `--ar 16:9` | 横屏视频、封面、演示 |
| 2.39:1 | `--ar 239:100`（不能写小数） | 宽银幕电影感；也可用 `--ar 239:100` 近似 |
| 3:2 | `--ar 3:2` | 摄影、网页横幅 |

V9 最大 14:1，HD 最大 4:1；极宽极窄属实验性。竖屏 9:16 在 V9/V8.x 属常规可用范围（约 0.56，在 14:1 上限内）。

## 6. 分镜镜头语言（给 `workflows/film-storyboard.md` 用）

一镜一行，至少写清：镜号｜景别｜机位/角度｜焦段｜画面主体与动作｜光线｜构图要点｜运镜（静/推/拉/摇/移/跟/升降）｜时长感｜字幕/台词位。

- 轴线：对话戏两人分居画面左右，机位不越轴；越轴必须给过渡镜头。
- 180° 规则、30° 规则（相邻镜头角度变化≥30°，避免跳切）。
- 建立镜头（establishing）→ 中景交代关系 → 近景/特写推进情绪 → 插入镜头（insert）给细节。
- 一个场景 3–5 个镜头足够讲清一件事；不要每个镜头都是"大全景+炫技运镜"。

## 7. 构图自检 8 问

1. 主体第一眼能被看到吗（明度/色彩/清晰度三种对比至少占一）？
2. 画面边缘有没有切到关节、切到头顶、切到关键道具？
3. 水平线/垂直线是否该直就直？
4. 前景有没有交代空间层次？
5. 留白位置是否服务于用途（封面要放标题）？
6. 景别是否与情绪匹配（悲伤不一定用特写，孤立可用远景）？
7. 焦段与机位是否互相矛盾（写了 85mm 又写超广角夸张透视）？
8. 视线方向前方有没有留出"视线空间"（lead room）？

## 8. 来源

构图与镜头语言为通用导演知识；画幅参数规则与上限来自官方 Aspect Ratio 与 Version 页（2026-12-30 核验）。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
