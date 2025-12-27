"""🧩 函数基础：创造你的第一个魔法咒语

学习目标：
- 掌握Python函数的基本定义方法
- 理解函数调用的工作原理
- 能够创建和使用简单的函数

学徒注意事项：
- 重点关注函数的定义语法和调用方式
- 练习时注意参数的传递规则
- 可尝试创建自己的简单函数
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨ 欢迎来到函数的魔法世界！✨")
    for i in range(3):
        time.sleep(0.5)
        print("... 正在解锁函数魔法 ...")


show_magic_intro()

time.sleep(0.8)
print("\n===== 🎩 什么是函数？=====")
print("在Python魔法学院里，函数就像是你创造的专属魔法咒语！")
print("它是一段具有特定功能的代码，可以被你随时'念诵'（调用）。")

time.sleep(1)
print("\n🧪 示例1：定义一个简单的魔法咒语（函数）")


# 定义一个简单的函数
def say_hello():
    """打印一条魔法问候信息"""
    print("👋 你好，欢迎来到Python魔法学院！")
    print("✨ 准备好学习神奇的函数魔法了吗？")


# 调用函数
print("\n🧙‍♂️ 正在施展魔法咒语...")
time.sleep(1)
say_hello()

time.sleep(1)
print("\n🧪 示例2：带参数的魔法问候函数")


# 带参数的函数
def greet(name):
    """向指定的人打招呼"""
    print(f"🧙‍♂️ 你好，{name}！欢迎加入魔法学院！")
    print(f"📚 我们将一起学习创造神奇的Python魔法！")


# 调用带参数的函数
time.sleep(0.8)
greet("小魔法师")

time.sleep(1)
print("\n🧪 示例3：多个参数的魔法函数")


# 带多个参数的函数
def introduce_magic(name, magic_type):
    """介绍魔法师和他的专长"""
    print(f"🌟 {name}是一位强大的{magic_type}魔法师！")
    print(f"💫 {magic_type}魔法可以创造出惊人的效果！")


# 调用带多个参数的函数
time.sleep(0.8)
introduce_magic("哈利波特", "变形")

time.sleep(1)
print("\n🎯 函数的工作原理")
print("1. 定义函数：就像创造一个新的魔法咒语")
print("2. 调用函数：念诵魔法咒语，激活它的力量")
print("3. 传递参数：为魔法咒语提供必要的魔法材料")
print("4. 执行函数体：魔法咒语发挥作用")

print("\n===== 🧙‍♂️ 魔法小练习 =====")
print("试着在脑海中构思一个简单的函数：")
print("- 它的名字是什么？")
print("- 它需要什么参数？")
print("- 它会产生什么效果？")

time.sleep(1)
print("\n🏆 恭喜！你已经掌握了函数的基本定义和调用方法！")
print("下一关：探索更多类型的函数参数魔法！✨")
