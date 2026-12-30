# Edit Model 与 V9 图片编辑

核验日期：2026-12-30。来源：Edit Model、Modifying Your Creations、Version、Resolution、GPU Speed、Edit Model 公告要点。

## 1. 它是什么

- 用**自然语言指令**改图；同时取代了 Omni Reference 与 Character Reference：可带最多 **4 张**参考图（"Edit with prompt"）生成新图。
- 版本兼容：V8.X 与 V9；**V9 图片的编辑由 V8.2 Edit Model 执行**（该模型随 V9 更新，跨场景保持人脸/角色更好）。
- 可与 Inspiration images、Style Reference、Moodboards、Personalization、HD 图、`--raw` 搭配。
- 不兼容：`--tile`；Edit Model 产出的结果**不支持 Remix**。

## 2. 两种入口

### A. 改已有图（图片详情页）
1. 在 Create / Organize 点开一张图。
2. 找到 "Describe changes to make..." 指令框，写**只描述改动**的指令（如 `make it nighttime`、`add a red umbrella`、`replace the jacket with a wool coat`）。
3. 可叠加按钮（可与文字指令混用，也可单独用）：
   - **Select**：涂抹或单击选中区域，只重绘选区。
   - **Reframe**：平移 / 缩小 / 改宽高比，可写指令引导新区域内容。
   - **Add**：再加最多 3 张参考图（含原图共 4 张）。
4. 发送后新结果追加在历史时间线，可继续迭代。

### B. 用图生新图 / 组合多图（Imagine bar）
1. Attachments 药丸 → 选图（上传 / 已上传 / 已赞）。
2. 默认就是 "Edit with prompt"；最多 4 张。
3. 在 Imagine bar 写指令 → 发送。
4. **宽高比自动沿用第一张 Edit 图**；要改就在 Image 菜单或加 `--ar`；你的默认 AR 设置不会自动套用。
5. 用 Attachments 时 Live Preview 关闭。

### C. 上传外部图
- 去 Edit 页（`midjourney.com/editor`）上传或选择图片；上传图首次只能用 Edit 指令框与 Animate，做出一次编辑后解锁其余工具。

### D. Discord
- 提示词末尾加 `--edit`，后面接图片 URL（多张用空格分隔）。

## 3. 指令写法（与 V9 生成提示词完全不同）

| 原则 | 做 | 不做 |
|---|---|---|
| 只写改动 | `change the background to a rainy night street` | 重写整幅画面描述 |
| 祈使句 + 具体对象 | `replace the white sneakers with brown leather boots` | `make it better` |
| 一次只改一类 | 先换背景，再改光，再修脸 | 一条指令塞 5 个改动 |
| 保留项用肯定句写 | `keep the same pose and outfit` | 只在心里默认保留 |
| 构图/视角类指令可用 | `let's see this image from behind`、`make this girl into a real character`（官方案例） | — |
| 风格改造结合风格词 | `hand drawn pencil sketch of this image --sref 2708276657`（官方案例）；提示词里也写出风格词帮助"激活" | 只挂 sref 不写风格描述 |
| 提高服从度 | 追加 `--raw` | 依赖高 `--s` 还指望精确改图 |

**多角色提示**：若角色特征串味，官方建议把角色合到一张参考图里再编辑。

## 4. 能力与风险

| 能做 | 容易翻车 | 对策 |
|---|---|---|
| 换时间/天气/背景、加删物体 | 指代不清（"the bag" 有两处） | 指明位置与颜色：`the black handbag on the left chair` |
| 换服装、发型、材质、风格化重绘 | 改动溢出到未要求区域 | 用 Select 限定区域 |
| 多图合成、把 A 图物体放进 B 图 | 身份/特征混淆 | 最多 4 图；必要时先合成角色图；`--raw` |
| 视角变化（正面 / 背面） | 大幅转视角会改人物 | 换角度后重新质检，必要时多轮小步转 |
| 跨场景保持人脸/角色 | 相似度非 100% | 见 `references/character-consistency.md` |
| HD 图编辑保持 HD、SD 保持 SD；Draft 图编辑出 SD | 误以为编辑会自动升清 | 需要高清先出 HD 或编辑后 4K |

## 5. 提示词体系隔离（最重要）

| | V9 生成（文生图 / Inspiration 图） | Edit Model |
|---|---|---|
| 语法 | 名词短语、画面描述 | 祈使动词、修改说明 |
| 例 | `a woman in a camel coat standing on a rainy Berlin street at night, neon reflections on wet asphalt, 50mm lens, shallow depth of field` | `replace the coat with a black wool trench coat, keep the pose and background` |
| 写错体系的症状 | 画面里出现"文字/说明牌"、构图被"指令词"带偏 | 几乎不改图、或整幅被重画 |

## 6. 成本与限制

- V8.2 Edit Model 提示：SD 约 1 分钟、HD 约 2.3 分钟 GPU。
- 结果不支持 Remix；要"改提示词重来"请把提示词复制回 Imagine bar 重新走 Edit。
- 编辑产出不会自动进 Create/Organize 的公开展示；在 Create/Organize 可见的编辑结果以历史时间线追加显示，最终以界面为准。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
