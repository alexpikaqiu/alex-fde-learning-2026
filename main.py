# main.py — 主程序，调用 contacts_lib.py 里的函数
from contacts_lib import add_contact, find_by_city, print_all

if __name__ == "__main__":
    contacts = []

    add_contact(contacts, "张三", "13800138000", "北京")
    add_contact(contacts, "李四", "13900139000", "上海")
    add_contact(contacts, "王五", "13700137000", "上海")

    print_all(contacts)

    shanghai_people = find_by_city(contacts, "上海")
    print("=== 在上海的人 ===")
    for c in shanghai_people:
        print(f"  找到：{c['name']}，电话 {c['phone']}")
