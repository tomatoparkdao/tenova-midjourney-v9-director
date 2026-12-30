# 模板：Edit Model 指令句式库

适用：图片详情页 "Describe changes to make..." / Imagine bar（Edit with prompt）/ Discord `--edit`。
规则：只写改动；祈使句；一回合只改一类；保留项用肯定句；建议带 `--raw`。**不要**把整幅画面重写一遍。

## 1. 结构公式

```
[动作动词] + [对象 + 位置/属性] + [目标状态/细节] + keep [必须保留的东西] (+ --raw)
```

## 2. 人物替换

```
replace the person in image 1 with the person from image 2. Keep image 1's exact pose, framing, camera angle, outfit, background and aspect ratio. Match image 1's lighting on the new face. Natural skin texture, realistic catchlights. --raw
```
```
keep the exact pose and gesture; only swap the face to the person in image 2, preserving their jawline, nose and eyebrow shape. --raw
```

## 3. 局部修改（配合 Select）

```
change only the jacket to a dark olive waxed cotton jacket with a corduroy collar, keep the face, pose and background unchanged.
```
```
repaint the selected area: remove the wristwatch, continue the shirt cuff and skin naturally.
```

## 4. 加 / 删物体

```
add a small white ceramic cup of tea on the table to the right of the plate, matching the warm side light and the table perspective.
```
```
remove the plastic bag beside the chair and reconstruct the floor and shadow naturally.
```

## 5. 背景 / 时间 / 天气

```
replace the background with a quiet rainy street at night, wet asphalt reflections, cool blue ambience. Keep the subject and the warm key light direction on the face unchanged; add matching cool rim light.
```
```
make it late afternoon with low golden sunlight coming from the left, long shadows, warmer color temperature, keep the composition. --raw
```

## 6. 服装 / 发型 / 材质

```
replace the outfit with a tailored navy wool double-breasted suit, white shirt, no tie; keep the pose and lighting. --raw
```
```
keep the same hairstyle shape but change the hair color to natural dark brown; keep the face identical.
```
```
change the table surface from glossy marble to matte dark walnut, keep the props and lighting.
```

## 7. 配光 / 修皮肤

```
relight the face to match the scene: key light from camera left at 45 degrees, soft falloff, warm tungsten color temperature, gentle fill on the shadow side, natural skin texture with visible pores, consistent skin tone across face, neck and hands. --raw
```
```
keep natural skin texture, visible pores, subtle imperfections; remove the airbrushed look, no plastic sheen.
```

## 8. 风格化重绘

```
hand drawn pencil sketch of this image --sref 2708276657 --raw
```
```
turn this photo into a muted cinematic film still, teal and amber grade, fine 35mm grain, keep the composition and subject identity --raw
```

## 9. 视角变化

```
show this character from the front, same outfit and lighting. --raw
```
```
let's see this image from behind, keep the environment and light direction consistent. --raw
```

## 10. 扩图（Reframe 搭配）

```
extend the frame to the left, continue the bookshelf and wall naturally, keep the subject on the right third.
```
```
zoom out to show more of the workshop floor and ceiling, keep the subject scale and lighting direction.
```

## 11. 文字修正

```
rewrite the sign text to exactly "OPEN DAILY 10AM", same hand-painted style and placement.
```

## 12. 多图合成（Add）

```
combine image 1 and image 2: place the ceramic vase from image 2 on the table in image 1, matching the light and perspective; keep everything else in image 1 unchanged. --raw
```

## 13. 反面清单（不要这样写）

| 错误写法 | 问题 | 改为 |
|---|---|---|
| `a beautiful woman in a red dress with soft lighting…`（整段画面描述） | 会被当新图重画 | `change the dress to red, keep everything else` |
| `make it better / more cinematic` | 无具体改动 | 指明光、色、构图哪一项 |
| `fix everything` | 一次改太多 | 拆成 3 轮 |
| 不写 keep | 模型自由发挥 | 每条都写 keep … |
| 同时写 `--tile` | 不兼容 | 去掉 |

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
