#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
05-01 迭代器和生成器
Python魔法学院 - 生成器、迭代器和协程示例代码
"""

# ========== 迭代器和生成器 ==========
print("\n" + "=" * 50 + " 迭代器和生成器 " + "=" * 50)

# 1. 迭代器协议
print("1. 迭代器协议示例:")


class MyIterator:
    """自定义迭代器"""

    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        value = self.data[self.index]
        self.index += 1
        return value


# 使用自定义迭代器
my_iter = MyIterator([1, 2, 3, 4, 5])
print("自定义迭代器:")
for item in my_iter:
    print(item, end=" ")
print()

# 2. 生成器函数
print("\n2. 生成器函数:")


def fibonacci_generator(n):
    """斐波那契数列生成器"""
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1


print("斐波那契数列:")
for num in fibonacci_generator(10):
    print(num, end=" ")
print()

# 3. 生成器表达式
print("\n3. 生成器表达式:")

# 列表推导式
squares_list = [x**2 for x in range(10)]
print(f"列表推导式: {squares_list}")

# 生成器表达式
squares_gen = (x**2 for x in range(10))
print(f"生成器表达式: {squares_gen}")
print("转换为列表:", list(squares_gen))

# 4. 生成器的优势
print("\n4. 生成器的内存优势:")

import sys

# 大列表 vs 生成器
big_list = [x**2 for x in range(100000)]
big_gen = (x**2 for x in range(100000))

print(f"大列表内存使用: {sys.getsizeof(big_list)} bytes")
print(f"生成器内存使用: {sys.getsizeof(big_gen)} bytes")

# 5. 生成器的方法
print("\n5. 生成器的方法:")


def simple_generator():
    yield 1
    yield 2
    yield 3


gen = simple_generator()
print(f"next(gen) = {next(gen)}")
print(f"next(gen) = {next(gen)}")
print(f"next(gen) = {next(gen)}")

# 6. send() 方法
print("\n6. 生成器的send()方法:")


def accumulator():
    total = 0
    while True:
        value = yield total
        if value is not None:
            total += value


gen = accumulator()
print(f"初始值: {next(gen)}")  # 启动生成器
print(f"累加5: {gen.send(5)}")
print(f"累加3: {gen.send(3)}")
print(f"累加10: {gen.send(10)}")

print("\n" + "=" * 30 + " 迭代器 vs 生成器 " + "=" * 30)
print("迭代器：实现了__iter__和__next__方法的类")
print("生成器：使用yield关键字的函数")
print("生成器是迭代器的特殊形式")
print("生成器更简洁，内存效率更高")
