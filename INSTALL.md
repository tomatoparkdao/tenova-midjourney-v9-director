# 安装说明（INSTALL）

**TENOVA Midjourney V9 Director V1.4.0** · TENOVA 十全邀品策 × OmniAiLab · Developer: Mochiball

本技能遵循 Agent Skills 开放标准（`SKILL.md` + YAML frontmatter），**不需要改任何配置文件、不新增 MCP、不修改其他技能、不需要 API Key、不安装第三方依赖**。技能主体只有中英文文本与两个 Python 标准库脚本。

- 仓库：<https://github.com/tomatoparkdao/tenova-midjourney-v9-director>
- Release 安装包：<https://github.com/tomatoparkdao/tenova-midjourney-v9-director/releases/latest>（下载 `tenova-midjourney-v9-director-v1.4.0.zip`）
- 完整介绍：[README.zh-CN.md](README.zh-CN.md)（中文）／ [README.md](README.md)（English）

---

## 1. 三种安装方式

### 方式 A：`git clone`（推荐，更新只需 `git pull`）

```bash
# Codex（全局技能目录）
git clone https://github.com/tomatoparkdao/tenova-midjourney-v9-director.git \
  ~/.agents/skills/tenova-midjourney-v9-director

# WorkBuddy（用户级技能目录）
git clone https://github.com/tomatoparkdao/tenova-midjourney-v9-director.git \
  ~/.workbuddy/skills/tenova-midjourney-v9-director

# Claude Code
git clone https://github.com/tomatoparkdao/tenova-midjourney-v9-director.git \
  ~/.claude/skills/tenova-midjourney-v9-director
```

Windows PowerShell 对应路径为 `$env:USERPROFILE\.agents\skills\tenova-midjourney-v9-director`（其余同理）。目录名本身就是 kebab-case 的技能 `name`，无需再改名。

### 方式 B：Release ZIP 安装（Windows 11 手动）

在 Release 页面下载 `tenova-midjourney-v9-director-v1.4.0.zip`，解压得到文件夹 `tenova-midjourney-v9-director/`，其根部就是 `SKILL.md`。

```powershell
$src = "$env:USERPROFILE\Downloads\tenova-midjourney-v9-director"   # 解压后的文件夹
$dst = "$env:USERPROFILE\.agents\skills"
New-Item -ItemType Directory -Force -Path $dst | Out-Null
Copy-Item -Recurse -Path $src -Destination "$dst\tenova-midjourney-v9-director"
Test-Path "$dst\tenova-midjourney-v9-director\SKILL.md"   # 应返回 True
```

- 目录里**不要**套两层同名文件夹（`...\tenova-midjourney-v9-director\tenova-midjourney-v9-director\SKILL.md` 是错的）。
- 必须**整目录复制**：`references/`、`workflows/`、`templates/`、`scripts/`、`tests/`、`docs/` 缺一个都会断链。
- 若 Codex 版本只认 `~/.codex/skills`，把 `$dst` 改为 `$env:USERPROFILE\.codex\skills` 即可（两个目录只选一个，避免重复注册）。

### 方式 C：项目级安装（只在该仓库生效，可随 Git 共享）

```powershell
$repo = "D:\my-project"
New-Item -ItemType Directory -Force -Path "$repo\.agents\skills" | Out-Null
Copy-Item -Recurse -Path "$env:USERPROFILE\Downloads\tenova-midjourney-v9-director" -Destination "$repo\.agents\skills\tenova-midjourney-v9-director"
```

WorkBuddy 也支持项目级目录：`<项目>\.workbuddy\skills\tenova-midjourney-v9-director\`。

---

## 2. 开工前检查（避免覆盖已有技能）

```powershell
Test-Path "$env:USERPROFILE\.agents\skills\tenova-midjourney-v9-director"
Test-Path "$env:USERPROFILE\.codex\skills\tenova-midjourney-v9-director"
Test-Path "$env:USERPROFILE\.workbuddy\skills\tenova-midjourney-v9-director"
```

- 全部返回 `False`：可直接安装。
- 任一返回 `True`：**不要覆盖**。先备份旧目录（例如改名为 `...-backup-20261230`），再决定是否替换。

---

## 3. 生效与验证

1. **重开会话**（技能在会话启动时扫描，已开的会话不会热加载）。
2. 在 Codex 输入 `/skills`，应看到 `tenova-midjourney-v9-director`；WorkBuddy 在左侧技能列表或 `$tenova-midjourney-v9-director` 补全中可见；Claude Code 用 `/tenova-midjourney-v9-director`。
3. 正向触发测试：

   > 用 Midjourney V9 给一位演员做跨场景人像：这是她的三视图通卡，出 3 张不同场景、保持同一张脸，先给提示词和参考图方案。

   预期：读取 `SKILL.md` → 按路由进入人物一致性 / Operator 工作流 → 给出创作模式（A/B/C）、可直接粘贴的英文指令、参考图槽位表、风险与网页操作步骤。

4. 负向测试（不应触发本技能）：

   > 帮我把这段 Python 改成异步。

5. 可选：本地校验（需 Python 3.10+，仅标准库，无网络访问）

```powershell
cd "$env:USERPROFILE\.agents\skills\tenova-midjourney-v9-director"
python scripts\validate_skill.py
python tests\run_offline_tests.py
```

预期：`validate_skill.py` 输出 `-- PASS: 0 error(s), 0 warning(s)`；`run_offline_tests.py` 末尾显示全部离线用例 `PASSED`（当前版本为 94 条，见 `tests/regression-report.md`）。

---

## 4. Operator 模式（浏览器自动化）的前置条件

仅当你明确授权智能体在**你自己已登录的 Midjourney 网页**里操作时才需要：

| 条件 | 说明 |
|---|---|
| 宿主工具具备浏览器能力 | WorkBuddy：官方 `browser-use` 插件（DOM 语义优先）；Codex：默认无浏览器工具，自动降级为「人工辅助」 |
| 你已在本机浏览器登录 Midjourney | 技能**不代登录、不读取/不保存 Cookie 与凭据** |
| 填写 `templates/operator-task-brief.md` | 目标、身份源、允许动作、预算（次数 / GPU 分钟）、风险确认 |
| 接受 ToS 风险 | Midjourney 服务条款第 1 条限制自动化工具；Operator 只是本人会话内的低速人在环辅助，**不声称官方许可**，详见 `references/platform-compliance.md` |

不授权、不填任务单时，技能只做「人工辅助」：给提示词、参考方案、语义化网页步骤与验收标准，不碰浏览器。

---

## 5. 更新 / 卸载

- 更新（git 安装）：进入技能目录执行 `git pull` → 重开会话 → 跑一次 `validate_skill.py`。
- 更新（ZIP 安装）：先备份旧目录 → 解压新包覆盖 → 重开会话 → 跑一次 `validate_skill.py`。
- 卸载：删除安装目录即可；本技能不写注册表、不装依赖、不改 `config.toml`、不创建后台服务。

---

## 6. 常见问题排查

| 现象 | 原因 | 解决 |
|---|---|---|
| `/skills` 里没有 | 没重开会话 / 目录放错 / 套了两层文件夹 | 重开会话；核对 `...\skills\tenova-midjourney-v9-director\SKILL.md` 存在；去掉多余的一层 |
| 列出了但从不触发 | 描述没被匹配 / 用了别的语言说法 | 显式 `$tenova-midjourney-v9-director` 或 `/skills` 选择；描述里已含 Midjourney、V9、`--ar`、人物一致性等触发词 |
| 触发了但读不到 references | 只复制了 `SKILL.md` | 必须整目录复制（`references/`、`workflows/` 等都在内） |
| 校验脚本报 `python: command not found` | 未安装 Python 或不在 PATH | 安装 Python 3.10+，或改用 `py -3 scripts\validate_skill.py`；不跑校验不影响技能主功能 |
| 中文乱码 | 编辑器以错误编码打开 | 所有文件为 UTF-8 无 BOM；用 VS Code "Reopen with Encoding → UTF-8" |
| 浏览器操作被验证码/风控拦住 | 平台保护机制 | 立即停止并改回人工辅助；技能不绕过验证码、不批量、不并发 |

---

## 7. 前置条件

- 支持 Agent Skills（`SKILL.md`）的宿主：Codex、WorkBuddy、Claude Code 等。
- 可选：Python 3.10+（仅校验脚本与离线测试需要）。
- 可选：Chrome / Edge 近两年版本（仅 Operator 模式需要）。
- 不需要：Midjourney API Key、任何 MCP、付费插件、第三方服务、本地 GPU。

---

> © 2026 TENOVA 十全邀品策 × OmniAiLab ｜ Developer: Mochiball ｜ <https://tenova.vorvi.cn> ｜ <https://www.omniailab.cn>
