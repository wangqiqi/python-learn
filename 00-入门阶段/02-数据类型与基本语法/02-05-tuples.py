"""🔒 魔法封印盒：Python元组入门

学习目标：
- 掌握Python中元组（tuple）的创建方法
- 理解元组的不可变性特性
- 学会使用索引访问元组元素
- 了解元组与列表的区别和应用场景

学徒注意事项：
- 重点关注元组的不可变性特点
- 练习时注意元组的创建方式和访问方法
- 可尝试探索元组在实际编程中的应用场景
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示神秘的魔法学院开场动画"""
    print("\n✨✨✨ 欢迎来到Python元组魔法学院！ ✨✨✨\n")
    time.sleep(0.5)
    print("正在打开魔法封印盒...")
    time.sleep(0.8)
    print(" 🧙‍♂️ 准备探索元组的奇妙世界 🧙‍♂️")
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

# 6. 元组（tuple） - 不可变的魔法容器
show_title("🔒 元组类型 - 不可变的魔法容器")
colors = ("红", "绿", "蓝")
coordinates = (10, 20)
mixed_tuple = ("Python", 3.8, True)

print_with_delay(f"✨ 颜色元组: {colors}")
print_with_delay(f"✨ 坐标元组: {coordinates}")
print_with_delay(f"✨ 混合元组: {mixed_tuple}")
print_with_delay(f"✨ 元组类型: {type(colors)}")

# 元组访问 - 像列表一样使用索引
print_with_delay(f"✨ 第一个颜色: {colors[0]}")
print_with_delay(f"✨ 最后一个颜色: {colors[-1]}")
print_with_delay(f"✨ 元组长度: {len(colors)}")

# 元组的不可变性特性
try:
    colors[0] = "黄"  # 尝试修改元组元素
except TypeError:
    print_with_delay("✨ 提示: 无法修改元组中的元素，因为元组是不可变的！")

# 元组的应用场景
print_with_delay("\n✨ 元组的魔法用途：")
print_with_delay("1. 保护重要数据不被修改")
print_with_delay("2. 作为字典的键")
print_with_delay("3. 函数返回多个值时使用元组")
print_with_delay("元组就像上了锁的魔法盒子，一旦创建就不能改变里面的内容！")
