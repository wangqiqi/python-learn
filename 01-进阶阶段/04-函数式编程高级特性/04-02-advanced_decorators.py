#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
04-02 高级装饰器
Python魔法学院 - 函数式编程高级特性示例代码
"""

# ========== 高级装饰器 ==========
print("\n" + "=" * 50 + " 高级装饰器 " + "=" * 50)

import functools
import time
from typing import Callable, Any

# 1. 带参数的装饰器
print("1. 带参数的装饰器:")


def repeat(times: int):
    """重复执行装饰器"""

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            results = []
            for i in range(times):
                print(f"执行第{i+1}次:")
                result = func(*args, **kwargs)
                results.append(result)
            return results

        return wrapper

    return decorator


@repeat(3)
def greet(name: str) -> str:
    """打招呼函数"""
    message = f"Hello, {name}!"
    print(f"  {message}")
    return message


print("使用带参数的装饰器:")
results = greet("World")
print(f"所有结果: {results}")

# 2. 多个装饰器的叠加
print("\n2. 多个装饰器的叠加:")


def uppercase(func: Callable) -> Callable:
    """转换为大写"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return str(result).upper()

    return wrapper


def add_prefix(prefix: str):
    """添加前缀"""

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            return f"{prefix}{result}"

        return wrapper

    return decorator


@add_prefix(">>> ")
@uppercase
def get_message(name: str) -> str:
    return f"welcome {name}"


print("多个装饰器叠加:")
message = get_message("Alice")
print(f"结果: {message}")

# 注意：装饰器的执行顺序是从下往上，应用顺序是从上往下
print("\n装饰器执行顺序说明:")
print("装饰器应用顺序: add_prefix(uppercase(get_message))")
print("执行顺序: uppercase -> add_prefix")

# 3. 类装饰器
print("\n3. 类装饰器:")


class CountCalls:
    """统计函数调用次数的类装饰器"""

    def __init__(self, func: Callable):
        self.func = func
        self.call_count = 0
        functools.update_wrapper(self, func)

    def __call__(self, *args, **kwargs):
        self.call_count += 1
        print(f"函数 {self.func.__name__} 已被调用 {self.call_count} 次")
        return self.func(*args, **kwargs)


@CountCalls
def fibonacci(n: int) -> int:
    """计算斐波那契数"""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print("类装饰器示例:")
print(f"fibonacci(5) = {fibonacci(5)}")
print(f"fibonacci(3) = {fibonacci(3)}")

# 4. 装饰器工厂（返回类装饰器的函数）
print("\n4. 装饰器工厂:")


def cached(maxsize: int = 128):
    """带缓存功能的装饰器工厂"""
    cache = {}

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 创建缓存键
            key = (args, tuple(sorted(kwargs.items())))

            if key in cache:
                print(f"缓存命中: {key}")
                return cache[key]

            result = func(*args, **kwargs)
            if len(cache) >= maxsize:
                # 简单的缓存清理策略
                oldest_key = next(iter(cache))
                del cache[oldest_key]

            cache[key] = result
            print(f"计算结果并缓存: {key} -> {result}")
            return result

        return wrapper

    return decorator


@cached(maxsize=3)
def expensive_computation(x: int, y: int = 1) -> int:
    """模拟耗时的计算"""
    time.sleep(0.1)  # 模拟耗时操作
    return x**y + x * y


print("缓存装饰器示例:")
print(expensive_computation(2, 3))  # 首次计算
print(expensive_computation(2, 3))  # 缓存命中
print(expensive_computation(3, 2))  # 新的计算

# 5. 装饰器类（更灵活的类装饰器）
print("\n5. 装饰器类:")


class Profile:
    """性能分析装饰器类"""

    def __init__(self, func: Callable = None, *, precision: int = 4):
        self.func = func
        self.precision = precision
        self.call_stats = []

        if func is not None:
            functools.update_wrapper(self, func)

    def __call__(self, *args, **kwargs):
        if self.func is None:
            # 用作装饰器工厂
            return Profile(precision=self.precision)

        start_time = time.perf_counter()
        try:
            result = self.func(*args, **kwargs)
            return result
        finally:
            end_time = time.perf_counter()
            duration = end_time - start_time

            stat = {
                "function": self.func.__name__,
                "duration": duration,
                "args": len(args),
                "kwargs": len(kwargs),
            }
            self.call_stats.append(stat)

            print(
                f"函数 {self.func.__name__} 执行时间: {duration:.{self.precision}f}秒"
            )

    def get_stats(self):
        """获取统计信息"""
        return self.call_stats


# 作为普通装饰器使用
@Profile
def slow_function(n: int) -> int:
    time.sleep(0.05 * n)
    return n**2


# 作为装饰器工厂使用
@Profile(precision=2)
def another_slow_function(n: int) -> str:
    time.sleep(0.03 * n)
    return f"Result: {n * 3}"


print("性能分析装饰器:")
slow_function(3)
another_slow_function(2)
slow_function(1)

# 6. 上下文相关的装饰器
print("\n6. 上下文相关的装饰器:")


def requires_permission(permission: str):
    """权限检查装饰器"""

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 模拟获取当前用户权限
            current_permissions = getattr(
                wrapper, "_current_permissions", set()
            )

            if permission not in current_permissions:
                raise PermissionError(f"需要权限: {permission}")

            return func(*args, **kwargs)

        # 添加设置权限的方法
        def set_permissions(perms):
            wrapper._current_permissions = set(perms)
            return wrapper

        wrapper.set_permissions = set_permissions
        return wrapper

    return decorator


@requires_permission("admin")
def delete_user(user_id: int) -> str:
    return f"用户 {user_id} 已删除"


@requires_permission("write")
def update_user(user_id: int, data: dict) -> str:
    return f"用户 {user_id} 已更新: {data}"


print("权限检查装饰器:")
try:
    # 设置权限并测试
    delete_user.set_permissions(["read", "write"])
    delete_user(123)
except PermissionError as e:
    print(f"权限错误: {e}")

try:
    delete_user.set_permissions(["admin", "write"])
    result = delete_user(123)
    print(f"成功: {result}")
except PermissionError as e:
    print(f"权限错误: {e}")

# 7. 装饰器的实际应用模式
print("\n7. 装饰器的实际应用模式:")

# 注册模式
registry = {}


def register(name: str):
    """注册装饰器"""

    def decorator(func: Callable) -> Callable:
        registry[name] = func
        print(f"已注册函数: {name} -> {func.__name__}")
        return func

    return decorator


@register("calculator.add")
def add(a, b):
    return a + b


@register("calculator.multiply")
def multiply(a, b):
    return a * b


print(f"注册表内容: {list(registry.keys())}")

# 插件模式
plugins = []


def plugin(func: Callable) -> Callable:
    """插件装饰器"""
    plugins.append(func)
    print(f"已加载插件: {func.__name__}")
    return func


@plugin
def logging_plugin(data):
    print(f"[LOG] 处理数据: {data}")
    return data


@plugin
def validation_plugin(data):
    if not isinstance(data, dict):
        raise ValueError("数据必须是字典")
    print(f"[VALIDATION] 数据验证通过")
    return data


def process_data(data):
    """使用所有插件处理数据"""
    result = data
    for plugin_func in plugins:
        result = plugin_func(result)
    return result


print("\n插件系统:")
try:
    result = process_data({"name": "test", "value": 123})
    print(f"处理结果: {result}")
except ValueError as e:
    print(f"验证失败: {e}")

print("\n" + "=" * 30 + " 高级装饰器最佳实践 " + "=" * 30)
print("1. 使用functools.wraps保留原始函数的元信息")
print("2. 支持装饰器工厂模式以接受参数")
print("3. 使用类装饰器实现复杂逻辑")
print("4. 合理组合多个装饰器")
print("5. 考虑装饰器的执行顺序")
print("6. 提供撤销或配置装饰器行为的方法")
print("7. 编写可测试和可维护的装饰器代码")
