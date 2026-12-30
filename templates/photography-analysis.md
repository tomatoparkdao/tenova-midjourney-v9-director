# 模板：摄影与光影分析单

用途：读一张图（场景图/参考图/生成结果），产出可直接变成提示词或修复指令的分析结论。

## 1. 光线分析

| 项 | 观察依据 | 结论（填） |
|---|---|---|
| 主光方位 | 亮侧脸颊 / 鼻影倒向 / 眼神光钟点 | 左前 45° / 正前 / 右后逆光… |
| 主光高度 | 鼻下影长度 / 眼窝暗度 / 额头高光 | 高于眼平约 30°… |
| 光质 | 阴影边缘硬度 / 高光面积 | 硬光 / 柔光（大窗、柔光箱） |
| 光比 | 暗侧细节可读度 | 2:1 / 4:1 / 8:1 |
| 主光色温 | 皮肤偏暖/偏冷、白平衡 | 约 3200K / 5600K / 7500K |
| 环境色温 | 背景、阴影、窗户 | 冷蓝 / 中性 / 暖黄 |
| 反射光 | 暗侧与下颌是否带环境色 | 木桌暖反光 / 墙面冷反光 |
| 轮廓光 | 发丝、肩线亮边 | 有（右后）/ 无 |
| 眼神光 | 位置、大小 | 10 点方向小亮点 |
| 特殊 | 雾、烟、光晕、镜头 flare、实用光源可见 | |

## 2. 摄影分析

| 项 | 结论（填） |
|---|---|
| 画幅/比例 | |
| 景别 | EWS / WS / FS / MS / MCU / CU / ECU |
| 机位高度与角度 | 平视 / 低机位 / 高机位 / 顶拍；正面 / 3/4 / 侧 / 背 |
| 焦段感 | 广角 / 标准 / 中长焦 / 长焦；压缩感强弱 |
| 景深 | 极浅 / 浅 / 中 / 深；焦点位置 |
| 透视 | 正常 / 夸张 / 扁平（长焦压缩） |
| 快门感 | 凝固 / 轻微运动模糊 / 长曝光 |
| 颗粒/画质 | 干净 / 细颗粒 / 高 ISO 噪点 / 锐化过度 |
| 调色 | 主色、辅色、对比、饱和度、调色风格 |

## 3. 人物分析（有人物时）

| 项 | 结论 |
|---|---|
| 视觉年龄 / 性别 / 族裔特征 | |
| 脸型、发、眉、眼、鼻、唇、肤色 | |
| 独特锚点（痣、疤、胡须、眼镜、耳饰） | |
| 体型 / 肩颈 | |
| 服装（款式/颜色/材质/层次） | |
| 姿态 / 手势 / 视线方向 | |
| 皮肤质感（毛孔、光泽区、瑕疵） | |

## 4. 一句话合成（写进提示词的"光语句"）

格式：`[key direction + elevation], [quality], [ratio], [color temperature], [practical/bounce], [rim]`

例：`soft key from camera left at 45 degrees slightly above eye level, 3:1 contrast, warm 3200K tungsten practicals, cool blue window ambient on the right, subtle warm bounce from the wooden table, faint rim light on the right shoulder`

## 5. 用途

- 参考图分析 → 填 `templates/reference-analysis.md` 的 B/C 节。
- 换人配光 → 直接把"光语句"改写进 Edit 指令（`workflows/lighting-correction.md`）。
- 生成失败复盘 → 对比"想要的光语句"与"实际成图"，只改差的那一项。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
