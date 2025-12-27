# -*- coding: utf-8 -*-
"""
魔法主题标题：生成器函数魔法 - Python生成器函数的创建与使用

学习目标：
- 理解生成器函数的工作原理
- 掌握yield关键字的使用方法
- 学习如何创建各种类型的生成器函数
- 了解生成器与迭代器的关系

学徒注意事项：
- 注意生成器函数在调用时不会立即执行
- 理解生成器的惰性求值特性
- 练习使用生成器处理大量数据以节省内存
"""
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
print("在这个神奇的魔法系中，我们将学习如何使用生成器函数魔法！\n")

# 加载生成器函数魔法
magic_loader("生成器函数魔法")

print("# ✨ 高级魔法：生成器函数\n")
print("## 📜 生成器函数的魔法原理\n")
print(
    "生成器函数是一种特殊的函数，它使用`yield`关键字来产生一系列值，而不是一次性返回所有值。"
)
print("- 当调用生成器函数时，它返回一个生成器对象，而不是立即执行函数体")
print(
    "- 当使用`next()`函数或`for`循环迭代生成器对象时，函数开始执行，直到遇到`yield`语句\n"
)

print("## 🧪 魔法实践：创建生成器函数\n")

print("### 魔法实践1：基本生成器函数\n")


# 基本生成器函数示例
def simple_magic_generator():
    # 生成指定范围内的偶数魔法能量
    print("开始释放魔法能量...")
    yield "✨ 第一次魔法能量"
    print("继续释放魔法能量...")
    yield "✨ 第二次魔法能量"
    print("最后释放魔法能量...")
    yield "✨ 第三次魔法能量"
    print("魔法能量释放完毕！")


# 测试基本生成器函数
print("创建一个简单的生成器函数：")
magic_gen = simple_magic_generator()
print("生成器对象已创建，但函数体尚未执行")

print("\n第一次调用next()：")
print(next(magic_gen))

print("\n第二次调用next()：")
print(next(magic_gen))

print("\n第三次调用next()：")
print(next(magic_gen))

print("\n第四次调用next()（将引发StopIteration异常）：")
try:
    next(magic_gen)
except StopIteration:
    print("捕获到StopIteration异常，生成器已耗尽")
print()

print("### 魔法实践2：数字序列生成器\n")


# 数字序列生成器
def number_generator(start, end, step=1):
    """生成指定范围内的数字序列"""
    current = start
    while (step > 0 and current <= end) or (step < 0 and current >= end):
        yield current
        current += step


# 测试数字序列生成器
print("使用生成器函数创建1到10的数字序列：")
for num in number_generator(1, 10):
    print(f"🔢 {num}")

print("\n使用生成器函数创建10到1的数字序列，步长为-1：")
for num in number_generator(10, 1, -1):
    print(f"🔢 {num}")
print()

print("### 魔法实践3：魔法咒语生成器\n")


# 魔法咒语生成器
def spell_generator(spell_base, count):
    """生成一系列魔法咒语"""
    for i in range(1, count + 1):
        yield f"{spell_base} #{i} - 魔法强度: {i * 10}%"


# 测试魔法咒语生成器
print("生成5个火焰球魔法咒语：")
fire_spells = spell_generator("火焰球", 5)
for spell in fire_spells:
    print(f"✨ {spell}")
print()

print("## 🧪 魔法实战：斐波那契数列生成器\n")


# 斐波那契数列生成器
def fibonacci_generator(max_count):
    """生成斐波那契数列"""
    a, b = 0, 1
    count = 0
    while count < max_count:
        yield a
        a, b = b, a + b
        count += 1


# 测试斐波那契数列生成器
print("生成15个斐波那契数：")
for num in fibonacci_generator(15):
    print(f"🔢 {num}")
print()

print("## 🧪 魔法挑战：无限生成器\n")


# 无限生成器
def infinite_magic():
    """生成无限递增的魔法能量"""
    energy = 1
    while True:
        yield energy
        energy += 1


# 测试无限生成器
print("使用无限生成器（注意：我们只取前10个值，否则会永远运行）：")
magic_infinite = infinite_magic()
for i in range(10):
    print(f"✨ 魔法能量: {next(magic_infinite)}")
print()

# 生成器函数与普通函数的区别
print("## 🧠 魔法知识：生成器函数的特点\n")
print("生成器函数相比普通函数有以下特点：")
print("1. **惰性求值**：生成器函数在需要时才计算下一个值，节省内存空间")
print(
    "2. **状态保存**：生成器函数会保存执行状态，下次调用时从上次暂停的地方继续"
)
print("3. **一次性使用**：生成器对象只能遍历一次，遍历结束后需要重新创建")
print(
    "4. **内存效率**：适用于处理大量数据或无限序列，不会一次性加载所有数据到内存\n"
)

# 生成器函数的实际应用场景
print("## 💼 魔法师的实用技巧：生成器函数的应用场景\n")
print("生成器函数在以下场景特别有用：")
print("- 处理大型数据集或文件")
print("- 生成无限序列")
print("- 实现管道处理")
print("- 延迟计算\n")

print("### 魔法实践4：文件处理生成器\n")


# 文件处理生成器示例
def file_line_generator(file_path):
    """逐行读取文件的生成器"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                yield line.strip()
    except FileNotFoundError:
        print(f"文件 {file_path} 不存在！")
        yield "文件不存在的魔法信息"


# 测试文件处理生成器
print("创建一个临时文件来测试文件处理生成器：")

# 创建一个临时文件
with open("temp_spell_book.txt", "w", encoding="utf-8") as f:
    f.write("火焰球\n")
    f.write("冰冻术\n")
    f.write("闪电链\n")
    f.write("治愈术\n")
    f.write("隐身术\n")

print("临时魔法书文件已创建！")
print("使用生成器函数逐行读取魔法书：")
for spell in file_line_generator("temp_spell_book.txt"):
    print(f"📜 {spell}")
print()

# 魔法师的总结
print("# 📝 魔法师的学习笔记\n")
print("1. **生成器函数定义**：使用`yield`关键字的特殊函数，返回生成器对象")
print(
    "2. **执行机制**：调用生成器函数时不执行函数体，只返回生成器对象；使用`next()`时才开始执行"
)
print(
    "3. **状态维护**：生成器函数会自动保存执行状态，下次调用时从上次暂停的地方继续"
)
print(
    "4. **内存效率**：生成器是惰性求值的，只在需要时才计算下一个值，非常适合处理大数据集"
)
print("5. **应用场景**：处理大型文件、生成无限序列、实现数据管道等\n")

# 关闭魔法学院数据流动系
print("# 正在关闭魔法学院数据流动系...")


def magic_ender():
    for i in range(10):
        time.sleep(0.1)
        sys.stdout.write(f"\r✨ 魔法卸载中 {'▓' * i}{'░' * (10 - i)} {i*10}% ")
        sys.stdout.flush()
    print("\n✅ 魔法学院数据流动系已关闭！")


magic_ender()
