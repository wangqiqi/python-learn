#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
04-05 函数组合与柯里化
Python魔法学院 - 函数式编程高级特性示例代码
"""

# ========== 函数组合与柯里化 ==========
print("\n" + "=" * 50 + " 函数组合与柯里化 " + "=" * 50)

# 1. 函数组合的基本概念
print("1. 函数组合的基本概念:")

print(
    """
函数组合（Function Composition）是指将多个函数组合成一个新函数的过程。

数学定义：f ∘ g = f(g(x))

在编程中：compose(f, g)(x) = f(g(x))

函数组合的优势：
- 模块化：将复杂问题分解为简单函数
- 可重用性：组合现有函数创建新功能
- 可读性：函数管道清晰表达数据流
- 抽象性：隐藏实现细节
"""
)

# 2. 基本的函数组合
print("\n2. 基本的函数组合:")


def compose(*functions):
    """函数组合装饰器"""

    def composed_function(*args, **kwargs):
        result = functions[-1](*args, **kwargs)  # 从右到左应用函数
        for func in reversed(functions[:-1]):
            result = func(result)
        return result

    return composed_function


# 示例函数
def add_one(x):
    return x + 1


def multiply_by_two(x):
    return x * 2


def square(x):
    return x**2


def to_string(x):
    return str(x)


# 创建组合函数
add_one_then_multiply = compose(multiply_by_two, add_one)
multiply_then_square = compose(square, multiply_by_two)
full_pipeline = compose(to_string, square, multiply_by_two, add_one)

print("函数组合示例:")
print(f"add_one(5) = {add_one(5)}")
print(f"multiply_by_two(6) = {multiply_by_two(6)}")
print(f"组合函数: add_one_then_multiply(5) = {add_one_then_multiply(5)}")
print(f"组合函数: multiply_then_square(3) = {multiply_then_square(3)}")
print(f"完整管道: full_pipeline(3) = {full_pipeline(3)}")

# 3. 柯里化（Currying）
print("\n3. 柯里化（Currying）:")

print(
    """
柯里化是将接受多个参数的函数转换为接受单个参数的函数序列的过程。

普通函数：f(a, b, c) -> result
柯里化函数：f(a)(b)(c) -> result

柯里化的优势：
- 部分应用：固定某些参数
- 函数工厂：创建专用函数
- 延迟计算：逐步提供参数
- 组合性：更容易与其他函数组合
"""
)


# 基本的柯里化实现
def curry(func):
    """将函数柯里化"""

    def curried(*args):
        if len(args) >= func.__code__.co_argcount:
            # 参数足够，调用原函数
            return func(*args)
        else:
            # 参数不够，返回部分应用的函数
            return lambda *more_args: curried(*(args + more_args))

    return curried


# 示例函数
@curry
def add_three_numbers(a, b, c):
    return a + b + c


@curry
def power(base, exponent):
    return base**exponent


print("柯里化示例:")
print(f"add_three_numbers(1)(2)(3) = {add_three_numbers(1)(2)(3)}")
print(f"add_three_numbers(1, 2)(3) = {add_three_numbers(1, 2)(3)}")
print(f"add_three_numbers(1)(2, 3) = {add_three_numbers(1)(2, 3)}")

print(f"\npower(2)(3) = {power(2)(3)}")
print(f"power(3)(2) = {power(3)(2)}")

# 创建专用函数
square = power(2)  # 固定base=2，创建平方函数
cube = power(3)  # 固定base=3，创建立方函数

print(f"square(5) = {square(5)}")
print(f"cube(4) = {cube(4)}")

# 4. 部分应用（Partial Application）
print("\n4. 部分应用（Partial Application）:")

from functools import partial


# 使用functools.partial
def greet(greeting, name):
    return f"{greeting}, {name}!"


# 创建专用问候函数
hello_greet = partial(greet, "Hello")
hi_greet = partial(greet, "Hi")
goodbye_greet = partial(greet, "Goodbye")

print("部分应用示例:")
print(f"hello_greet('Alice') = {hello_greet('Alice')}")
print(f"hi_greet('Bob') = {hi_greet('Bob')}")
print(f"goodbye_greet('Charlie') = {goodbye_greet('Charlie')}")


# 部分应用与关键字参数
def send_email(to, subject, body, from_addr="noreply@example.com"):
    return f"发送邮件: 从 {from_addr} 到 {to}, 主题: {subject}, 内容: {body}"


# 固定发件人和主题
send_notification = partial(
    send_email, subject="系统通知", from_addr="system@example.com"
)
send_welcome = partial(
    send_email, subject="欢迎加入", from_addr="welcome@example.com"
)

print(f"\n{send_notification('user@example.com', '您的账户已激活')}")
print(f"{send_welcome('newuser@example.com', '欢迎来到我们的平台')}")

# 5. 函数组合的高级用法
print("\n5. 函数组合的高级用法:")

# 5.1 数据处理管道
print("5.1 数据处理管道:")


def clean_data(data):
    """清理数据"""
    return [x.strip().lower() for x in data if x.strip()]


def remove_duplicates(data):
    """去重"""
    return list(dict.fromkeys(data))


def sort_data(data):
    """排序"""
    return sorted(data)


def format_output(data):
    """格式化输出"""
    return ", ".join(data)


# 创建数据处理管道
process_data = compose(format_output, sort_data, remove_duplicates, clean_data)

raw_data = ["  Apple  ", "banana", "", "  Apple  ", "cherry", "BANANA"]
result = process_data(raw_data)

print(f"原始数据: {raw_data}")
print(f"处理结果: {result}")

# 5.2 函数组合与柯里化的结合
print("\n5.2 函数组合与柯里化的结合:")


def create_data_processor(*processors):
    """创建数据处理器组合"""
    return compose(*processors)


# 创建文本处理管道
text_processors = [
    str.strip,  # 去除空白
    str.lower,  # 转换为小写
    lambda x: x.replace(" ", "_"),  # 替换空格
]

text_processor = create_data_processor(*text_processors)

# 创建数值处理管道
numeric_processors = [
    lambda x: float(x) if isinstance(x, str) else x,  # 转换为float
    lambda x: round(x, 2),  # 保留两位小数
    lambda x: max(0, x),  # 确保非负
]

numeric_processor = create_data_processor(*numeric_processors)

print("组合与柯里化结合:")
print(f"文本处理: '{text_processor('  Hello World  ')}'")
print(f"数值处理: {numeric_processor('3.14159')}")

# 6. 装饰器与函数组合
print("\n6. 装饰器与函数组合:")


def timing_decorator(func):
    """计时装饰器"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} 执行时间: {end - start:.4f}秒")
        return result

    return wrapper


def logging_decorator(func):
    """日志装饰器"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"调用 {func.__name__}，参数: {args}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} 返回: {result}")
        return result

    return wrapper


# 组合装饰器
def compose_decorators(*decorators):
    """组合多个装饰器"""

    def decorator_chain(func):
        for decorator in reversed(decorators):
            func = decorator(func)
        return func

    return decorator_chain


@compose_decorators(timing_decorator, logging_decorator)
def complex_calculation(n):
    """复杂的计算"""
    return sum(i**2 for i in range(n))


print("装饰器组合:")
result = complex_calculation(1000)

# 7. 实际应用：构建计算器
print("\n7. 实际应用：构建计算器:")


class FunctionalCalculator:
    """函数式计算器"""

    def __init__(self):
        self.operations = {}

    def register_operation(self, name, operation):
        """注册操作"""
        self.operations[name] = operation

    def create_chain(self, *operation_names):
        """创建操作链"""
        operations = [self.operations[name] for name in operation_names]
        return compose(*operations)

    def calculate(self, initial_value, *operation_names):
        """执行计算"""
        if not operation_names:
            return initial_value

        operation_chain = self.create_chain(*operation_names)
        return operation_chain(initial_value)


# 创建计算器
calc = FunctionalCalculator()

# 注册操作
calc.register_operation("add_10", lambda x: x + 10)
calc.register_operation("multiply_2", lambda x: x * 2)
calc.register_operation("square", lambda x: x**2)
calc.register_operation("half", lambda x: x / 2)

# 使用计算器
print("函数式计算器:")
result1 = calc.calculate(5, "add_10", "multiply_2")  # (5 + 10) * 2 = 30
result2 = calc.calculate(
    3, "square", "add_10", "half"
)  # ((3^2) + 10) / 2 = 12.5

print(f"calc.calculate(5, 'add_10', 'multiply_2') = {result1}")
print(f"calc.calculate(3, 'square', 'add_10', 'half') = {result2}")

# 8. 错误处理与函数组合
print("\n8. 错误处理与函数组合:")


def safe_compose(*functions):
    """安全的函数组合，包含错误处理"""

    def safe_function(*args, **kwargs):
        result = args[0] if args else None

        for func in reversed(functions):
            try:
                if args and len(args) > 1:
                    # 多参数函数
                    result = func(*args, **kwargs)
                else:
                    # 单参数函数
                    result = func(result)
            except Exception as e:
                print(f"函数 {func.__name__} 执行失败: {e}")
                return None

        return result

    return safe_function


# 创建安全的数学操作链
safe_math_chain = safe_compose(
    lambda x: x / 0, lambda x: x + 10, lambda x: x * 2  # 会失败
)

print("安全函数组合:")
result_safe = safe_math_chain(5)
print(f"安全链结果: {result_safe}")

# 9. 性能考虑
print("\n9. 性能考虑:")

import time


def benchmark_function_composition():
    """测试函数组合的性能"""

    def simple_add(x):
        return x + 1

    def simple_multiply(x):
        return x * 2

    def simple_square(x):
        return x**2

    # 单独调用
    def call_separately(x):
        return simple_square(simple_multiply(simple_add(x)))

    # 函数组合
    composed_func = compose(simple_square, simple_multiply, simple_add)

    # 测试数据
    test_value = 100
    iterations = 100000

    # 单独调用性能
    start = time.time()
    for _ in range(iterations):
        result1 = call_separately(test_value)
    separate_time = time.time() - start

    # 组合调用性能
    start = time.time()
    for _ in range(iterations):
        result2 = composed_func(test_value)
    composed_time = time.time() - start

    print(f"单独调用: {separate_time:.4f}秒")
    print(f"函数组合: {composed_time:.4f}秒")
    print(
        f"性能差异: {separate_time/composed_time:.2f}倍"
        if composed_time > 0
        else "性能差异: 无法计算"
    )
    print(f"结果一致: {result1 == result2}")


benchmark_function_composition()

# 10. 函数式编程的哲学思考
print("\n10. 函数式编程的哲学思考:")

philosophy = """
函数式编程的核心哲学：

1. 纯函数（Pure Functions）
   - 相同的输入总是产生相同的输出
   - 没有副作用
   - 易于测试和推理

2. 不可变性（Immutability）
   - 数据一旦创建就不会改变
   - 避免共享状态的问题
   - 提高并发安全性

3. 函数组合（Composition）
   - 将简单函数组合成复杂功能
   - 模块化和可重用性
   - 声明式编程风格

4. 高阶函数（Higher-Order Functions）
   - 函数可以作为参数和返回值
   - 抽象控制结构
   - 灵活的编程模式

5. 递归（Recursion）
   - 替代循环的另一种迭代方式
   - 符合数学思维
   - 在纯函数式语言中很重要

函数式编程不是万能的，但它提供了强大的抽象能力和思维工具。
在Python这样的多范式语言中，选择合适的范式来解决具体问题。
"""

print(philosophy)

print("\n" + "=" * 30 + " 函数组合与柯里化总结 " + "=" * 30)
print("1. 函数组合可以将多个函数串联成数据处理管道")
print("2. 柯里化可以将多参数函数转换为单参数函数序列")
print("3. 部分应用允许预设部分参数")
print("4. 函数组合和柯里化可以创建灵活的函数工厂")
print("5. 合理使用可以提高代码的模块化和可重用性")
print("6. 在适当的场景下使用，可以让代码更加函数式和声明式")
print("7. 理解这些概念有助于掌握函数式编程的核心思想")
