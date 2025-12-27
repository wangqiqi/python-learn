# -*- coding: utf-8 -*-
"""🔮 基础的异常防护魔法：try-except

学习目标：
- 掌握基本的异常处理语法（try-except）
- 理解异常处理的基本概念和作用
- 能够使用简单的异常处理机制保护程序

学徒注意事项：
- 重点关注try和except块的作用
- 练习时尝试捕获不同类型的错误
- 理解为什么异常处理是程序健壮性的重要保障"""

import time


# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python异常处理魔法学院！")
    for i in range(5):
        print("✨ " * (i + 1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")


show_magic_intro()

print(
    "🧙‍♂️ 今天我们将学习如何使用异常处理这一强大的防护魔法，\n让你的程序在面对各种意外情况时依然能够优雅地运行！\n"
)

print("===== 🔰 基本的异常防护魔法：try-except =====")
print("这个魔法可以帮助你的程序捕获并处理意外情况，就像魔法护盾一样！\n")

# 示例1：基本的try-except魔法护盾
print("📜 正在施展'基础防护'魔法...")
try:
    # 想象这里是一段可能会出错的魔法咒语
    num1 = int(
        input("请输入一个数字：")
    )  # 可能会引发ValueError（如果输入的不是数字）
    num2 = int(input("请输入另一个数字："))  # 可能会引发ValueError
    result = num1 / num2  # 可能会引发ZeroDivisionError（如果num2为0）
    print(f"✨ 魔法计算成功！结果：{result}")
except:
    # 如果咒语出错，这个护盾会保护程序不会崩溃
    print("🛡️ 魔法护盾启动！发生了错误，请检查你的输入是否正确。")

print("\n🏆 基础防护魔法总结：")
print("- try块：包含可能会引发异常的代码")
print("- except块：当异常发生时执行的代码")
print("- 这是最简单的异常处理形式，可以捕获所有类型的异常")
print("- 但它不会告诉你具体发生了什么类型的错误")
