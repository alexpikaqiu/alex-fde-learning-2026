# D2 第 3 课：函数 — 把操作封装成可复用模块
def add_contact(contacts, name, phone, city):
    """添加一个联系人到通讯录"""
    contacts.append({"name": name, "phone": phone, "city": city})
    return len(contacts)   # 返回通讯录当前人数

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

# --- 主程序 ---
if __name__ == "__main__":
    contacts = []

    n = add_contact(contacts, "张三", "13800138000", "北京")
    print(f"添加成功，当前 {n} 人")
    n = add_contact(contacts, "李四", "13900139000", "上海")
    print(f"添加成功，当前 {n} 人")
    n = add_contact(contacts, "王五", "13700137000", "上海")
    print(f"添加成功，当前 {n} 人\n")

    print_all(contacts)

    shanghai_people = find_by_city(contacts, "上海")
    print("=== 在上海的人 ===")
    for c in shanghai_people:
        print(f"  找到：{c['name']}，电话 {c['phone']}")
