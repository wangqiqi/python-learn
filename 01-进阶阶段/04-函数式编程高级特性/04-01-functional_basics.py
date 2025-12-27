#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
04-01 函数式编程基础
Python魔法学院 - 函数式编程高级特性示例代码
"""

# ========== 函数式编程基础 ==========
print("\n" + "=" * 50 + " 函数式编程基础 " + "=" * 50)

# 1. 高阶函数
print("1. 高阶函数示例:")


def apply_operation(func, x, y):
    """高阶函数：接受函数作为参数"""
    return func(x, y)


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


print(f"add(3, 4) = {apply_operation(add, 3, 4)}")
print(f"multiply(3, 4) = {apply_operation(multiply, 3, 4)}")

# 2. lambda表达式
print("\n2. lambda表达式:")
square = lambda x: x**2
print(f"square(5) = {square(5)}")

add_numbers = lambda a, b: a + b
print(f"add_numbers(3, 4) = {add_numbers(3, 4)}")

# 3. map函数
print("\n3. map函数:")
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(f"原列表: {numbers}")
print(f"平方后: {squared}")

# 4. filter函数
print("\n4. filter函数:")
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"原列表: {numbers}")
print(f"偶数: {even_numbers}")

# 5. reduce函数
print("\n5. reduce函数:")
from functools import reduce

sum_all = reduce(lambda x, y: x + y, numbers)
print(f"列表求和: {sum_all}")

# 6. 闭包
print("\n6. 闭包示例:")


def create_multiplier(factor):
    """返回一个函数的函数（闭包）"""

    def multiplier(x):
        return x * factor

    return multiplier


double = create_multiplier(2)
triple = create_multiplier(3)

print(f"double(5) = {double(5)}")
print(f"triple(5) = {triple(5)}")

# 7. 装饰器基础
print("\n7. 装饰器基础:")


def simple_logger(func):
    """简单的日志装饰器"""

    def wrapper(*args, **kwargs):
        print(f"调用函数: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"函数 {func.__name__} 返回: {result}")
        return result

    return wrapper


@simple_logger
def greet(name):
    return f"Hello, {name}!"


print(greet("World"))

print("\n" + "=" * 30 + " 函数式编程特点 " + "=" * 30)
print("1. 函数是一等公民")
print("2. 避免副作用")
print("3. 声明式编程")
print("4. 不可变数据")
print("5. 高阶函数")
print("6. 递归")
