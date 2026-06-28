"""functions_practice.py - D3 课业 1 函数基础迷你练习"""


# 1. 最简单的函数:无参数,无 return
def greet():
    """打印一句问候"""
    print("Hello, FDE!")


# 2. 带参数 + return
def add(a, b):
    """返回 a + b"""
    return a + b


# 3. 带默认参数
def greet_person(name, greeting="你好"):
    """打印个性化问候(greeting 有默认值)"""
    print(f"{greeting}, {name}!")


# 4. 文档字符串 + 类型提示(Python 3.5+)
def multiply(x: float, y: float) -> float:
    """
    返回 x * y

    Args:
        x: 第一个数
        y: 第二个数

    Returns:
        x * y 的结果
    """
    return x * y


# 5. lambda(匿名函数)
square = lambda n: n ** 2


# ===== 主程序 =====
if __name__ == "__main__":
    greet()
    print(f"3 + 5 = {add(3, 5)}")
    greet_person("Alex")
    greet_person("Bob", "Hi")
    print(f"4 * 6 = {multiply(4, 6)}")
    print(f"square(7) = {square(7)}")
