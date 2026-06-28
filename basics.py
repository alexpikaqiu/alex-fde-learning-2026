name = "FDE学员"
print(f"你好，{name}！今天是 D2。")

# 循环：打印 1-5
print("=== 循环演示 ===")
for i in range(1, 6):
    print(f"第 {i} 次")

# 字典：记录学习目标
print("\n=== 字典演示 ===")
goal = {"day": 2, "topic": "Python基础", "lines": 3}
for k, v in goal.items():
    print(f"  {k} = {v}")

# === 今日 5 个任务（list 演示）===
tasks = [
    "FDE D2 基础练习",
    "学习 Git",
    "学习 FastAPI",
    "复习 Python 基础",
    "写学习总结",
]
print("=== 今日 5 个任务 ===")
for i, t in enumerate(tasks, 1):
    print(f"{i}. {t}")

# === 九九乘法表（嵌套循环）===
print("=== 九九乘法表 ===")
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}*{i}={i*j}", end="  ")
    print()

print("\nD2 第 1 课 跑完了。")

