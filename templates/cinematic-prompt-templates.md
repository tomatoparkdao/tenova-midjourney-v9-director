# 模板库：电影级人物一致性提示词（V9 / Edit Model 英文模板）

用法：
1. 所有模板默认走 **Edit Model**（网页 Attachments → "Edit with prompt"，最多 4 张；Discord 用 `--edit`）。`image 1` / `image 2` 指附件顺序，**第一张定画幅**；目标画幅与首图不同就显式保留 `--ar`。
2. 每个模板按固定六段模块书写，复制时保留段落换行，**把 `[...]` 占位符全部替换**：
   - ① 身份参考指令 → ② 目标画面描述 → ③ 允许修改的内容 → ④ 禁止修改的内容 → ⑤ 摄影及光影要求 → ⑥ V9 兼容参数
3. 只写"改什么 / 留什么"，不要重写整幅画面；不要堆 `masterpiece / 8k / hyperrealistic`；不要出现 `--cref --cw --oref --ow --q --turbo ::` 等失效参数；不要给 Edit 指令加 `--thinking`。
4. **V1.3 定位**：本库 01–18 是**模式 B（参考图复现）/ C（定向）/ 漂移修复**用的保真模板，模板里的⑤摄影光影行、焦段、调色词**按需保留**——模式 A（自由创作）不用这些行，改用 `templates/prompt-templates.md` T0（`references/aesthetic-freedom.md`）。`--raw` 在漂移或保真复现时加；`--ar` 只在需要指定/覆盖画幅时写；不要写 `--s`（Edit Model 无官方说明）。成本：每轮 Edit SD≈1、HD≈2.3 GPU 分钟；4K 放大≈2.5 分钟。
5. 状态：以下模板均通过离线参数校验（见 `tests/character-consistency-cases.json` 等），**未做真实出图实测**。

---

## 01 真人身份参考生成（从真人照片建标准身份母版）
```
keep the exact identity of the person in image 1: [3–5 anchors], same apparent age and facial structure.
generate a clean identity reference portrait of this person, facing the camera straight on, neutral relaxed expression, eyes to the lens, hair away from the face, wearing a plain [neutral top].
allow only a neutral studio setting and even soft lighting.
do not change the face shape, jawline, nose, eye shape, skin tone or apparent age; do not beautify or smooth the skin.
85mm lens, soft frontal key light, plain light grey background, natural skin texture with visible pores, realistic catchlights.
--ar 4:5 --raw
```

## 02 虚构人物一致性（同一虚构角色跨场景）
```
keep the exact identity from image 1: [anchors], same apparent age and face structure.
show this character [shot size and action and emotion] in [scene], wearing [fixed outfit phrase].
allow only the scene, pose and lighting to change.
do not change the face, hairstyle, hairline, body proportions or apparent age; no beautification.
[35mm, 50mm or 85mm] lens, [key light direction, quality, ratio and color temperature], natural skin texture, realistic materials.
--ar [ratio] --raw
```

## 03 人物三视图（Character Turnaround Sheet）
```
use the person from image 1 as the only identity reference: [anchors], same apparent age.
character turnaround sheet: the same person in front view, three-quarter view, side view and back view, standing in a neutral A-pose, full body, same scale and eye line, plain light grey background.
allow only the change of viewing angle; keep the same outfit [fixed outfit phrase], the same hairstyle and the same body proportions in every view.
do not redesign the face, outfit or hairstyle; no extra views, no text labels, no different person.
even studio lighting, 85mm lens, sharp facial detail in the front and three-quarter views, natural skin texture.
--ar 16:9 --raw
```

## 04 多角度人物特写（Four-Panel Close-up Sheet）
```
keep the exact identity of the person from image 1: [anchors], same apparent age.
a four-panel close-up sheet of the same person: front view, 45-degree left view, 45-degree right view and a three-quarter view, neutral expression, eyes toward the camera, plain light grey background.
allow only the viewing angle to change.
do not change the face, jawline, hair, skin tone or apparent age; no text, no labels, no different hairstyle, no beauty retouching.
soft even lighting across all panels, 85mm lens, natural skin texture with visible pores.
--ar 3:2 --raw
```

## 05 人物身份替换（图一场景 + 图二身份）
```
replace only the person in image 1 with the person from image 2.
keep everything from image 1 unchanged: framing and aspect ratio, camera angle and lens, pose, head angle and gaze, head-to-body ratio, size in frame, outfit, hair, makeup, accessories, props, background, depth of field and color grade.
allow only the identity from image 2: [anchors], same apparent age and facial bone structure.
do not beautify, do not change age, do not enlarge the head, do not redesign clothes, background or lighting.
relight the new face to match image 1: [key light direction and quality], [contrast ratio], [color temperature], [bounce or rim light], consistent skin tone across face, neck and hands, natural pores, realistic catchlights.
--raw
```

## 06 精确局部面部编辑（Select 可配合使用）
```
keep the identity and everything else in image 1 identical: [anchors].
edit only [the jawline and neck transition / the shadow side of the face / the skin texture] to [specific correction].
allow only this local change.
do not change the face shape beyond the correction, do not smooth the skin, do not alter the eyes or nose, do not change pose, outfit or background.
match the existing light direction and shadow softness, same color temperature as the scene, natural skin texture with visible pores.
--raw
```

## 07 人物换装
```
keep the exact identity, face, hairstyle and body proportions of the person from image 1: [anchors].
change only the outfit to [new outfit: fabric, cut, color, details], [fit and length].
take only the garment design from image 2 if attached; ignore any face or pose in image 2.
do not change the face, hair, skin tone or body shape; do not carry over accessories from image 2.
[shot size, camera angle and scene], [lighting direction and quality], natural fabric texture and skin texture, [lens].
--ar [ratio] --raw
```

## 08 人物换发型
```
keep the exact identity, face shape and apparent age of the person from image 1: [anchors].
change only the hairstyle to [new hair: length, parting, texture, color], keeping the same hairline and natural volume.
allow only the hair to change.
do not change the facial structure or age; do not add hats, glasses or new accessories; do not alter the eyebrows, eyes, nose or jawline.
[lighting direction and softness], 85mm lens, natural hair strands and skin texture.
--ar 4:5 --raw
```

## 09 人物跨场景
```
keep the exact identity of the person from image 1: [anchors], same apparent age, hair and body proportions.
place the same person in [new scene], [shot size, camera angle, action and emotion], wearing [fixed outfit phrase].
allow only the scene, action and lighting to change.
do not change the face, hairstyle or outfit; do not alter the person's apparent age.
[new scene lighting: key direction, quality, ratio, color temperature and practicals], [lens], [depth of field].
--ar [ratio] --raw
```

## 10 人物跨景别
```
keep the exact identity of the person from image 1: [anchors], same apparent age and body proportions.
change only the shot scale from [current scale] to [new scale: close-up / medium shot / full body], keeping the same pose, head angle, gaze and outfit.
allow only the framing and shot scale to change; keep the head-to-body ratio natural and consistent with image 1.
do not enlarge the head or change the face shape; do not change the pose or outfit.
same lighting direction and color grade as image 1, [lens for the new scale], [depth of field matching the new scale].
--ar [ratio] --raw
```

## 11 人物表情变化
```
keep the exact identity of the person from image 1: [anchors], same face shape and apparent age.
change only the expression to [gentle closed-mouth smile / tense jaw / quiet grief], keeping the head angle and gaze direction.
allow only the expression to change.
do not change the face shape, eyes or nose; do not exaggerate the expression; no beauty retouching, keep natural facial muscles and skin texture.
match image 1's lighting direction, softness and color temperature, [lens].
--ar [ratio] --raw
```

## 12 双人物同框
```
use the two people from image 1's character sheet as the only identity references: [left person anchors]; [right person anchors].
place them side by side in [scene], standing at the same depth, the first person on the left in [outfit A] and the second person on the right in [outfit B], both facing the camera with neutral relaxed poses.
allow only the scene and gentle pose to change; keep each person's own face, hair, body proportions and outfit.
do not blend features between people, do not swap faces or clothes, do not add or remove anyone, no physical contact.
[unified key light direction, quality and color temperature for both], [lens], natural skin texture, consistent scale and perspective.
--ar 3:2 --raw
```

## 13 三人物同框
```
use the three people from image 1's character sheet as the only identity references, from left to right: [person A anchors]; [person B anchors]; [person C anchors].
place all three side by side in [scene], standing shoulder to shoulder at the same depth, facing the camera, wearing [outfit A], [outfit B] and [outfit C] from left to right.
allow only the scene and gentle pose to change; keep each person's identity, hairstyle and outfit.
do not blend or swap features, do not change the left-to-right order, do not add or remove anyone, no overlapping faces or hands.
[unified lighting direction and color temperature], [lens], consistent eye level and head sizes, natural skin texture.
--ar 3:2 --raw
```

## 14 连续电影分镜（系列单镜模板）
```
use the person from image 1 as the only identity reference: [anchors], same apparent age.
cinematic film still, [shot number and shot scale], [camera height and angle], [lens] lens: the same person [action and emotion] in [scene], wearing [fixed outfit phrase for this scene and state].
allow only the shot framing, action and lighting to change per storyboard.
do not change the identity, hairstyle or costume state; do not imitate a different actor; no text overlays.
[shot lighting: key direction, quality, ratio, color temperature, practicals and rim], [color grade and grain], [composition].
--ar [series ratio] --raw
```
系列规则：同一角色每镜 R1 都是母版（A02/A03/A05/A07 按景别选），R2 为本镜场景板；全系列固定 `--ar` 与 `--sref`（或 Moodboard）；尾帧只作光/服化连续性参考，不作身份源。见 `workflows/cinematic-continuity.md`。

## 15 原始光影保持
```
keep the identity, pose, outfit and composition of image 1 exactly.
preserve image 1's original lighting: same key light direction and height, same shadow softness and falloff, same contrast ratio, same color temperature, same bounce light on the shadow side and same catchlights.
allow only [minor face refinement] if needed.
do not relight the scene, do not add a studio look, do not flatten the contrast, do not create a second shadow direction, do not brighten the shadow side, do not shift the grade.
natural skin texture matched to the scene's grain and sharpness.
--raw
```

## 16 人物比例修复
```
keep the exact identity of the person from image 1: [anchors].
fix only the body proportions: match the adult head-to-body ratio of image 1, about [7.5] heads tall, with natural shoulder-to-head width and correct neck length.
allow only the head, neck and shoulder proportion to be corrected.
do not enlarge the head, do not shrink the shoulders, do not change the facial structure, pose, outfit, background or lighting.
match image 1's lens perspective and lighting, natural anatomy and skin texture.
--raw
```

## 17 身份偏移修复
```
refine only the face toward the identity reference in image 2: [anchors], same apparent age.
restore image 2's face shape, jawline width, eye spacing and nose structure.
keep image 1's pose, head angle, framing, outfit, background and lighting; allow only facial identity correction.
do not change the pose, head size, hairstyle or clothes; do not beautify, do not smooth the skin, do not change the apparent age.
match image 1's light direction and color temperature on the face, neck and hands, natural pores and catchlights.
--raw
```

## 18 多人物特征混淆修复
```
use image 1's character sheet as the reference for all people, from left to right: [person A anchors]; [person B anchors]; [person C anchors].
regenerate the group preserving each person's own face and outfit: person A on the left in [outfit A], person B in the middle in [outfit B], person C on the right in [outfit C].
allow only facial and clothing correction for the mixed-up person.
do not blend features between people, do not swap faces, do not swap clothes, do not add or remove anyone; keep everyone's position, pose and the background unchanged.
match the scene's unified lighting and color temperature across all faces, consistent sharpness and natural skin texture.
--ar [ratio] --raw
```

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
