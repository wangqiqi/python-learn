"""
⚡ 魔法速列表：Python列表推导式入门

学习目标：
- 理解列表推导式的基本语法和工作原理
- 掌握使用列表推导式创建和转换列表的方法
- 学会编写带条件的列表推导式
- 了解列表推导式在实际编程中的应用场景和优势

学徒注意事项：
- 重点关注列表推导式与传统循环方法的区别
- 练习时注意保持代码的可读性，避免过度使用复杂的列表推导式
- 可尝试将简单的循环结构重构为列表推导式
"""

# 导入必要的魔法卷轴
import time


# 魔法开场动画
def show_magic_intro():
    """展示神秘的魔法开场动画"""
    magic_sparks = ["✨", "🌟", "💫", "⚡"]
    for spark in magic_sparks * 2:
        print(spark, end=" ", flush=True)
        time.sleep(0.2)
    print()
    time.sleep(0.5)
    print("📜 欢迎来到Python魔法学院的列表推导式课堂！")
    print("在这个神奇的世界里，我们将探索Python的列表推导式魔法，")
    print("它是一种优雅、高效的列表创建方式，让你的代码更加简洁强大！\n")
    time.sleep(1)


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


# 启动魔法展示
show_magic_intro()

# 10. 列表推导式 - 高效列表魔法
show_title("⚡ 列表推导式 - 高效列表魔法")

# 传统方法创建平方数列表
print_with_delay("✨ 使用传统方法创建平方数列表：")
squares_traditional = []
for i in range(1, 6):
    squares_traditional.append(i**2)
print_with_delay(f"平方数列表: {squares_traditional}")

# 使用列表推导式创建平方数列表
print_with_delay("\n✨ 使用列表推导式创建平方数列表：")
squares_comp = [i**2 for i in range(1, 6)]
print_with_delay(f"平方数列表: {squares_comp}")
print_with_delay("哇！只用一行代码就完成了同样的任务！")

# 带条件的列表推导式
show_title("🧠 带条件的列表推导式 - 智能筛选魔法")

# 创建10以内的偶数列表
print_with_delay("✨ 创建10以内的偶数列表：")
even_numbers = [i for i in range(1, 11) if i % 2 == 0]
print_with_delay(f"偶数列表: {even_numbers}")

# 创建100以内的3的倍数列表
multiples_of_3 = [i for i in range(1, 101) if i % 3 == 0]
print_with_delay(f"\n✨ 100以内3的倍数（前10个）: {multiples_of_3[:10]}...")

# 字符串处理的列表推导式
show_title("📝 字符串处理的列表推导式 - 文字处理魔法")
words = ["Python", "is", "amazing", "and", "powerful"]

# 将每个单词转换为大写
uppercase_words = [word.upper() for word in words]
print_with_delay(f"✨ 大写单词列表: {uppercase_words}")

# 获取每个单词的长度
word_lengths = [len(word) for word in words]
print_with_delay(f"✨ 单词长度列表: {word_lengths}")

# 嵌套的列表推导式
show_title("🔄 嵌套的列表推导式 - 高级组合魔法")

# 创建3x3的乘法表
multiplication_table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print_with_delay("✨ 3x3乘法表：")
for row in multiplication_table:
    print_with_delay(row)

print_with_delay("\n✨ 列表推导式的魔法优势：")
print_with_delay("1. 代码更简洁、可读性更高")
print_with_delay("2. 执行效率更高")
print_with_delay("3. 表达意图更清晰")
print_with_delay("4. 支持复杂的筛选和转换逻辑")
print_with_delay("列表推导式就像魔法咒语，可以用简洁的方式创造出强大的列表！")
