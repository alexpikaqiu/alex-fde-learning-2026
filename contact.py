# contact.py — Contact 类（数据 + 操作打包）
class Contact:
    def __init__(self, name, phone, city):
        """构造器：创建一个联系人"""
        self.name = name
        self.phone = phone
        self.city = city

    def __str__(self):
        """print(contact) 时显示什么"""
        return f"{self.name} | {self.phone} | {self.city}"

    def matches_city(self, city):
        """判断这个联系人是否在指定城市"""
        return self.city == city
