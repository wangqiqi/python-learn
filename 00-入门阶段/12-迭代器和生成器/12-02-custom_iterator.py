# -*- coding: utf-8 -*-
"""
魔法主题标题：自定义迭代器魔法 - 创建自己的Python迭代器

学习目标：
- 掌握如何创建自定义迭代器类
- 理解和实现__iter__()和__next__()魔法方法
- 掌握迭代器与可迭代对象的区别
- 学习如何在迭代器中控制数据流动

学徒注意事项：
- 确保迭代器最终会抛出StopIteration异常
- 注意迭代器的状态管理
- 理解迭代器只能遍历一次的特性
"""
import time
import sys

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
print("在这个神奇的魔法系中，我们将学习如何创造自己的迭代器魔法！\n")

# 加载自定义迭代器魔法
magic_loader("自定义迭代器魔法")

print("# ✨ 高级魔法：自定义迭代器\n")
print("## 📜 自定义迭代器的魔法原理\n")
print("要创建一个自定义迭代器，你需要实现两个核心魔法方法：")
print("1. `__iter__()`: 返回迭代器本身\n2. `__next__()`: 返回下一个元素，如果没有更多元素则抛出`StopIteration`异常\n")

print("## 🧪 魔法实践：创建自定义迭代器\n")

# 创建一个自定义迭代器类
print("### 魔法实践1：魔法能量计数器\n")
class MagicCounter:
    """一个简单的魔法能量计数器迭代器"""
    def __init__(self, start, end, step=1):
        """初始化魔法计数器"""
        self.start = start  # 起始魔法值
        self.end = end      # 结束魔法值
        self.step = step    # 魔法步长
        self.current = start  # 当前魔法值
        
    def __iter__(self):
        """返回迭代器自身"""
        return self
        
    def __next__(self):
        """返回下一个魔法值"""
        if (self.step > 0 and self.current > self.end) or \
           (self.step < 0 and self.current < self.end):
            raise StopIteration("魔法能量耗尽！")
        
        value = self.current
        self.current += self.step
        return value

# 测试自定义迭代器
print("创建一个从1到5的魔法能量计数器：")
magic_counter = MagicCounter(1, 5)
print("释放魔法能量：")
for energy in magic_counter:
    print(f"✨ 魔法能量：{energy}")
print()

print("创建一个从10到0的魔法能量计数器，步长为2：")
reverse_counter = MagicCounter(10, 0, -2)
print("释放反向魔法能量：")
for energy in reverse_counter:
    print(f"✨ 反向魔法能量：{energy}")
print()

print("## 🧪 魔法实战：斐波那契数列迭代器\n")

# 创建一个斐波那契数列迭代器
class FibonacciIterator:
    """斐波那契数列迭代器"""
    def __init__(self, max_count):
        """初始化斐波那契迭代器"""
        self.max_count = max_count  # 最大元素数量
        self.count = 0              # 当前计数
        self.a, self.b = 0, 1       # 斐波那契数列的前两个数
        
    def __iter__(self):
        """返回迭代器自身"""
        return self
        
    def __next__(self):
        """返回下一个斐波那契数"""
        if self.count >= self.max_count:
            raise StopIteration("斐波那契魔法已耗尽！")
        
        value = self.a
        self.a, self.b = self.b, self.a + self.b
        self.count += 1
        return value

# 测试斐波那契迭代器
print("创建一个生成10个斐波那契数的迭代器：")
fib_iterator = FibonacciIterator(10)
print("释放斐波那契魔法能量：")
for num in fib_iterator:
    print(f"✨ 斐波那契数：{num}")
print()

print("## 🧪 魔法挑战：自定义字符串迭代器\n")

# 创建一个自定义字符串迭代器
class MagicStringIterator:
    """自定义字符串迭代器，可以按特定方式遍历字符串"""
    def __init__(self, text, reverse=False):
        """初始化字符串迭代器"""
        self.text = text          # 原始文本
        self.reverse = reverse    # 是否反向遍历
        self.position = 0         # 当前位置
        if reverse:
            self.position = len(text) - 1
        
    def __iter__(self):
        """返回迭代器自身"""
        return self
        
    def __next__(self):
        """返回下一个字符"""
        if (self.reverse and self.position < 0) or \
           (not self.reverse and self.position >= len(self.text)):
            raise StopIteration("字符串魔法已耗尽！")
        
        char = self.text[self.position]
        if self.reverse:
            self.position -= 1
        else:
            self.position += 1
        return char

# 测试自定义字符串迭代器
print("正向遍历魔法咒语：")
magic_word = "火焰球"
forward_iterator = MagicStringIterator(magic_word)
print(f"正向解析 '{magic_word}':")
for char in forward_iterator:
    print(f"🔤 {char}")
print()

print("反向遍历魔法咒语：")
reverse_iterator = MagicStringIterator(magic_word, reverse=True)
print(f"反向解析 '{magic_word}':")
for char in reverse_iterator:
    print(f"🔤 {char}")
print()

# 迭代器和可迭代对象的区别
print("## 🧠 魔法知识：迭代器与可迭代对象的区别\n")
print("在Python魔法世界中，迭代器和可迭代对象是两个不同的概念：")
print("- **可迭代对象**：实现了`__iter__()`方法的对象，可以产生一个迭代器")
print("- **迭代器**：实现了`__iter__()`和`__next__()`方法的对象，可以逐个返回元素")
print()
print("让我们通过一个例子来理解它们的区别：")

# 示例：迭代器和可迭代对象的区别
class MagicCollection:
    """一个可迭代的魔法集合"""
    def __init__(self, items):
        """初始化魔法集合"""
        self.items = items
        
    def __iter__(self):
        """返回一个新的迭代器"""
        return MagicCollectionIterator(self.items)

class MagicCollectionIterator:
    """魔法集合的迭代器"""
    def __init__(self, items):
        """初始化迭代器"""
        self.items = items
        self.index = 0
        
    def __iter__(self):
        """返回迭代器自身"""
        return self
        
    def __next__(self):
        """返回下一个元素"""
        if self.index >= len(self.items):
            raise StopIteration
        
        item = self.items[self.index]
        self.index += 1
        return item

# 测试迭代器和可迭代对象的区别
print("创建一个魔法集合（可迭代对象）：")
spell_collection = MagicCollection(["火焰球", "冰冻术", "闪电链"])
print("第一次遍历：")
for spell in spell_collection:
    print(f"✨ {spell}")
print("第二次遍历（可迭代对象可以多次遍历）：")
for spell in spell_collection:
    print(f"✨ {spell}")
print()

# 魔法师的总结
print("# 📝 魔法师的学习笔记\n")
print("1. **自定义迭代器的核心**：实现`__iter__()`和`__next__()`两个魔法方法")
print("2. **迭代器与可迭代对象**：迭代器是可迭代对象的一种特殊形式")
print("3. **状态维护**：迭代器需要在内部维护自己的状态，记录当前遍历位置")
print("4. **单次遍历**：标准迭代器只能遍历一次，遍历结束后需要重新创建迭代器")
print("5. **分离设计**：将可迭代对象和迭代器分离设计，可以支持多次遍历\n")

# 关闭魔法学院数据流动系
print("# 正在关闭魔法学院数据流动系...")
def magic_ender():
    for i in range(10):
        time.sleep(0.1)
        sys.stdout.write(f"\r✨ 魔法卸载中 {'▓' * i}{'░' * (10 - i)} {i*10}% ")
        sys.stdout.flush()
    print("\n✅ 魔法学院数据流动系已关闭！")

magic_ender()