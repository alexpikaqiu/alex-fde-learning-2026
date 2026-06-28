# contacts_lib.py — 通讯录函数库（被 main.py import 使用）
def add_contact(contacts, name, phone, city):
    """添加一个联系人到通讯录，返回当前总数"""
    contacts.append({"name": name, "phone": phone, "city": city})
    return len(contacts)

def find_by_city(contacts, city):
    """返回指定城市的所有联系人（列表）"""
    result = []
    for c in contacts:
        if c["city"] == city:
            result.append(c)
    return result

def print_all(contacts):
    """打印整个通讯录"""
    print("=== 通讯录 ===")
    for c in contacts:
        print(f"  {c['name']} | {c['phone']} | {c['city']}")
    print(f"共 {len(contacts)} 人\n")
