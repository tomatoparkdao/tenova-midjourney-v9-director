# 工作流：光影修正（换人后 / 合成后的光线融合）

适用：人物与场景光对不上——"脸是平的"、"像贴上去的"、"颜色不对"、"有双影"、"没有轮廓光"。前提：身份与构图已经 OK，**只修光**。

> 若问题发生在人物替换/多人同框：先按 `workflows/face-replacement.md` §6 与 `workflows/multi-character.md` §6 判断是"参考图冲突"还是"纯光影问题"；身份未过时不先修光。

## 1. 先读场景的光（不要先写指令）

按 `templates/photography-analysis.md` 对目标图逐项填：

| 项 | 从图里看什么 | 例 |
|---|---|---|
| 主光方位 | 亮侧在哪、鼻影偏向、眼神光位置 | 左前 45°（相机左侧） |
| 主光高度 | 鼻下影长短、眼窝暗度、额头高光 | 略高于眼平 |
| 光质 | 阴影边缘硬度、高光面积 | 柔光（大窗/柔光箱） |
| 光比 | 暗侧还能看清多少细节 | 约 3:1 中对比 |
| 色温 | 皮肤相对中性色的偏向、环境灯类型 | 3200K 暖钨丝 + 窗光 |
| 反射色 | 暗侧是否有桌面/墙面/霓虹反光 | 木桌暖反光 |
| 轮廓光 | 发丝/肩线有没有亮边 | 右后方弱轮廓光 |

## 2. 诊断分级

| 级别 | 表现 | 处理 |
|---|---|---|
| L1 轻微 | 暗侧略平、高光略弱 | 一句指令；`--raw`；重出 4 张挑选 |
| L2 明显 | 光方向错、脸与颈色温不一致、无双影 | 指令配光五要素 + Select 面颈局部重绘 |
| L3 严重 | 参考图是证件照式平光、大幅逆光/夜景/彩光 | 先做"身份母版"（中性平光）；拆成两轮：先换人保构图，再专门用 Select 重打光；必要时回到原场景重生成带正确光的底图 |

## 3. 修法

### A. 全局补光指令（L1–L2）
在现有替换指令后追加：
```
relight the face to match the scene: key light from camera left at 45 degrees, soft falloff,
gentle fill on the shadow side, warm tungsten color temperature, subtle warm bounce from the table,
natural catchlights consistent with the key. Keep the pose, outfit and background unchanged. --raw
```

### B. Select 局部重绘（L2）
1. 点 **Select** → 涂抹覆盖面部 + 下颌 + 颈部（**必须包含颈部**，否则脸颈色温割裂）。
2. 指令：
```
face lit by soft key light from camera left, shadow on the right side of the face, consistent with the scene; keep the same person and expression, natural skin texture.
```
3. 提交后检查阴影是否延伸回原场景（衣领、墙面上的影子）。

### C. 去双影 / 修边缘（L2–L3）
```
remove any shadow under the chin that does not belong to the scene, keep only the scene's own shadow, blend the jawline into the collar and neck with soft falloff.
```

### D. 逆光 / 夜景 / 霓虹（L3 配方）
- 逆光：`strong backlight from behind, glowing rim light along hair and shoulder line, face in soft open shade with gentle fill, natural flare`.
- 夜景霓虹：`lit by magenta and cyan neon practicals from the right, cool ambient, warm skin highlights consistent with the sign color, wet reflections`.
- 暗场坐姿：`low-key lighting, single soft key from upper left, deep shadows with visible skin texture, faint kicker on the right jaw`.

### E. 均匀光线（去"塑料感"）
- 指令加：`natural skin texture, visible pores, soft skin sheen only on the forehead, nose bridge and cheekbones, matte on the rest`。
- 去掉提示里的 `smooth skin`、`flawless`、`beauty retouch`。

## 4. 验收

- [ ] 阴影方向与场景一致；无第二个光源的影子
- [ ] 脸、颈、手、耳色温一致
- [ ] 暗侧有环境反射色而非死黑
- [ ] 眼神光位置与主光一致
- [ ] 高光只出现在油脂区（额、鼻梁/鼻头、颧骨、下巴、下唇）
- [ ] 发丝/肩线与背景光环境吻合（逆光场景有轮廓光）
- [ ] 100% 放大看皮肤仍有毛孔，不是蜡像

## 5. 成本控制

- SD 先试（Edit 约 1 分钟）→ 光对了再 HD（约 2.3 分钟）或 4K。
- 不要每轮都整图重出：能用 Select 局部就不整图。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
