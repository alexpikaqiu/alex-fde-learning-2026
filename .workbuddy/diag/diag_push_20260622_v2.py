"""诊断 v2：按实际 schema 字段名重查。"""
import sqlite3
import os
from datetime import datetime, timezone, timedelta

db = os.path.expanduser(r"~/.workbuddy/workbuddy.db")
beijing = timezone(timedelta(hours=8))
today = datetime.now(beijing).strftime("%Y-%m-%d")
print(f"now (Beijing) = {datetime.now(beijing).isoformat()}")
print("=" * 70)

conn = sqlite3.connect(db)
conn.row_factory = sqlite3.Row
cur = conn.cursor()

finance_ids = [
    "automation-1781507389879",
    "automation-1781414328675",
    "automation-1781317531749",
    "automation-1781613927127",
    "automation-1781422301419",
    "automation-1781589217685",
    "automation-1781317531734",
    "automation-1781414319592",
    "automation-1781507389847",
    "automation-1781280579243",
]

# 1) 10 个任务关键字段
print("\n=== 10 个金融任务当前状态（按 id 查全部） ===")
for aid in finance_ids:
    cur.execute(
        "SELECT id, name, status, push_to_wechat, model_id, deleted_at, updated_at FROM automations WHERE id = ?",
        (aid,),
    )
    row = cur.fetchone()
    if not row:
        print(f"❌ {aid}: 不存在")
        continue
    upd = row["updated_at"]
    upd_str = (
        datetime.fromtimestamp(upd / 1000, tz=beijing).isoformat() if upd else "NULL"
    )
    de = row["deleted_at"]
    de_str = (
        datetime.fromtimestamp(de / 1000, tz=beijing).isoformat() if de else "NULL"
    )
    print(
        f"  [{row['status']:7s}] push={row['push_to_wechat']}  "
        f"updated={upd_str}  deleted={de_str}  | {row['name']}"
    )

# 2) 今日所有 runs（runs 表字段名: thread_id/automation_id/status/created_at/...）
print(f"\n=== 今日所有 runs（按时间） ===")
cur.execute(
    """SELECT automation_id, created_at, status, result_success, runs_json
       FROM automation_runs
       WHERE created_at >= ?
       ORDER BY created_at""",
    (int(datetime.now(beijing).replace(hour=0, minute=0, second=0).timestamp() * 1000),),
)
all_runs = cur.fetchall()
print(f"今日 runs 总数 = {len(all_runs)}")
for r in all_runs:
    ts = datetime.fromtimestamp(r["created_at"] / 1000, tz=beijing).strftime("%H:%M:%S")
    print(f"  {ts}  {r['automation_id']:30s}  {r['status']:12s}  success={r['result_success']}")

# 3) 查 ALL automations 中 status=ACTIVE 且 deleted_at IS NULL 的金融相关
print("\n=== 所有 status=ACTIVE 且 deleted_at IS NULL 的任务（看活跃清单） ===")
cur.execute(
    """SELECT id, name, status, push_to_wechat FROM automations
       WHERE deleted_at IS NULL AND status = 'ACTIVE' AND name LIKE '%卖出%' OR
             deleted_at IS NULL AND status = 'ACTIVE' AND name LIKE '%竞价%' OR
             deleted_at IS NULL AND status = 'ACTIVE' AND name LIKE '%选股%' OR
             deleted_at IS NULL AND status = 'ACTIVE' AND name LIKE '%扫描%' OR
             deleted_at IS NULL AND status = 'ACTIVE' AND name LIKE '%策略%' OR
             deleted_at IS NULL AND status = 'ACTIVE' AND name LIKE '%监控%' OR
             deleted_at IS NULL AND status = 'ACTIVE' AND name LIKE '%驱动%' OR
             deleted_at IS NULL AND status = 'ACTIVE' AND name LIKE '%新闻%' OR
             deleted_at IS NULL AND status = 'ACTIVE' AND name LIKE '%校准%'"""
)
# Note: SQLite 字符串 OR 优先级问题，分开查
cur.execute(
    """SELECT id, name, status, push_to_wechat FROM automations
       WHERE deleted_at IS NULL AND status = 'ACTIVE'
       ORDER BY name"""
)
active_all = cur.fetchall()
print(f"当前 ACTIVE 任务总数 = {len(active_all)}")
finance_keywords = ["卖", "竞价", "选股", "扫描", "策略", "监控", "驱动", "新闻", "校准", "v14", "v11", "v9", "v8", "急买", "核心", "复盘", "选股", "再平衡", "T+1", "急买"]
print("\n--- 含金融关键词的 ACTIVE 任务 ---")
for r in active_all:
    if any(k in r["name"] for k in finance_keywords):
        print(f"  [{r['status']:7s}] push={r['push_to_wechat']}  {r['name']}  ({r['id']})")

conn.close()
print("=" * 70)
