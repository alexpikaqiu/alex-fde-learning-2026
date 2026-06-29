# calculator.py - D3-2 计算器函数版

def add(a, b):
    """返回 a + b"""
    return a + b


def sub(a, b):
    """返回 a - b"""
    return a - b


def mul(a, b):
    """返回 a * b"""
    return a * b


def div(a, b):
    """返回 a / b；b 是 0 时返回错误提示"""
    if b == 0:
        return "错误：除数不能为 0"
    else:
        return a / b

def main():
    """菜单循环：选 1-4 算，0 退出"""
    while True:
        print("\n=== 计算器 ===")
        print("1.加  2.减  3.乘  4.除  0.退出")
        choice = input("选动作：")

        if choice == "0":
            print("再见！")
            break
        elif choice == "1":
            a = float(input("第一个数："))
            b = float(input("第二个数："))
            print("结果：", add(a, b))
        elif choice == "2":
            a = float(input("第一个数："))
            b = float(input("第二个数："))
            print("结果：", sub(a, b))
        elif choice == "3":
            a = float(input("第一个数："))
            b = float(input("第二个数："))
            print("结果：", mul(a, b))
        elif choice == "4":
            a = float(input("第一个数："))
            b = float(input("第二个数："))
            print("结果：", div(a, b))
        else:
            print("无效选择，请重选")


main()
