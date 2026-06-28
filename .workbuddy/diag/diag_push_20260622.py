"""诊断 6/22 推送未到达问题。
查 3 件事：表结构 / 10 个金融任务当前状态 / 今日 runs。
"""
import sqlite3
import os
from datetime import datetime, timezone, timedelta

db = os.path.expanduser(r"~/.workbuddy/workbuddy.db")
beijing = timezone(timedelta(hours=8))
today = datetime.now(beijing).strftime("%Y-%m-%d")
print(f"now (Beijing) = {datetime.now(beijing).isoformat()}")
print(f"db = {db}")
print(f"db exists = {os.path.exists(db)}")
print("=" * 70)

conn = sqlite3.connect(db)
conn.row_factory = sqlite3.Row
cur = conn.cursor()

# 1) 表结构
print("\n=== automations schema ===")
cur.execute("PRAGMA table_info(automations)")
for r in cur.fetchall():
    print(f"  {r['name']:25s} {r['type']}")

print("\n=== automation_runs schema ===")
cur.execute("PRAGMA table_info(automation_runs)")
for r in cur.fetchall():
    print(f"  {r['name']:25s} {r['type']}")

# 2) 10 个金融任务的当前状态
finance_ids = [
    "automation-1781507389879",  # 09:00 次日早盘卖出指令
    "automation-1781414328675",  # 09:00 9:15-9:40 集合竞价监控
    "automation-1781317531749",  # 09:25 每日卖出信号
    "automation-1781613927127",  # 09:25 T+1 校准
    "automation-1781422301419",  # 10:00 v14 政策
    "automation-1781589217685",  # 14:20 T+1 实时
    "automation-1781317531734",  # 14:30 选股信号
    "automation-1781414319592",  # 14:30-15:00 监控
    "automation-1781507389847",  # 14:30 核心标的
    "automation-1781280579243",  # 14:35 超短线 v2.1
]

print(f"\n=== 10 个金融任务当前配置（{today}） ===")
for aid in finance_ids:
    cur.execute(
        "SELECT id, name, status, push_to_wechat, model_id, deleted_at FROM automations WHERE id = ?",
        (aid,),
    )
    row = cur.fetchone()
    if not row:
        print(f"❌ {aid}: 不存在")
        continue
    print(f"\n--- {row['name']} ---")
    print(f"  id            = {row['id']}")
    print(f"  status        = {row['status']}")
    print(f"  push_to_wechat= {row['push_to_wechat']}")
    print(f"  model_id      = {row['model_id']}")
    print(f"  deleted_at    = {row['deleted_at']}")

    # 今日 runs
    cur.execute(
        """SELECT id, started_at, finished_at, status, error
           FROM automation_runs
           WHERE automation_id = ? AND started_at LIKE ?
           ORDER BY started_at DESC""",
        (aid, f"{today}%"),
    )
    runs = cur.fetchall()
    if not runs:
        print(f"  ⚠️ 今日无运行记录")
    else:
        for run in runs:
            err = (run["error"] or "")[:200]
            print(f"  • {run['started_at']}  status={run['status']}  finished={run['finished_at']}")
            if err:
                print(f"    ❌ error: {err}")

# 3) 今日所有 runs 总览（看哪些跑了）
print(f"\n=== 今日所有 runs（按时间排序） ===")
cur.execute(
    """SELECT automation_id, started_at, status, error
       FROM automation_runs
       WHERE started_at LIKE ?
       ORDER BY started_at""",
    (f"{today}%",),
)
all_runs = cur.fetchall()
if not all_runs:
    print("⚠️ 今日 0 条运行记录")
else:
    for r in all_runs:
        err = (r["error"] or "")[:150]
        print(f"  {r['started_at']}  {r['automation_id']:30s}  {r['status']}")
        if err:
            print(f"    ❌ {err}")

conn.close()
print("=" * 70)
print("DONE")
