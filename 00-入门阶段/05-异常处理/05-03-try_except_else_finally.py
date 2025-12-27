# -*- coding: utf-8 -*-
"""✨ try-except-else-finally 魔法组合

学习目标：
- 掌握try-except-else-finally的完整语法结构
- 理解else和finally块的作用
- 学会使用with语句自动管理资源

学徒注意事项：
- 理解else块与try块的关系
- 掌握finally块用于资源清理的重要性
- 练习使用with语句简化代码"""

import time


# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python异常处理魔法学院！")
    for i in range(5):
        print("✨ " * (i + 1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")

    print(
        "🧙‍♂️ 今天我们将学习更高级的异常处理魔法组合，\n让你的程序在面对各种情况时都能优雅地应对！\n"
    )


show_magic_intro()

print("===== ✨ try-except-else 魔法组合 =====")
print("这个魔法组合非常神奇：如果没有异常发生，就会执行else部分的魔法！\n")

# 示例4：try-except-else魔法组合
print("📜 正在施展'条件成功'魔法...")
try:
    # 尝试一段可能会成功的魔法
    num1 = int(input("请输入一个数字："))
    num2 = int(input("请输入另一个数字："))
    result = num1 / num2
except ValueError:
    print("🛡️ 数字转换失败！")
except ZeroDivisionError:
    print("🛡️ 除法魔法失败！")
else:
    # 只有在魔法成功施展的情况下才会执行
    print(f"✨ 魔法计算大成功！结果：{result}")
    print("🎊 恭喜你，成功施展了一段完美的数学魔法！")

print("\n===== 🔄 try-except-finally 魔法组合 =====")
print(
    "这个魔法组合的特点是：无论魔法是否成功，finally部分的魔法总是会被执行！\n"
)

# 示例5：try-except-finally魔法组合
print("📜 正在施展'资源回收'魔法...")
magic_file = None
try:
    # 尝试打开一本珍贵的魔法书
    magic_file = open("ancient_spellbook.txt", "r")
    spell = magic_file.read()
    print(f"✨ 成功读取魔法书内容：{spell[:30]}...")
except FileNotFoundError:
    print("🛡️ 错误：魔法书不存在！它可能被藏在某个秘密的地方了。")
finally:
    # 无论魔法是否成功，都要确保魔法书被正确关闭
    if magic_file is not None:
        magic_file.close()
        print("🔒 魔法书已安全关闭，防止魔法能量泄漏。")

print("\n===== 🧰 使用 with 语句自动管理魔法资源 =====")
print("这是一种更高级的魔法，可以自动管理资源，让你的魔法更加简洁优雅！\n")

# 示例6：使用with语句自动管理资源
print("📜 正在施展'自动守护'高级魔法...")
try:
    # with语句会自动管理文件资源，无需手动关闭
    with open("ancient_spellbook.txt", "r") as magic_file:
        spell = magic_file.read()
        print(f"✨ 成功读取魔法书内容：{spell[:30]}...")
except FileNotFoundError:
    print("🛡️ 错误：魔法书不存在！")
# 当代码离开with块时，文件会自动关闭，就像有小精灵在帮忙收拾一样
print("🧚‍♂️ with块执行完毕，魔法书已被小精灵自动关闭。")

print("\n🏆 组合魔法总结：")
print("- else块：当try块没有异常发生时执行")
print("- finally块：无论是否有异常，总是会执行，常用于资源清理")
print("- with语句：自动管理资源的高级魔法，是try-finally的优雅替代品")
