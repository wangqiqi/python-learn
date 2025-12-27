# -*- coding: utf-8 -*-
"""🎯 捕获特定类型的魔法异常

学习目标：
- 掌握捕获特定类型异常的方法
- 了解如何获取异常的详细信息
- 学会在一个except块中捕获多种异常类型

学徒注意事项：
- 注意异常处理的顺序，具体的异常应该放在通用异常之前
- 学习使用as关键字获取异常对象
- 练习处理不同类型的异常情况"""

import time


# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python异常处理魔法学院！")
    for i in range(5):
        print("✨ " * (i + 1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")

    print(
        "🧙‍♂️ 今天我们将学习如何精准识别并处理不同类型的异常，\n就像高级魔法师识别不同类型的黑魔法一样！\n"
    )


show_magic_intro()

print("===== 🎯 捕获特定类型的魔法异常 =====")
print(
    "高级魔法师可以识别并处理不同类型的异常，就像识别不同类型的黑魔法一样！\n"
)

# 示例2：捕获特定类型的异常
print("📜 正在施展'精准防护'魔法...")
try:
    # 尝试施展一段复杂的魔法咒语
    num1 = int(input("请输入一个数字："))  # 可能会引发ValueError
    num2 = int(input("请输入另一个数字："))  # 可能会引发ValueError
    result = num1 / num2  # 可能会引发ZeroDivisionError
    print(f"✨ 魔法计算成功！结果：{result}")
except ValueError:
    # 专门针对数字转换错误的防护魔法
    print("🛡️ 数字转换魔法失败！请输入有效的数字。")
except ZeroDivisionError:
    # 专门针对除零错误的防护魔法
    print("🛡️ 除法魔法失败！除数不能为零，这会导致魔法能量失控！")
except Exception as e:
    # 针对其他未知异常的通用防护魔法
    print(f"🛡️ 未知魔法异常！{e}")

print("\n===== 📝 查看异常的详细信息 =====")
print("高级魔法师可以查看异常的详细信息，就像查看魔法书的秘密笔记一样！\n")

# 示例3：捕获并显示异常的详细信息
print("📜 正在施展'洞察异常'魔法...")
try:
    # 尝试访问不存在的魔法元素
    magic_items = ["魔法棒", "咒语书", "水晶球"]
    print(magic_items[10])  # 引发IndexError，因为列表中只有3个元素
except IndexError as e:
    # 显示详细的异常信息
    print(
        f"🔍 发现索引错误：{e}\n这就像是试图从只有3页的魔法书中翻到第10页一样！"
    )

# 捕获多种可能的文件操作异常
print("\n📜 正在施展'文件守护'魔法...")
try:
    # 尝试打开一本不存在的魔法书
    with open("non_existent_spellbook.txt", "r") as spellbook:
        spell = spellbook.read()
except (FileNotFoundError, PermissionError) as e:
    print(f"🔍 发现文件操作错误：{e}\n魔法书找不到或者你没有权限查看它！")

print("\n🏆 精准防护魔法总结：")
print("- 可以针对不同类型的异常编写不同的except块")
print("- 使用as关键字可以获取异常对象，查看详细信息")
print("- 可以在一个except块中捕获多种异常类型")
print("- 异常处理的顺序很重要，具体的异常应该放在通用异常之前")
