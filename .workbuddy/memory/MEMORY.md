# 项目长期记忆 - FDE 学习计划 / Claw 工作区

## 工作区基线
- **平台**：Windows（PowerShell 5.1 + Git Bash 沙箱）
- **Python 路径约定**（重要，不能忘）：
  - venv 在 Windows 上是 `Scripts\python.exe`，**不是** `bin\python.exe`（后者是 Linux/Mac）
  - 当前 venv：`C:\Users\WS\.workbuddy\binaries\python\envs\default\Scripts\python.exe`
  - system prompt 给的 `default/bin/python.exe` 是 Unix 风格，**直接照搬会失败**
  - 安全做法：每次执行前 `Test-Path "$base\Scripts\python.exe"` 探测
- **用户角色**：初学者，正在从零学习 FDE（前沿部署工程师）
- **协作方式**：单条指令 = 一个动作；让用户自己跑命令，我不下场跑；传文本/命令输出，不传截图
  - **06-22 升级**：**简单查找/状态探查类命令，AI 直接用 Glob/Bash 跑**（不再让用户跑 Get-ChildItem / ls / cat / Glob 这类纯只读操作）
  - **例外**：写入/修改/删除类操作 → 仍让用户执行（避免 AI 误操作）

## FDE 学习计划主线
- 用户目标：成为 FDE 工程师（前沿部署工程师 / 客户工程师）
- 完整 8 周 56 天计划已生成：见 `index.html`（**不是** `fde学习计划.html` —— 2026-06-28 Glob 验证修正，沙箱里习惯叫"学习计划"但实际文件叫 index.html，30KB，6/14 20:17 生成）
- **2026-06-28 13:14 教训**：给学习计划"看完回复 A/B/C"是错的（index.html 是静态展示，无内嵌选项）。A/B/C 只用于投资决策类，不用于学习计划类
- **D1 状态：✅ 已验证完成**（2026-06-28 13:13 Glob 验证）
  - 全 9 个文件齐：basics.py / contact.py / contacts.py / contacts_v2.py / contacts_lib.py / main.py / main_v2.py / test_smoke.py / pyproject.toml
  - fde-venv 齐：Scripts\python.exe + fastapi 0.137.1 + uvicorn 0.49.0 + pydantic 2.13.4
  - **memory 旧记录"06-16 缺失"已废**（之前是 06-16 当天还没补完的快照）
  - 教训：之前"D1 100% 完成"是**沙箱误判**（沙箱里看到的文件 ≠ 用户本地 Claw/ 里的文件）
  - 状态确认规则：必须用 `Test-Path` / `Glob` 在**用户本地**验证，不能仅凭沙箱输出
  - **06-22 复发第 3 次**：用户说"修 live_0925_monitor.py" → Glob 后**文件不存在**，连 `screener/` 文件夹都没有 → 6/19 整个 9:25 监控代码的生成只在沙箱里活过
  - **铁律升级**：用户提到任何历史文件 → **AI 必须先用 Glob/ls 验证存在再说话**，不存在立刻报告，不假装在修
- 21:00 每日打卡 automation 已配置
- D2 启动：06-16 进入"补缺失"模式（建 fde-venv → 装包 → 激活 → basics.py → contacts.py）
- **D1 vs D2 文档冲突**：06_Day1 写 fde-learning/.venv，07_Day2 写 Claw/fde-venv —— 以 **D2 文档为准**（用户实际工作流）
- **D2 真实进度（2026-06-28 13:24 修正）**：
  - ✅ D1 全部 9 个产物在本地（basics/contact/contacts/contacts_v2/contacts_lib/main/main_v2/test_smoke + pyproject.toml）
  - ✅ fde-venv 齐（Scripts\python.exe + fastapi 0.137.1 + uvicorn 0.49.0 + pydantic 2.13.4）
  - ✅ D2 第 1 课 basics.py 跑通（**简化版 16 行** — 不含完整版 5 件套+九九乘法表）
  - 🟡 D2 第 1 课完整版**待补**（5 件套全 + 九九乘法表）
  - 🟡 D2 第 2 课 contacts.py **待跑验证**（文件已存在但未跑过 5 个动作）
  - 🟡 D2 第 3 段 Git → GitHub 推送（credential.helper 已配，push 未执行）
  - **教训**：D2 文档 checklist vs 本地实际版本差异 = **basics.py 简化版 ≠ 文档完整版**，用户跑通简化版 ≠ D2 第 1 课真正完成

## 用户偏好（重要）
- **单条指令 = 一个动作**：不要合并步骤，每条命令独立
- 给了完整方案后，等用户**字母回复**（A/B/C/D）才能进入下一档（强化："不要一步到位"）
- 06-16 起明确为："**指引我自己操作完成**"模式：每条命令附**为什么 / 预期 / 验证 / 失败模式**四件套
- 不说"开始"以外的额外展开 — 保持最小动作颗粒度
- 涉及 C 盘/D 盘等个人文件：**警告 + 列路径 + 等确认**，绝对不自动执行删除

## Automation 维护工作流（2026-06-19 沉淀）
- **DB 位置**：`C:\Users\WS\.workbuddy\workbuddy.db`（SQLite）
- **id 格式**：`automation-1781xxx`（**带 `automation-` 前缀**，裸 id 查不到）
- **3 个关键字段**：
  - `model_id`：正常值 `MiniMax-M3` / `custom-local:ep-3xxv473d`，`sonnet` 不存在
  - `push_to_wechat`：默认 `NULL`（不是 0），设 1 才会推手机
  - `status`：`ACTIVE` / `PAUSED` / `DELETED`（deleted_at 非空即软删）
- **修复/批量改字段**：用 Python 直读 SQLite（`automation_update` 工具对 push_to_wechat / model_id 等字段操作不友好）
- **删 automation**：必须用 `automation_update mode=delete` — 严禁 `rm` / `sqlite3 DELETE`（系统红线）
- **改之前必备份**：`shutil.copy2(db, db + '.bak-YYYYMMDD-HHMMSS')`
- **改 rrule 时统一传 `name` + `prompt`**（即使只改 rrule，避免被工具拒绝，2026-06-19 教训）

## rrule 工作日限制规范
- A 股任务（金融/选股）**必须加 `BYDAY=MO,TU,WE,TH,FR`**，周末不触发
- 2 种等价格式（混用工具都认）：
  - 完整：`FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR;BYHOUR=14;BYMINUTE=30`
  - 简化：`WEEKLY:MO,TU,WE,TH,FR:10:00`
- 简单 `FREQ=DAILY` / `DAILY:HH:MM` **不限制工作日**，周末会跑

## 金融分析任务推送清单（2026-06-22 现状 · 8 条推送）
**8 个任务 · 全部 ACTIVE + push_to_wechat=1 + MO,TU,WE,TH,FR 工作日**：

| 时间 | 任务 | id |
|---|---|---|
| 09:00 | 9:15-9:40 集合竞价+早盘监控 v11 | automation-1781414328675 |
| 09:25 | 每日 09:25 卖出信号 | automation-1781317531749 |
| 09:25 | T+1 集合竞价校准（V4.6 形态决策最终档位） | automation-1781613927127 |
| 10:00 | v14 政策+产业新闻爬取+候选池刷新 | automation-1781422301419 |
| 14:20 | T+1 14:00 实时驱动候选推送 | automation-1781589217685 |
| 14:30 | 每日 14:30 选股信号 | automation-1781317531734 |
| 14:30 | 14:30-15:00 实时监控+急买信号 | automation-1781414319592 |
| 14:35 | 每日 14:35 跑超短线扫描 v2.1 | automation-1781280579243 |

**曾经推送但已关 push 的 2 条**（用户后续手动合并）：
- 09:00 次日早盘卖出指令 automation-1781507389879 — push=0
- 14:30 核心标的扫描 automation-1781507389847 — push=0

**未推送的金融任务**（一直不推）：08:00 健康检查 / 08:30 v11 盘前 / 09:35 回调-5% / 13:30 粗筛(4 重复) / 14:00 精筛(3 重复) / 15:30 日终 / 周日/周三/月末/每月 1 日复盘 / 纳指定投+再平衡
