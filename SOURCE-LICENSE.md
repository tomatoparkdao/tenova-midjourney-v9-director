# 来源、许可与署名（SOURCE-LICENSE / NOTICE）

项目：**TENOVA Midjourney V9 Director**（所属品牌 **TENOVA 十全邀品策**，技术生态 **OmniAiLab**，开发者 **Mochiball**）
版本：1.4.0（2026-12-30）｜仓库：<https://github.com/tomatoparkdao/tenova-midjourney-v9-director>｜官网：<https://tenova.vorvi.cn>

---

## 1. 本项目的许可

- 本仓库的原创内容（技能文本、工作流、模板、脚本、测试与文档）以 **MIT License** 发布，全文见 [`LICENSE`](LICENSE)。
- 版权声明：`Copyright (c) 2026 TENOVA 十全邀品策 × OmniAiLab (developer: Mochiball) — https://tenova.vorvi.cn`
- 署名说明：各文件页脚的 `© 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball` 用于标识内容来源、保留品牌归属，**不构成 MIT 之外的额外使用限制**。
- 脚本（`scripts/*.py`、`tests/run_offline_tests.py`）仅依赖 Python 3.10+ 标准库，无网络访问，不调用任何第三方服务。

## 2. 上游项目与署名保留

| 项 | 内容 |
|---|---|
| 上游项目 | `pbotsaris/midjourney-skill`（Midjourney Skills for Claude，V8.2 基线） |
| 仓库 | <https://github.com/pbotsaris/midjourney-skill> |
| 获取日期 | 2026-12-30 |
| 许可证状态 | 2026-12-30 经 GitHub API 查询 `license` 字段为 `null`，仓库根目录与 `midjourney-prompting/` 下均无 `LICENSE` / `COPYING` 文件，README 未声明开源许可证 |

**处理方式（版权合规依据）：**

1. 上游仓库未附许可证，按默认版权规则作者保留全部权利。因此**本项目不复制、不再分发上游的任何文本或代码**，也不以"上游衍生物"的名义发布。
2. 本项目是基于 Midjourney 官方公开文档（2026-12-30 核验）与自有方法论的**独立重写**，仅沿用"提示词结构、参数说明、参考图分类、编辑/视频工作流"这些事实性主题与组织思路——思想与事实不受版权保护。
3. 交付前对上游 6 个文件与本技能全部文件做过 n-gram 重叠检测（英文 6-gram + 中文 10 字窗口）：重叠率 **0.015%**，且全部为 "motion low high loop"、"style reference code" 这类通用术语组合，无句子级复制。
4. 上游项目名称、作者（pbotsaris）、仓库链接与获取日期作为来源说明与致谢保留在本文件与中英文 README 中；此为**自愿署名**，不表示上游作者对本项目的认可或背书。
5. 上游原始压缩包仅存在于作者本地工作区备份，**不在本仓库、不在 Release 安装包中**。

## 3. Midjourney 官方资料

| 来源 | 说明 |
|---|---|
| Midjourney 文档中心 <https://docs.midjourney.com/hc/en-us/> | 参数、版本、功能、网页操作的唯一事实依据；链接清单与核验日期见 `references/official-sources.md` |
| Midjourney 更新日志 <https://www.midjourney.com/updates> | V9 发布公告（Version 9）、网站改版日志（12/16/26） |
| Terms of Service（生效 2026-05-27）<https://docs.midjourney.com/docs/terms-of-service> | 自动化工具、账号、内容规则 |
| Community Guidelines <https://docs.midjourney.com/docs/community-guidelines> | 未经授权的自动化与第三方应用禁令、SFW、肖像相关 |

- 官方文档内容归 **Midjourney, Inc.** 所有；本项目只引用事实结论与短句，标注来源与核验日期，不大段复制官方文档。
- **本项目是独立开发的第三方 Skill，并非 Midjourney 官方产品，与 Midjourney, Inc. 无任何关联，未获其认可、赞助或背书。** "Midjourney" 为其商标，此处仅作描述性使用（指代所适配的平台与模型）。
- 官方界面与规则可能随时变化；使用前请以实际页面为准（见 `docs/KNOWN-ISSUES.md`）。

## 4. 研究与社区来源

- 官方能力矩阵见 `references/v9-official-capabilities.md`；专业创作者与社区实践的来源、日期、版本与可信度分级见 `references/creator-methodology.md`。
- 社区方法与官方事实在文档中分开标注，未经验证的方案标为"实验性 / 未验证"，不冒充官方功能。

## 5. 本仓库明确不包含

- 不包含 API Key、Cookie、登录凭据、浏览器会话数据、任何 `.env` 或令牌文件；
- 不包含私人人物通卡、未授权公开的人物照片、聊天记录或内部商业资料；
- 不包含本地电脑绝对路径、内部测试资料、缓存文件或临时生成图片；
- 不包含任何第三方付费 API、MCP 插件或需要额外购买的服务。

## 6. 引用建议

对外分享本技能的方法论时，建议保留以下署名行：

> TENOVA Midjourney V9 Director V1.4（TENOVA 十全邀品策 × OmniAiLab，开发者 Mochiball；官方事实核验自 Midjourney 官方文档，2026-12-30；MIT License）。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
