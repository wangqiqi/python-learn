"""🔄 数据变形魔法：Python类型转换

学习目标：
- 掌握Python中整数与浮点数之间的转换方法
- 理解数字与字符串之间的相互转换
- 学会使用bool()函数进行布尔值转换
- 了解类型转换过程中的注意事项和可能的问题

学徒注意事项：
- 重点关注浮点数转整数时的精度损失
- 练习时注意字符串转数字可能失败的情况
- 可尝试将不同类型的数据组合进行转换
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示神秘的魔法学院开场动画"""
    print("\n✨✨✨ 欢迎来到Python类型转换魔法学院！ ✨✨✨\n")
    time.sleep(0.5)
    print("正在准备变形魔法药水...")
    time.sleep(0.8)
    print(" 🧙‍♂️ 准备探索数据变形的奇妙世界 🧙‍♂️")
    time.sleep(0.8)
    print("\n" + "*" * 40)
    time.sleep(0.5)


# 工具函数 - 让输出更有魔法感
def print_with_delay(text, delay=0.8):
    """以一定延迟打印文本，使输出更有节奏感"""
    print(text)
    time.sleep(delay)


def show_title(title):
    """显示带装饰的标题"""
    print("\n" + "*" * 50)
    print(f"🚨 {title} 🚨")
    print("*" * 50 + "\n")


# 启动魔法开场动画
show_magic_intro()

# 8. 类型转换 - 数据变形魔法
show_title("🔄 类型转换 - 数据变形魔法")

# 整数和浮点数之间的转换
print_with_delay("✨ 整数和浮点数的变形魔法：")
num_int = 10
num_float = 3.14

print_with_delay(f"原始整数: {num_int}, 类型: {type(num_int)}")
print_with_delay(f"原始浮点数: {num_float}, 类型: {type(num_float)}")

# 整数转浮点数
print_with_delay(
    f"整数变浮点数: {float(num_int)}, 类型: {type(float(num_int))}"
)

# 浮点数转整数（会丢失小数部分）
print_with_delay(
    f"浮点数变整数: {int(num_float)}, 类型: {type(int(num_float))}"
)

# 数字和字符串之间的转换
show_title("📝 数字和字符串的变形魔法")
num = 42
text = "123"

print_with_delay(f"原始数字: {num}, 类型: {type(num)}")
print_with_delay(f"原始字符串: '{text}', 类型: {type(text)}")

# 数字转字符串
print_with_delay(f"数字变字符串: '{str(num)}', 类型: {type(str(num))}")

# 字符串转整数
print_with_delay(f"字符串变整数: {int(text)}, 类型: {type(int(text))}")

# 字符串转浮点数
print_with_delay(f"字符串变浮点数: {float(text)}, 类型: {type(float(text))}")

# 其他常用转换
show_title("🌈 其他常用的变形魔法")

# 列表转元组
my_list = [1, 2, 3, 4]
print_with_delay(f"原始列表: {my_list}")
print_with_delay(f"列表变元组: {tuple(my_list)}, 类型: {type(tuple(my_list))}")

# 元组转列表
my_tuple = (5, 6, 7, 8)
print_with_delay(f"原始元组: {my_tuple}")
print_with_delay(f"元组变列表: {list(my_tuple)}, 类型: {type(list(my_tuple))}")

# 尝试错误的转换
try:
    invalid_num = int("abc")
except ValueError:
    print_with_delay("✨ 提示: 不是所有字符串都能变成数字！")

print_with_delay("\n✨ 类型转换的魔法小贴士：")
print_with_delay("1. 类型转换可以让不同类型的数据协同工作")
print_with_delay("2. 转换时要注意数据兼容性")
print_with_delay("3. Python提供了丰富的内置函数用于类型转换")
print_with_delay("类型转换就像魔法变形术，可以让数据以不同形式展现！")
