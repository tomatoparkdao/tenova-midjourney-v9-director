# 工作流：图生视频（Image → Video）

适用：把定稿图变成 5 秒视频、做循环动效、做首尾帧过渡、Extend 成长片。平台事实见 `references/video.md`。

## 1. 先判断"这张图适不适合动"

| 检查项 | 合格标准 | 不合格先改图 |
|---|---|---|
| 主体清晰 | 主体完整、边缘干净 | 重出或修边 |
| 运动空间 | 镜头要推/拉时有前中后景；人物有动作余量 | 重新构图，留空间 |
| 文字/logo | 尽量少、尽量大 | 小字必糊，改设计 |
| 首尾帧 | 若做过渡：两帧风格、光线、色调一致 | 用同一系列参数生成两帧 |
| 分辨率 | 首帧越清晰越好（SD 视频也吃细节） | 用 HD 或 4K 图做首帧 |

## 2. 选模式

| 目标 | 做法 | 参数 |
|---|---|---|
| 静物微动（蒸汽、发丝、烛火、水波） | 首帧 + 轻微运动提示 | `--motion low --raw --loop`（要循环时） |
| 镜头运动（推、拉、摇、移、环绕） | 首帧 + 运镜提示；画面要有层次 | `--motion low` 或 `high`（谨慎） |
| 人物动作（回头、微笑、走动） | 首帧 + 明确单一动作 | `--motion low --raw` 优先 |
| 首尾帧过渡（A→B） | 首帧 + End frame B + 过程提示 | `--motion low/high` |
| 循环无缝 | 首帧 = 尾帧 | `--loop` |
| 长片 | 生成后 Extend | Extend Auto / Manual，每次 +4 秒，最多 4 次 = 21 秒 |

## 3. 网页步骤

1. **用 Midjourney 图**：点开图 → Creation actions → **Animate** 面板 → 写提示词（可选）→ 选 Motion（Low/High）→ 需要则设 End frame / Loop / HD → 点 **Animate**。
2. **用自己上传的图**：Image 药丸 → Create 切 **Video** → Size 选 SD/HD → Start frame 选图 → 可选 End frame / Loop / 提示词 → 发送。
3. **延展**：悬停视频或打开视频 → **Extend Auto**（同提示）/ **Extend Manual**（改提示再延）。
4. **下载**：Download for Social（优化 mp4）/ Download Raw Video / Gif（按界面实际为准）。
5. 省成本：Image 药丸/设置里把批量设为 1 或 2（`--bs 1` / `--bs 2`），默认是 4。

## 4. 运动提示词写法（只写运动与变化）

| 类型 | 句式 | 例 |
|---|---|---|
| 镜头 | `camera slowly pushes in / pulls back / pans left / tilts up / orbits around` | `camera slowly pushes in toward the bowl as steam rises` |
| 主体 | 主语 + 一般现在时动作 | `her hair sways gently in the breeze, she blinks and gives a slight smile` |
| 环境 | 物理连续变化 | `rain streaks fall across the neon sign, puddles ripple` |
| 氛围 | 光/烟/尘 | `dust motes drift through the light beam, warm light flickers` |
| 产品 | 微动 + 不形变 | `the liquid swirls slowly inside the glass, condensation glistens` |

规则：1 个主运动 + 1–2 个次运动；不写剪辑、转场、镜头切换、字幕；不写与首帧矛盾的内容（首帧是正面就别写"she turns around"—大角度转身会崩）。

## 5. 成本与风险

| 项 | 数 |
|---|---|
| 批量 4 条 SD | 约 8 GPU 分钟；`--bs 1` 约 2 |
| 批量 4 条 HD | 约 26 GPU 分钟；`--bs 1` 约 7 |
| 每次 Extend | 等同一次首生成 |
| 套餐 | Fast 全档可用；Relax 视频（SD）仅 Pro/Mega；HD 视频仅 Standard/Pro/Mega 且仅 Fast |

先在 `--bs 1` + SD 验证方向，再放大批量或 HD。

## 6. 验收

- [ ] 无面部扭曲、无手指增殖、无文字乱码
- [ ] 运动方向与提示一致，速度自然，无"呼吸式"整体缩放伪影
- [ ] 首尾帧衔接自然（循环视频首尾无跳帧）
- [ ] 分辨率/比例正确（见 `references/video.md` 表）
- [ ] 时长满足叙事（5s 基础；Extend 每次 +4s）

## 7. 常见失败

| 症状 | 原因 | 改法 |
|---|---|---|
| 脸变形 | motion high 或大角度动作 | `--motion low --raw`，动作写小 |
| 文字/logo 糊 | 首帧小字 + 运动 | 换大 logo 版本；或做静态定版镜头 |
| 几乎不动 | low + 静物提示 | 写明镜头运动，或 `high` |
| 整体像果冻 | 高运动 + 复杂纹理 | 降低运动，简化画面 |
| 延展跳变 | 第二次提示不一致 | Extend Manual 复制同一段运动描述 |

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
