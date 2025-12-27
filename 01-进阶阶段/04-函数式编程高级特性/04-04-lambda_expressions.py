#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
04-04 lambda表达式和函数式工具
Python魔法学院 - 函数式编程高级特性示例代码
"""

# ========== lambda表达式和函数式工具 ==========
print("\n" + "=" * 50 + " lambda表达式和函数式工具 " + "=" * 50)

# 1. lambda表达式基础
print("1. lambda表达式基础:")

print(
    """
lambda表达式是Python中创建匿名函数的简洁方式。

语法：lambda 参数列表: 表达式

特点：
- 匿名：不需要函数名
- 单行：只能包含一个表达式
- 自动返回：表达式的值自动作为返回值
- 不可赋值：不能给lambda函数赋值语句
"""
)

# 基础示例
print("基础示例:")


# 普通函数
def square(x):
    return x**2


# lambda版本
square_lambda = lambda x: x**2

print(f"普通函数: square(5) = {square(5)}")
print(f"lambda函数: square_lambda(5) = {square_lambda(5)}")
print(f"直接调用lambda: {(lambda x: x ** 2)(5)}")

# 2. lambda表达式的参数
print("\n2. lambda表达式的参数:")

# 无参数
no_args = lambda: "Hello, World!"
print(f"无参数: {no_args()}")

# 单参数
single_arg = lambda x: x * 2
print(f"单参数: single_arg(3) = {single_arg(3)}")

# 多参数
multi_args = lambda x, y: x + y
print(f"多参数: multi_args(3, 4) = {multi_args(3, 4)}")

# 默认参数
default_args = lambda x, y=10: x * y
print(f"默认参数: default_args(3) = {default_args(3)}")
print(f"默认参数: default_args(3, 5) = {default_args(3, 5)}")

# 可变参数
variable_args = lambda *args: sum(args)
print(f"可变参数: variable_args(1, 2, 3, 4) = {variable_args(1, 2, 3, 4)}")

# 关键字参数
keyword_args = lambda **kwargs: ", ".join(
    f"{k}={v}" for k, v in kwargs.items()
)
print(f"关键字参数: {keyword_args(name='Alice', age=25, city='Beijing')}")

# 3. lambda表达式的应用场景
print("\n3. lambda表达式的应用场景:")

# 3.1 在高阶函数中使用
print("3.1 在高阶函数中使用:")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# map
squares = list(map(lambda x: x**2, numbers))
print(f"map - 平方: {squares}")

# filter
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"filter - 偶数: {evens}")

# sorted with key
words = ["apple", "Banana", "cherry", "Date"]
sorted_words = sorted(words, key=lambda w: w.lower())
print(f"sorted - 忽略大小写: {sorted_words}")

# reduce
from functools import reduce

product = reduce(lambda x, y: x * y, numbers)
print(f"reduce - 乘积: {product}")

# 3.2 作为函数返回值
print("\n3.2 作为函数返回值:")


def make_multiplier(factor):
    """返回一个乘法函数"""
    return lambda x: x * factor


double = make_multiplier(2)
triple = make_multiplier(3)

print(f"double(5) = {double(5)}")
print(f"triple(5) = {triple(5)}")

# 3.3 在数据处理中的应用
print("\n3.3 在数据处理中的应用:")

students = [
    {"name": "Alice", "age": 20, "score": 85},
    {"name": "Bob", "age": 22, "score": 92},
    {"name": "Charlie", "age": 19, "score": 78},
    {"name": "Diana", "age": 21, "score": 96},
]

# 按成绩排序
sorted_by_score = sorted(students, key=lambda s: s["score"], reverse=True)
print("按成绩排序:")
for student in sorted_by_score:
    print(f"  {student['name']}: {student['score']}")

# 过滤高分学生
high_scorers = list(filter(lambda s: s["score"] >= 90, students))
print(f"\n高分学生 (>=90): {[s['name'] for s in high_scorers]}")

# 计算平均年龄
avg_age = reduce(lambda x, y: x + y, map(lambda s: s["age"], students)) / len(
    students
)
print(f"平均年龄: {avg_age:.1f}")
# 4. lambda与函数式工具的结合
print("\n4. lambda与函数式工具的结合:")

from functools import partial

# 4.1 partial应用
print("4.1 partial应用:")


# 普通函数
def power(base, exponent):
    return base**exponent


# 创建专门的函数
square = partial(power, exponent=2)
cube = partial(power, exponent=3)

print(f"square(5) = {square(5)}")
print(f"cube(5) = {cube(5)}")

# 与lambda结合
power_of_four = lambda x: partial(power, exponent=4)(x)
print(f"power_of_four(2) = {power_of_four(2)}")

# 4.2 operator模块
print("\n4.2 operator模块:")

import operator

# 使用operator模块替代lambda
numbers_list = [3, 1, 4, 1, 5, 9, 2, 6]

# lambda版本
sorted_lambda = sorted(numbers_list, key=lambda x: -x)
print(f"lambda降序排序: {sorted_lambda}")

# operator版本
sorted_operator = sorted(numbers_list, key=operator.neg)
print(f"operator降序排序: {sorted_operator}")

# 常用operator函数
print("\n常用operator函数:")
data = [1, 2, 3, 4, 5]

print(f"累加: {reduce(operator.add, data)}")
print(f"累乘: {reduce(operator.mul, data)}")
print(f"最大值: {reduce(lambda x, y: x if x > y else y, data)}")
print(
    f"operator最大值: {reduce(lambda x, y: operator.getitem([x, y], operator.gt(x, y)), data)}"
)

# 4.3 itertools模块
print("\n4.3 itertools模块:")

import itertools

# 排列组合
items = ["A", "B", "C"]
print(f"排列 (2个): {list(itertools.permutations(items, 2))}")
print(f"组合 (2个): {list(itertools.combinations(items, 2))}")

# 无限迭代器
print(f"计数器前5个: {list(itertools.islice(itertools.count(), 5))}")
print(f"循环前8个: {list(itertools.islice(itertools.cycle('ABC'), 8))}")

# 分组
data = [("A", 1), ("A", 2), ("B", 3), ("B", 4), ("C", 5)]
grouped = {
    key: list(group) for key, group in itertools.groupby(data, lambda x: x[0])
}
print(f"分组结果: {grouped}")

# 5. lambda表达式的限制和替代方案
print("\n5. lambda表达式的限制和替代方案:")

print("lambda的限制:")
print("- 只能包含单个表达式")
print("- 不能包含赋值语句")
print("- 不能包含控制流语句")
print("- 没有文档字符串")


# 替代方案：def函数
def make_incrementor(increment):
    """创建增量函数"""

    def incrementor(value):
        """增加指定增量"""
        return value + increment

    return incrementor


increment_by_5 = make_incrementor(5)
print(f"\n替代方案 - def函数: increment_by_5(10) = {increment_by_5(10)}")


# 复杂逻辑的lambda替代
def complex_operation(x, y, operation="add"):
    """复杂的操作函数"""
    operations = {
        "add": lambda a, b: a + b,
        "multiply": lambda a, b: a * b,
        "power": lambda a, b: a**b,
    }

    op_func = operations.get(operation, operations["add"])
    return op_func(x, y)


print(
    f"复杂操作: complex_operation(3, 4, 'power') = {complex_operation(3, 4, 'power')}"
)

# 6. 性能考虑
print("\n6. 性能考虑:")

import time


# 测试lambda vs def性能
def test_performance():
    """测试lambda和def的性能差异"""

    # lambda版本
    lambda_func = lambda x: x * x + x

    # def版本
    def def_func(x):
        return x * x + x

    # 测试数据
    test_data = list(range(100000))

    # 测试lambda
    start = time.time()
    lambda_results = list(map(lambda_func, test_data))
    lambda_time = time.time() - start

    # 测试def
    start = time.time()
    def_results = list(map(def_func, test_data))
    def_time = time.time() - start

    print(f"lambda性能: {lambda_time:.4f}秒")
    print(f"def性能: {def_time:.4f}秒")
    print(
        f"性能差异: {lambda_time/def_time:.2f}倍"
        if def_time > 0
        else "性能差异: 无法计算"
    )
    # 验证结果一致性
    assert lambda_results == def_results, "结果不一致"
    print("✓ 结果一致性验证通过")


test_performance()

# 7. lambda的最佳实践
print("\n7. lambda的最佳实践:")

best_practices = """
lambda最佳实践：

1. 保持简洁：lambda应该简短，只包含一个表达式
2. 避免复杂逻辑：复杂逻辑应该使用def函数
3. 提供清晰的参数名：参数名应该具有描述性
4. 考虑可读性：有时候def函数更可读
5. 合理使用：在map/filter/sorted等高阶函数中使用
6. 避免副作用：lambda不应该有副作用
7. 考虑性能：lambda和def在大多数情况下性能相当

何时使用lambda：
- 一次性使用的简单函数
- 在高阶函数中作为参数
- 需要函数对象的简单场景

何时使用def：
- 函数较复杂
- 需要文档字符串
- 函数会在多处使用
- 需要调试和测试
"""

print(best_practices)

# 8. 高级lambda模式
print("\n8. 高级lambda模式:")

# 8.1 条件表达式
print("8.1 条件表达式:")

# 简单的条件判断
get_sign = lambda x: "正数" if x > 0 else ("负数" if x < 0 else "零")
print(f"get_sign(5) = {get_sign(5)}")
print(f"get_sign(-3) = {get_sign(-3)}")
print(f"get_sign(0) = {get_sign(0)}")

# 8.2 递归lambda（不推荐，Python不支持）
print("\n8.2 lambda的递归模式:")


# 使用Y组合子实现递归（高级技巧，不推荐在生产代码中使用）
def Y(f):
    """Y组合子"""
    return (lambda x: f(lambda y: x(x)(y)))(lambda x: f(lambda y: x(x)(y)))


# 斐波那契数列的递归lambda
fib_lambda = Y(lambda f: lambda n: n if n <= 1 else f(n - 1) + f(n - 2))

print(f"斐波那契数列第10项: {fib_lambda(10)}")

# 8.3 lambda与闭包
print("\n8.3 lambda与闭包:")


def create_operations():
    """创建操作函数的工厂"""
    operations = {
        "add": lambda x, y: x + y,
        "subtract": lambda x, y: x - y,
        "multiply": lambda x, y: x * y,
        "divide": lambda x, y: x / y if y != 0 else float("inf"),
    }
    return operations


ops = create_operations()
print(f"加法: ops['add'](5, 3) = {ops['add'](5, 3)}")
print(f"除法: ops['divide'](10, 2) = {ops['divide'](10, 2)}")

print("\n" + "=" * 30 + " lambda表达式和函数式工具总结 " + "=" * 30)
print("1. lambda是创建匿名函数的简洁方式")
print("2. 适用于简单的单表达式函数")
print("3. 常与map、filter、reduce等高阶函数结合使用")
print("4. functools和operator模块提供了更多函数式工具")
print("5. itertools提供了强大的迭代工具")
print("6. lambda有其限制，复杂逻辑应使用def函数")
print("7. 性能上lambda与def相当")
print("8. 遵循最佳实践，保持代码可读性")
