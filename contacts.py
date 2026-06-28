# D2 第 2 课：通讯录管理小程序（增删改查）
contacts = []

def show_menu():
    print("\n========== 通讯录 v0.1 ==========")
    print("1) 添加联系人")
    print("2) 删除联系人")
    print("3) 修改联系人")
    print("4) 查找联系人")
    print("5) 显示所有人")
    print("0) 退出")

def add_contact():
    name = input("姓名: ").strip()
    phone = input("电话: ").strip()
    city = input("城市: ").strip()
    contacts.append({"name": name, "phone": phone, "city": city})
    print(f"✅ 已添加 {name}")

def delete_contact():
    name = input("要删除的姓名: ").strip()
    for i, c in enumerate(contacts):
        if c["name"] == name:
            contacts.pop(i)
            print(f"✅ 已删除 {name}")
            return
    print(f"❌ 没找到 {name}")

def update_contact():
    name = input("要修改的姓名: ").strip()
    for c in contacts:
        if c["name"] == name:
            print(f"  当前: {c['name']} | {c['phone']} | {c['city']}")
            new_phone = input("新电话（回车跳过）: ").strip()
            new_city = input("新城市（回车跳过）: ").strip()
            if new_phone: c["phone"] = new_phone
            if new_city: c["city"] = new_city
            print(f"✅ 已修改 {name}")
            return
    print(f"❌ 没找到 {name}")

def find_contact():
    name = input("要查找的姓名: ").strip()
    for c in contacts:
        if c["name"] == name:
            print(f"  {c['name']} | {c['phone']} | {c['city']}")
            return
    print(f"❌ 没找到 {name}")

def list_contacts():
    print("\n=== 通讯录 ===")
    for c in contacts:
        print(f"  {c['name']} | {c['phone']} | {c['city']}")
    print(f"共 {len(contacts)} 人")

def main():
    while True:
        show_menu()
        choice = input("\n选 0-5: ").strip()
        if choice == "1": add_contact()
        elif choice == "2": delete_contact()
        elif choice == "3": update_contact()
        elif choice == "4": find_contact()
        elif choice == "5": list_contacts()
        elif choice == "0":
            print("👋 再见")
            break
        else:
            print("❌ 无效选项")

if __name__ == "__main__":
    main()
