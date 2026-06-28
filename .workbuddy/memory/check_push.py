import sqlite3

db = r'C:\Users\WS\.workbuddy\workbuddy.db'
con = sqlite3.connect(db)
con.row_factory = sqlite3.Row

print('=== push_to_wechat=1 的全部任务 ===')
rows = con.execute("""
    SELECT id, name, status, rrule, push_to_wechat, model_id
    FROM automations
    WHERE push_to_wechat = 1
    ORDER BY rrule
""").fetchall()

for r in rows:
    rid = r['id']
    name = r['name'][:40]
    st = r['status']
    rr = (r['rrule'] or '')[:55]
    push = r['push_to_wechat']
    mid = r['model_id'] or '(空)'
    print(f'  {rid:30s} | {st:8s} | push={push} | {rr:55s} | {name}')

print(f'\n共 {len(rows)} 条推送任务')

print('\n=== 状态分布 ===')
for st in ['ACTIVE', 'PAUSED', 'DELETED']:
    c = con.execute("SELECT COUNT(*) FROM automations WHERE push_to_wechat=1 AND status=?", (st,)).fetchone()[0]
    print(f'  {st}: {c}')

print('\n=== model_id 异常检查 ===')
bad = con.execute("""
    SELECT id, name, model_id FROM automations
    WHERE push_to_wechat=1 AND model_id IS NOT NULL
      AND model_id NOT LIKE 'MiniMax-M3%' AND model_id NOT LIKE 'custom-local:%'
""").fetchall()
if not bad:
    print('  ✅ 全部 model_id 正常')
else:
    for r in bad:
        print(f'  ⚠️  {r["id"]} {r["model_id"]} - {r["name"]}')
