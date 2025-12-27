"""📦 魔法收纳盒：Python列表入门

学习目标：
- 掌握Python中列表（list）的创建方法
- 理解列表的索引和切片操作
- 学会使用列表的基本方法（添加、删除、反转、排序）
- 能够创建和操作混合类型的列表

学徒注意事项：
- 重点关注列表索引的使用（包括正索引和负索引）
- 练习时注意列表的可变性特性
- 可尝试将不同类型的数据放入同一个魔法收纳盒中
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示神秘的魔法学院开场动画"""
    print("\n✨✨✨ 欢迎来到Python列表魔法学院！ ✨✨✨\n")
    time.sleep(0.5)
    print("正在打开魔法收纳盒...")
    time.sleep(0.8)
    print(" 🧙‍♂️ 准备探索列表的奇妙世界 🧙‍♂️")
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

# 5. 列表（list） - 神奇的收纳盒
show_title("📦 列表类型 - 神奇的收纳盒")
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
numbers = [1, 2, 3, 4, 5]
mixed = ["小明", 25, True, 1.75]

print_with_delay(f"✨ 水果列表: {fruits}")
print_with_delay(f"✨ 第一个水果: {fruits[0]}")
print_with_delay(f"✨ 最后一个水果: {fruits[-1]}")

# 列表操作 - 收纳盒的魔法
print_with_delay(f"✨ 列表长度: {len(fruits)}")

fruits.append("西瓜")  # 添加元素
print_with_delay(f"✨ 添加西瓜后: {fruits}")

fruits.remove("香蕉")  # 删除元素
print_with_delay(f"✨ 删除香蕉后: {fruits}")

# 尝试更多列表魔法
numbers.reverse()
print_with_delay(f"✨ 数字列表反转: {numbers}")

numbers.sort()
print_with_delay(f"✨ 数字列表排序: {numbers}")

print_with_delay(f"✨ 列表类型: {type(fruits)}")
print_with_delay("列表就像一个神奇的收纳盒，可以装各种东西，还可以随意改变！")
