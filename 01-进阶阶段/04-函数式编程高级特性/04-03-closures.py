#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
04-03 闭包（Closures）
Python魔法学院 - 函数式编程高级特性示例代码
"""

# ========== 闭包（Closures） ==========
print("\n" + "=" * 50 + " 闭包（Closures） " + "=" * 50)

# 1. 闭包的基本概念
print("1. 闭包的基本概念:")

print(
    """
闭包（Closure）是指一个函数捕获并记住其定义时所在作用域中的变量，即使该函数在其定义作用域之外被调用。

闭包的三个要素：
1. **嵌套函数**：函数内部定义的函数
2. **自由变量**：内层函数引用外层函数的变量
3. **返回函数**：返回内层函数，保持对外层作用域的引用

闭包的作用：
- 数据隐藏和封装
- 创建函数工厂
- 实现装饰器
- 回调函数
- 部分应用（Partial Application）
"""
)

# 2. 简单的闭包示例
print("\n2. 简单的闭包示例:")


def outer_function(message):
    """外层函数，返回一个闭包"""

    def inner_function():
        """内层函数，构成闭包"""
        print(f"来自闭包的消息: {message}")

    return inner_function


# 创建闭包
closure1 = outer_function("Hello, World!")
closure2 = outer_function("Python魔法学院")

print("调用闭包:")
closure1()  # 输出: 来自闭包的消息: Hello, World!
closure2()  # 输出: 来自闭包的消息: Python魔法学院

# 3. 闭包与自由变量
print("\n3. 闭包与自由变量:")


def counter_factory():
    """计数器工厂函数，返回闭包"""
    count = 0  # 自由变量

    def counter():
        nonlocal count  # 声明为非局部变量
        count += 1
        return count

    return counter


# 创建两个独立的计数器
counter1 = counter_factory()
counter2 = counter_factory()

print("测试计数器闭包:")
for i in range(3):
    print(f"计数器1: {counter1()}")
    print(f"计数器2: {counter2()}")

# 4. 闭包的实际应用：函数工厂
print("\n4. 闭包的实际应用：函数工厂:")


def power_function_factory(exponent):
    """幂函数工厂，返回计算指定幂的函数"""

    def power_function(base):
        return base**exponent

    return power_function


# 创建不同的幂函数
square = power_function_factory(2)  # 平方函数
cube = power_function_factory(3)  # 立方函数
power_of_four = power_function_factory(4)  # 四次方函数

print("函数工厂示例:")
print(f"5的平方: {square(5)}")
print(f"3的立方: {cube(3)}")
print(f"2的四次方: {power_of_four(2)}")

# 5. 闭包与数据封装
print("\n5. 闭包与数据封装:")


def bank_account_factory(initial_balance=0):
    """银行账户工厂，返回账户操作函数"""
    balance = initial_balance  # 私有数据

    def get_balance():
        return balance

    def deposit(amount):
        nonlocal balance
        if amount > 0:
            balance += amount
            return f"存款成功，余额: ¥{balance}"
        return "存款金额必须大于0"

    def withdraw(amount):
        nonlocal balance
        if amount > 0 and amount <= balance:
            balance -= amount
            return f"取款成功，余额: ¥{balance}"
        elif amount > balance:
            return f"余额不足，当前余额: ¥{balance}"
        return "取款金额必须大于0"

    def transfer(target_account, amount):
        nonlocal balance
        if amount > 0 and amount <= balance:
            balance -= amount
            # 模拟转账到目标账户
            target_account.deposit(amount)
            return f"转账成功，余额: ¥{balance}"
        return "转账失败"

    # 返回操作函数的字典
    return {
        "get_balance": get_balance,
        "deposit": deposit,
        "withdraw": withdraw,
        "transfer": transfer,
    }


# 创建银行账户
account1 = bank_account_factory(1000)
account2 = bank_account_factory(500)

print("银行账户闭包示例:")
print(f"账户1初始余额: ¥{account1['get_balance']()}")
print(f"账户2初始余额: ¥{account2['get_balance']()}")

print(f"\n{account1['deposit'](200)}")
print(f"{account2['deposit'](300)}")

print(f"\n{account1['withdraw'](150)}")
print(f"{account2['withdraw'](100)}")

print(f"\n{account1['transfer'](account2, 200)}")
print(f"账户1最终余额: ¥{account1['get_balance']()}")
print(f"账户2最终余额: ¥{account2['get_balance']()}")

# 6. 闭包与装饰器
print("\n6. 闭包与装饰器:")


def logger_decorator(func):
    """日志装饰器，使用闭包保存函数信息"""
    func_name = func.__name__
    call_count = 0

    def wrapper(*args, **kwargs):
        nonlocal call_count
        call_count += 1

        print(f"[{func_name}] 调用第 {call_count} 次")
        print(f"参数: {args}, 关键字参数: {kwargs}")

        try:
            result = func(*args, **kwargs)
            print(f"[{func_name}] 返回: {result}")
            return result
        except Exception as e:
            print(f"[{func_name}] 异常: {e}")
            raise

    return wrapper


@logger_decorator
def divide(a, b):
    return a / b


@logger_decorator
def multiply(x, y):
    return x * y


print("装饰器闭包示例:")
try:
    result1 = divide(10, 2)
    result2 = multiply(3, 4)
    result3 = divide(5, 0)  # 会引发异常
except ZeroDivisionError:
    pass

# 7. 闭包的陷阱：变量绑定问题
print("\n7. 闭包的陷阱：变量绑定问题:")

print("错误示例（变量绑定问题）:")


def create_functions_wrong():
    functions = []
    for i in range(3):

        def func():
            return i  # 所有函数都会返回最后的i值（2）

        functions.append(func)
    return functions


functions_wrong = create_functions_wrong()
print("错误示例结果:")
for func in functions_wrong:
    print(f"函数返回: {func()}")  # 都返回2

print("\n正确示例（使用默认参数）:")


def create_functions_correct():
    functions = []
    for i in range(3):

        def func(captured_i=i):  # 使用默认参数捕获当前i值
            return captured_i

        functions.append(func)
    return functions


functions_correct = create_functions_correct()
print("正确示例结果:")
for func in functions_correct:
    print(f"函数返回: {func()}")  # 返回0, 1, 2

# 8. 高级闭包模式：函数记忆化
print("\n8. 高级闭包模式：函数记忆化:")


def memoize(func):
    """记忆化装饰器，使用闭包缓存计算结果"""
    cache = {}  # 闭包变量，保存缓存

    def memoized_func(*args, **kwargs):
        # 创建缓存键
        key = (args, tuple(sorted(kwargs.items())))

        if key not in cache:
            print(f"计算并缓存: {func.__name__}{args}")
            cache[key] = func(*args, **kwargs)
        else:
            print(f"使用缓存: {func.__name__}{args}")

        return cache[key]

    # 添加缓存管理方法
    def clear_cache():
        cache.clear()
        print("缓存已清空")

    def get_cache_size():
        return len(cache)

    # 将方法附加到函数对象
    memoized_func.clear_cache = clear_cache
    memoized_func.get_cache_size = get_cache_size

    return memoized_func


@memoize
def fibonacci(n):
    """递归计算斐波那契数（低效版本，用于演示记忆化）"""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print("记忆化闭包示例:")
print(f"fibonacci(10) = {fibonacci(10)}")
print(f"缓存大小: {fibonacci.get_cache_size()}")

print(f"\n再次计算 fibonacci(10): {fibonacci(10)}")
print(f"缓存大小: {fibonacci.get_cache_size()}")

print(f"\n计算 fibonacci(5): {fibonacci(5)}")
print(f"缓存大小: {fibonacci.get_cache_size()}")

# 9. 闭包的垃圾回收
print("\n9. 闭包的垃圾回收:")

print("闭包会保持对自由变量的引用，影响垃圾回收")
print("注意避免循环引用，可能导致内存泄漏")

import gc


def create_circular_reference():
    """演示循环引用的闭包"""

    class TestObject:
        def __init__(self, name):
            self.name = name

        def __del__(self):
            print(f"TestObject {self.name} 被垃圾回收")

    obj = TestObject("test")

    def closure():
        return obj.name

    return closure


# 创建闭包
closure_func = create_circular_reference()

# 调用闭包
print(f"闭包结果: {closure_func()}")

# 删除引用
del closure_func

# 强制垃圾回收
gc.collect()
print("垃圾回收完成")

# 10. 闭包与面向对象
print("\n10. 闭包与面向对象:")

print("闭包可以作为轻量级的对象替代方案")


def create_person(name, age):
    """使用闭包创建person对象"""

    # 私有属性
    _name = name
    _age = age

    # 方法
    def get_name():
        return _name

    def get_age():
        return _age

    def set_age(new_age):
        nonlocal _age
        if 0 <= new_age <= 150:
            _age = new_age
            return True
        return False

    def introduce():
        return f"我是{_name}，今年{_age}岁"

    # 返回接口
    return {
        "get_name": get_name,
        "get_age": get_age,
        "set_age": set_age,
        "introduce": introduce,
    }


# 创建person对象
person = create_person("小明", 25)

print("闭包模拟对象示例:")
print(person["introduce"]())
person["set_age"](26)
print(person["introduce"]())

print("\n" + "=" * 30 + " 闭包总结 " + "=" * 30)
print("1. 闭包是函数与其定义时作用域的组合")
print("2. 闭包可以捕获和记住自由变量")
print("3. 闭包常用于创建函数工厂和数据封装")
print("4. 装饰器本质上就是闭包的高级应用")
print("5. 注意变量绑定问题，使用默认参数解决")
print("6. 闭包可以实现记忆化等高级模式")
print("7. 合理使用闭包，避免内存泄漏")
print("8. 闭包可以作为面向对象的轻量级替代方案")
