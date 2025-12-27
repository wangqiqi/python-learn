# -*- coding: utf-8 -*-
"""📜 魔法书操作：文件操作异常处理

学习目标：
- 掌握文件操作中常见的异常类型
- 学会使用try-except语句处理文件异常
- 理解异常处理在文件操作中的重要性
- 掌握针对特定异常的处理方法

学徒注意事项：
- 记住FileNotFoundError异常的处理
- 学会使用具体异常类型而非通用Exception
- 练习编写健壮的文件操作代码"""

import time


# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python文件操作魔法学院！")
    for i in range(5):
        print("✨ " * (i + 1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")

    print(
        "🧙‍♂️ 今天我们将学习文件操作的魔法防护术（异常处理），\n让你的程序在面对错误时也能优雅应对！\n"
    )


show_magic_intro()


# 炫酷的加载动画
def loading_spell(message):
    """施展一个炫酷的加载魔法"""
    print(message, end="")
    for i in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)
    time.sleep(0.5)
    print(" ✨")


# 8. 魔法防护术 (异常处理)
loading_spell("准备学习魔法防护术")
print("\n===== 8. 魔法防护术 (异常处理) 🛡️ ======")

try:
    # 尝试打开一本不存在的黑暗魔法书
    with open("dark_arts_book.txt", "r", encoding="utf-8") as file:
        content = file.read()
except FileNotFoundError:
    print("8.1 捕获到魔法书不存在异常！这本书可能被魔法部查封了！")

except Exception as e:
    print(f"8.2 捕获到其他魔法异常: {e}")
