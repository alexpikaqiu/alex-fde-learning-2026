# main_v2.py — 用 Contact 类重写主程序
from contact import Contact

if __name__ == "__main__":
    # 不用 dict 了，改用 Contact(...)
    c1 = Contact("张三", "13800138000", "北京")
    c2 = Contact("李四", "13900139000", "上海")
    c3 = Contact("王五", "13700137000", "上海")

    contacts = [c1, c2, c3]

    print("=== 通讯录 ===")
    for c in contacts:
        print(f"  {c}")          # ← 触发了 __str__
    print(f"共 {len(contacts)} 人\n")

    print("=== 在上海的人 ===")
    for c in contacts:
        if c.matches_city("上海"):  # ← 触发了实例方法
            print(f"  找到：{c.name}，电话 {c.phone}")
