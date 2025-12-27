# -*- coding: utf-8 -*-
"""
魔法主题标题：基础迭代器魔法 - Python迭代器基础概念

学习目标：
- 理解迭代器的基本概念和工作原理
- 掌握Python内置迭代器的使用方法
- 学习iter()和next()函数的魔法原理
- 了解for循环的内部工作机制

学徒注意事项：
- 重点关注迭代器协议的核心要素
- 练习时注意处理StopIteration异常
- 理解可迭代对象与迭代器的区别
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
print(
    "在这个神奇的魔法系中，我们将学习如何掌握Python中的数据流动魔法——迭代器和生成器！\n"
)

# 加载基础魔法
magic_loader("基础迭代器魔法")

print("# ✨ 基础魔法：迭代器入门\n")
print("## 📜 什么是迭代器魔法？\n")
print(
    "迭代器是一种特殊的魔法，它可以让我们逐个获取容器中的魔法元素，而不需要提前知道容器的大小。"
)
print("在Python世界中，迭代器遵循一个简单的魔法协议：")
print(
    "1. 必须实现`__iter__()`方法，返回迭代器自身\n2. 必须实现`__next__()`方法，返回下一个元素，如果没有更多元素则抛出`StopIteration`异常\n"
)

print("## 🧪 基础魔法实践：内置迭代器\n")
print("Python中的许多内置数据结构都支持迭代器魔法：")

# 列表迭代器示例
print("### 列表迭代魔法\n")
magic_list = ["火焰球", "冰冻术", "闪电链", "治疗术", "火球术"]
print(f"魔法列表：{magic_list}")
print("逐个释放魔法：")
for spell in magic_list:
    print(f"✨ 释放魔法：{spell}")
print()

# 字符串迭代器示例
print("### 字符串迭代魔法\n")
magic_word = "魔法师"
print(f"魔法咒语：{magic_word}")
print("逐个字符解析：")
for char in magic_word:
    print(f"🔤 {char}")
print()

# 字典迭代器示例
print("### 字典迭代魔法\n")
spell_book = {"初级": "火焰球", "中级": "火球术", "高级": "流星火雨"}
print("遍历魔法等级：")
for level in spell_book:
    print(f"🏆 等级：{level}")
print()

print("遍历魔法名称：")
for spell in spell_book.values():
    print(f"✨ 魔法：{spell}")
print()

print("遍历魔法等级和名称：")
for level, spell in spell_book.items():
    print(f"🏆 {level}: ✨ {spell}")
print()

# iter()和next()函数
print("## 📚 高级魔法知识：iter()和next()函数\n")
print(
    "你可以使用`iter()`函数从可迭代对象中获取迭代器，然后使用`next()`函数逐个获取元素："
)

# iter()和next()示例
numbers = [1, 2, 3, 4, 5]
number_iterator = iter(numbers)
print(f"原始列表：{numbers}")
print("使用迭代器逐个获取元素：")
print(f"第一个元素：{next(number_iterator)}")
print(f"第二个元素：{next(number_iterator)}")
print(f"第三个元素：{next(number_iterator)}")
print(f"第四个元素：{next(number_iterator)}")
print(f"第五个元素：{next(number_iterator)}")

# 演示StopIteration异常
print("\n当没有更多元素时，迭代器会抛出StopIteration异常：")
try:
    print(next(number_iterator))
except StopIteration:
    print("🛑 魔法能量耗尽！所有元素已遍历完毕")
print()

# for循环的工作原理
print("## 🧠 魔法原理：for循环的工作机制\n")
print(
    "Python中的for循环实际上是通过迭代器魔法实现的。让我们来模拟一下for循环的内部工作原理："
)


# 模拟for循环的工作原理
def magic_for(iterable):
    """模拟for循环的魔法工作原理"""
    iterator = iter(iterable)
    while True:
        try:
            item = next(iterator)
            print(f"处理元素：{item}")
        except StopIteration:
            break


# 测试模拟的for循环
print("模拟for循环处理魔法列表：")
magic_for(["火", "水", "风", "土"])
print()

# 魔法师的总结
print("# 📝 魔法师的学习笔记\n")
print(
    "1. **迭代器魔法的核心**：迭代器是一个实现了`__iter__()`和`__next__()`方法的对象"
)
print(
    "2. **可迭代对象**：支持通过`iter()`函数获取迭代器的对象，如列表、字符串、字典等"
)
print("3. **for循环的秘密**：for循环本质上是在使用迭代器逐个获取元素")
print("4. **迭代终止**：当没有更多元素时，迭代器会抛出`StopIteration`异常")
print("5. **内存效率**：迭代器一次只生成一个元素，非常节省记忆水晶能量\n")

# 关闭魔法学院数据流动系
print("# 正在关闭魔法学院数据流动系...")


def magic_ender():
    for i in range(10):
        time.sleep(0.1)
        sys.stdout.write(f"\r✨ 魔法卸载中 {'▓' * i}{'░' * (10 - i)} {i*10}% ")
        sys.stdout.flush()
    print("\n✅ 魔法学院数据流动系已关闭！")


magic_ender()
