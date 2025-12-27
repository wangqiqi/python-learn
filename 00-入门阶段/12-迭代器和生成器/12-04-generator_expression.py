# -*- coding: utf-8 -*-
"""
魔法主题标题：生成器表达式魔法 - Python生成器表达式的艺术

学习目标：
- 掌握生成器表达式的语法和使用场景
- 比较生成器表达式与列表推导式的区别
- 学习生成器表达式与聚合函数的配合使用
- 理解生成器表达式的内存优势

学徒注意事项：
- 注意生成器表达式与列表推导式的语法区别（圆括号vs方括号）
- 理解生成器表达式同样是惰性求值
- 练习在合适场景下选择使用生成器表达式
"""
import random
import sys
import time


# 魔法加载动画
def magic_loader(title):
    """魔法加载动画效果"""
    print(f"\n正在加载{title}...")
    for i in range(10):
        time.sleep(0.1)
        sys.stdout.write(f"\r✨ 魔法加载中 {'▓' * i}{'░' * (10 - i)} {i*10}% ")
        sys.stdout.flush()
    print("\n✅ 魔法加载完成！\n")


# 欢迎来到魔法学院数据流动系
print("# 🧙‍♂️ 欢迎来到Python魔法学院数据流动系\n")
print("在这个神奇的魔法系中，我们将学习如何使用生成器表达式魔法！\n")

# 加载生成器表达式魔法
magic_loader("生成器表达式魔法")

print("# ✨ 高级魔法：生成器表达式\n")
print("## 📜 生成器表达式的魔法原理\n")
print(
    "生成器表达式是一种创建生成器的简洁语法，类似于列表推导式，但使用圆括号而不是方括号。"
)
print("- 生成器表达式也是惰性求值的，只在需要时才计算下一个值")
print("- 相比列表推导式，生成器表达式更节省内存空间\n")
print("语法格式：")
print("(expression for item in iterable if condition)")
print()

print("## 🧪 魔法实践：创建生成器表达式\n")

print("### 魔法实践1：基本生成器表达式\n")

# 基本生成器表达式示例
print("创建一个生成1到10平方数的生成器表达式：")
squares_gen = (n**2 for n in range(1, 11))
print("生成器表达式对象：", squares_gen)
print("遍历生成器表达式：")
for square in squares_gen:
    print(f"🔢 {square}")
print()

print("### 魔法实践2：与列表推导式对比\n")

# 生成器表达式与列表推导式的对比
print("列表推导式（一次性创建所有元素）：")
squares_list = [n**2 for n in range(1, 11)]
print(f"类型: {type(squares_list)}, 内容: {squares_list}")
print(f"内存占用估算: {sys.getsizeof(squares_list)} 字节")

print("\n生成器表达式（惰性计算元素）：")
squares_gen = (n**2 for n in range(1, 11))
print(f"类型: {type(squares_gen)}, 内容: 生成器对象")
print(f"内存占用估算: {sys.getsizeof(squares_gen)} 字节")
print("遍历生成器表达式得到的内容：", list(squares_gen))
print()

print("### 魔法实践3：带条件的生成器表达式\n")

# 带条件的生成器表达式
print("创建一个生成1到100之间偶数的生成器表达式：")
even_numbers = (n for n in range(1, 101) if n % 2 == 0)
print("前10个偶数：")
for _ in range(10):
    print(f"🔢 {next(even_numbers)}")
print()

# 另一个带条件的例子
print("创建一个过滤出魔法咒语中包含'火'字的生成器表达式：")
spells = ["火焰球", "冰冻术", "闪电链", "火球术", "治愈术", "火墙术"]
fire_spells = (spell for spell in spells if "火" in spell)
print("火属性魔法咒语：")
for spell in fire_spells:
    print(f"✨ {spell}")
print()

print("## 🧪 魔法实战：魔法能量计算\n")

# 魔法能量计算示例
print("创建一个计算魔法能量的生成器表达式：")
# 假设我们有一组魔法物品，每个物品有基础能量和能量系数
magic_items = [
    {"name": "火焰宝石", "base_power": 100, "coefficient": 1.2},
    {"name": "冰霜结晶", "base_power": 80, "coefficient": 1.1},
    {"name": "闪电核心", "base_power": 120, "coefficient": 1.3},
    {"name": "治愈之泉", "base_power": 90, "coefficient": 1.0},
    {"name": "暗影石", "base_power": 95, "coefficient": 1.15},
]

# 使用生成器表达式计算每个物品的最终魔法能量
power_calculator = (
    (item["name"], item["base_power"] * item["coefficient"])
    for item in magic_items
)

print("各魔法物品的最终能量：")
for name, power in power_calculator:
    print(f"💎 {name}: {power:.1f} 魔法能量")
print()

print("## 🧪 魔法挑战：嵌套生成器表达式\n")

# 嵌套生成器表达式
print("创建一个嵌套的生成器表达式，用于处理二维魔法矩阵：")
magic_matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# 展平二维矩阵的生成器表达式
flattened_matrix = (item for row in magic_matrix for item in row)
print("展平后的魔法矩阵：")
print(list(flattened_matrix))

# 计算二维矩阵中所有元素的平均值
print("\n计算魔法矩阵中所有元素的平均值：")
flattened_matrix = (item for row in magic_matrix for item in row)
items = list(flattened_matrix)
average = sum(items) / len(items)
print(f"魔法矩阵元素平均值: {average:.2f}")
print()

# 生成器表达式的实际应用场景
print("## 💼 魔法师的实用技巧：生成器表达式的应用场景\n")
print("生成器表达式在以下场景特别有用：")
print("- 需要处理大量数据但又不想一次性加载到内存")
print("- 作为函数参数，特别是与sum()、max()、min()等聚合函数一起使用")
print("- 简化生成器函数的创建\n")

print("### 魔法实践4：生成器表达式与聚合函数\n")

# 生成器表达式与聚合函数
print(
    "使用生成器表达式计算1到1000000的和（不会一次性创建包含百万元素的列表）："
)
large_sum = sum(n for n in range(1, 1000001))
print(f"1到1000000的和: {large_sum:,}")

print("\n使用生成器表达式找出魔法物品中的最高能量值：")
highest_power = max(
    item["base_power"] * item["coefficient"] for item in magic_items
)
print(f"最高魔法能量值: {highest_power:.1f}")

print("\n使用生成器表达式计算魔法咒语的平均长度：")
average_length = sum(len(spell) for spell in spells) / len(spells)
print(f"魔法咒语的平均长度: {average_length:.2f} 个字符")
print()

# 生成器表达式与生成器函数的对比
print("## 🧠 魔法知识：生成器表达式与生成器函数的区别\n")
print("生成器表达式与生成器函数的主要区别：")
print("- **语法简洁性**：生成器表达式语法更简洁，适合简单的生成逻辑")
print("- **复杂度**：生成器函数可以包含更复杂的逻辑，如条件语句、循环等")
print("- **可读性**：对于复杂逻辑，生成器函数比生成器表达式更易读")
print("- **复用性**：生成器函数可以被多次调用，而生成器表达式需要重新定义\n")

# 魔法转换：生成器函数到生成器表达式
print("### 魔法转换示例\n")

# 生成器函数
print("生成器函数版本：")


def even_number_generator(max_num):
    for n in range(max_num + 1):
        if n % 2 == 0:
            yield n


print("前10个偶数：")
even_gen = even_number_generator(20)
for _ in range(10):
    print(f"🔢 {next(even_gen)}")

# 生成器表达式版本
print("\n生成器表达式版本：")
even_gen_expr = (n for n in range(21) if n % 2 == 0)
print("前10个偶数：")
for _ in range(10):
    print(f"🔢 {next(even_gen_expr)}")
print()

# 魔法师的总结
print("# 📝 魔法师的学习笔记\n")
print(
    "1. **生成器表达式语法**：使用圆括号`()`，格式为`(expression for item in iterable if condition)`"
)
print("2. **惰性求值**：与生成器函数一样，生成器表达式也是惰性求值的")
print("3. **内存效率**：相比列表推导式，生成器表达式更节省内存")
print("4. **与聚合函数配合**：非常适合作为sum()、max()、min()等聚合函数的参数")
print("5. **选择原则**：简单逻辑用生成器表达式，复杂逻辑用生成器函数\n")

# 关闭魔法学院数据流动系
print("# 正在关闭魔法学院数据流动系...")


def magic_ender():
    for i in range(10):
        time.sleep(0.1)
        sys.stdout.write(f"\r✨ 魔法卸载中 {'▓' * i}{'░' * (10 - i)} {i*10}% ")
        sys.stdout.flush()
    print("\n✅ 魔法学院数据流动系已关闭！")


magic_ender()
