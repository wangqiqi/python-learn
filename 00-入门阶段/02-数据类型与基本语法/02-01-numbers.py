"""🧙‍♂️ 魔法数字学院：数值类型入门

学习目标：
- 掌握Python中整数（int）的表示和基本操作
- 理解浮点数（float）的特性和应用场景
- 能够使用数字类型进行基本的魔法数学运算
- 区分整数和浮点数的不同魔法特性

学徒注意事项：
- 重点关注整数和浮点数的魔法运算规则
- 练习时注意魔法数字的精度问题
- 可尝试将不同类型的魔法数字混合运算
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示神秘的魔法学院开场动画"""
    print("\n✨✨✨ 欢迎来到Python魔法数字学院！ ✨✨✨\n")
    time.sleep(0.5)
    print("正在启动数字魔法阵...")
    time.sleep(0.8)
    print(" 🧙‍♂️ 准备探索整数与浮点数的奇妙世界 🧙‍♂️")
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

# 1. 整数（int） - 数字世界的基础
show_title("🔢 整数类型 - 数字世界的基石")
age = 25  # 一个人的年龄
magic_number = 42  # 生命、宇宙及一切的终极答案
score = 100  # 满分成绩

print_with_delay(f"✨ 年龄: {age} 岁")
print_with_delay(f"✨ 魔法数字: {magic_number} (生命、宇宙及一切的终极答案！)")
print_with_delay(f"✨ 满分成绩: {score} 分")
print_with_delay(f"✨ 温度: {-5}°C (负数也很有用)")
print_with_delay(f"✨ 整数类型: {type(age)}")
print_with_delay("整数就像我们日常生活中的数字，可以进行各种数学运算！")

# 2. 浮点数（float） - 带小数点的魔法数字
show_title("💧 浮点数类型 - 带小数点的魔法数字")
pi = 3.14159  # 圆周率π的近似值
height = 1.75  # 一个人的身高（米）
weight = 68.5  # 一个人的体重（公斤）

print_with_delay(f"✨ 圆周率π: {pi} (圆的周长与直径之比)")
print_with_delay(f"✨ 身高: {height} 米")
print_with_delay(f"✨ 体重: {weight} 公斤")
print_with_delay(f"✨ 浮点数类型: {type(pi)}")
print_with_delay("浮点数就像可以无限细分的魔法沙子，能表示非常精确的数值！")
