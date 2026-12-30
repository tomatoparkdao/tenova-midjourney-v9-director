# 工作流：图像编辑（Edit Model / 局部修改 / 扩图 / 换风格）

适用：改已有图——换背景、加删物体、换服装、改材质、换时间/天气、扩图改比例、一键换风格。**指令写法，不是 V9 生成提示词写法。**

> 改的是人物脸/身份/服装归属，或已出现"越改越不像"时：先读 `workflows/identity-drift-recovery.md`；换人走 `workflows/face-replacement.md`；不要连续链式编辑超过 2 代。

## 1. 选对工具

| 要改什么 | 用什么 | 说明 |
|---|---|---|
| 整图按指令改（换天气/换风格/换装） | 指令框 / Imagine bar（Attachments "Edit with prompt"） | 只写改动，例：`make it nighttime` |
| 只改一块区域 | **Select** + 指令 | 涂抹或单击选区；未点"应用选区"前别提交 |
| 加物体 / 去掉物体 | Select 圈出 + 指令 `add a …` / `remove the …` | 去物后让模型补全背景：`remove the trash can, continue the wall and floor naturally` |
| 扩大画面 / 改比例 / 平移 | **Reframe**（Pan / Zoom Out / 改 AR）+ 可选指令 | 新区域内容用指令引导：`extend the scene to the left, continue the bookshelf` |
| 把别的图里的东西拿进来 | **Add** 参考图 + 指令 | 最多 3 张（含原图 4 张） |
| 一键换风格 | **Change Style**（风格码/情绪板；强度 Low/Mid/Full/Double） | 对应 `--sw`（风格码）或 `--s`（情绪板） |
| 整图换风格但保结构 | Retexture 已不可用（V7 及更早）；改用 Edit Model + 风格词 + `--sref` | 见 `references/edit-model.md` |
| 上传的外部图 | Edit 页（`/editor`）上传 → 先做一次编辑后才解锁其余按钮 | 首次只有指令框和 Animate |

## 2. 指令五原则

1. **只写改动**，不重写整幅画面。
2. **祈使动词 + 具体对象 + 位置**：`replace the white sneakers with brown leather boots, keep the rest unchanged`。
3. **一回合只改一类**：先背景 → 再光 → 再脸 → 再细节。
4. **保留项用肯定句**：`keep the same pose, outfit and framing`。
5. **提高服从**：加 `--raw`；需要风格时把风格词也写进指令。

更多句式见 `templates/editing-instructions.md`。

## 3. 标准循环

1. 点开图片 → 定位 "Describe changes to make..." 指令框。
2. 写一条指令（或 Select 选区 + 指令）→ 发送。
3. 4 张结果中选最接近的 → 在新图上继续下一轮（历史时间线会记录每次动作）。
4. 满意 → 4K 放大（约 2.5 分钟 GPU）；Draft 图的编辑结果固定为 SD。
5. 要"改提示词重来"：Edit 结果不支持 Remix，把文字复制回 Imagine bar 重走 Edit。

## 4. 参数

| 参数 | 在编辑里怎么用 |
|---|---|
| `--raw` | 提升指令服从，推荐 |
| `--ar` | 覆盖自动沿用（否则 = 第一张 Edit 图的比例） |
| `--hd` / `--sd` | 决定编辑输出分辨率（HD 约 2.3 分钟、SD 约 1 分钟）；Draft 图编辑恒为 SD |
| `--sref` / `--p mID` | 换风格时配合风格词"激活" |
| `--tile` | ❌ 不兼容 |
| Remix | ❌ 结果不支持 |

## 5. 三类高频任务模板

**换背景**
```
replace the background with a quiet morning café interior, warm window light, wooden shelves softly blurred. Keep the subject, their pose, clothing and lighting direction unchanged.
```

**加 / 去物体**
```
add a small ceramic vase with dried branches on the right side of the table, matching the warm side light and the table's perspective. Keep everything else unchanged.
```
```
remove the plastic bag on the chair, reconstruct the chair upholstery and floor shadow naturally.
```

**扩图 / 改比例（Reframe）**
```
extend the frame to the left, continue the rainy street and neon reflections, keep the subject on the right third.
```
+ Image 菜单改宽高比或用 `--ar 16:9`。

**换风格**
```
hand-drawn pencil sketch of this image --sref 2708276657 --raw
```
（官方案例句式：`hand drawn pencil sketch of this image --sref …`）

## 6. 常见错误

| 错误 | 后果 | 修正 |
|---|---|---|
| 指令里写"把整张图变成…"再重述所有元素 | 整图被重画，原图细节丢失 | 只写改动 + keep |
| 没选区就要求改小物体 | 改动扩散 | Select 圈定 |
| 换背景后光没改 | 人物光方向与背景冲突 | 追加 `match the new background lighting on the subject` |
| 以为 Edit 结果能 Remix | 找不到 Remix | 复制文字回 Imagine bar |
| 带 `--tile` 编辑 | 不被支持 | 去掉，或改用铺砖工作流重出 |

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
