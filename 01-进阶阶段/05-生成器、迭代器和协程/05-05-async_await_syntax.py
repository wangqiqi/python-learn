#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
05-05 async/await语法详解
Python魔法学院 - 生成器、迭代器和协程示例代码
"""

# ========== async/await语法详解 ==========
print("\n" + "=" * 50 + " async/await语法详解 " + "=" * 50)

import time
from typing import Awaitable, Coroutine, Any
import asyncio

# 1. async和await的基本语法
print("1. async和await的基本语法:")


async def simple_async_function():
    """最简单的异步函数"""
    print("异步函数开始执行")
    await asyncio.sleep(1)  # 等待1秒
    print("异步函数执行完成")
    return "异步结果"


async def demonstrate_basic_syntax():
    """演示基本语法"""
    print("调用异步函数...")

    # 调用异步函数
    coro = simple_async_function()
    print(f"协程对象: {coro}")

    # 等待协程完成
    result = await coro
    print(f"结果: {result}")


# 运行演示
asyncio.run(demonstrate_basic_syntax())

# 2. async函数的特性
print("\n2. async函数的特性:")


async def async_function_characteristics():
    """演示async函数的特性"""
    print("async函数的特性:")

    # async函数总是返回协程对象
    coro = simple_async_function()
    print(f"async函数返回协程对象: {type(coro)}")

    # 协程对象是可等待对象
    print(f"协程是可等待对象: {hasattr(coro, '__await__')}")

    # 协程必须在事件循环中运行
    print("协程需要在事件循环中运行")

    # 执行协程
    result = await coro
    print(f"协程执行结果: {result}")


asyncio.run(async_function_characteristics())

# 3. await表达式的详细说明
print("\n3. await表达式的详细说明:")


async def explain_await():
    """详细解释await的工作原理"""

    print("await关键字的作用:")
    print("1. 暂停当前协程的执行")
    print("2. 等待可等待对象的完成")
    print("3. 恢复协程执行并返回结果")
    print("4. 如果可等待对象引发异常，会重新引发该异常")

    # await可以等待的类型
    print("\nawait可以等待的对象类型:")

    # 3.1 协程
    print("- 协程 (Coroutine)")
    coro = simple_async_function()
    result1 = await coro
    print(f"等待协程结果: {result1}")

    # 3.2 Future对象
    print("\n- Future对象")
    future = asyncio.Future()
    future.set_result("Future结果")
    result2 = await future
    print(f"等待Future结果: {result2}")

    # 3.3 Task对象
    print("\n- Task对象")
    task = asyncio.create_task(simple_async_function())
    result3 = await task
    print(f"等待Task结果: {result3}")

    # 3.4 asyncio内置函数返回的可等待对象
    print("\n- asyncio内置函数")
    await asyncio.sleep(0.1)  # 等待睡眠完成
    print("等待sleep完成")


asyncio.run(explain_await())

# 4. 异步函数的参数和返回值
print("\n4. 异步函数的参数和返回值:")


async def async_with_parameters(
    name: str, age: int, city: str = "Unknown"
) -> dict:
    """带参数和返回值的异步函数"""
    print(f"处理用户: {name}, 年龄: {age}, 城市: {city}")

    # 模拟异步处理
    await asyncio.sleep(0.5)

    return {
        "name": name,
        "age": age,
        "city": city,
        "processed_at": time.time(),
    }


async def demonstrate_parameters():
    """演示参数传递"""
    print("异步函数参数演示:")

    # 位置参数
    result1 = await async_with_parameters("Alice", 25, "Beijing")
    print(f"位置参数结果: {result1['name']}")

    # 关键字参数
    result2 = await async_with_parameters(name="Bob", age=30, city="Shanghai")
    print(f"关键字参数结果: {result2['city']}")

    # 默认参数
    result3 = await async_with_parameters("Charlie", 35)
    print(f"默认参数结果: {result3['city']}")

    # 混合参数
    result4 = await async_with_parameters("Diana", age=28, city="Guangzhou")
    print(f"混合参数结果: {result4['age']}")


asyncio.run(demonstrate_parameters())

# 5. 异步函数的嵌套调用
print("\n5. 异步函数的嵌套调用:")


async def inner_async_function(value: int) -> str:
    """内部异步函数"""
    await asyncio.sleep(0.2)
    return f"内部处理结果: {value * 2}"


async def middle_async_function(data: list) -> list:
    """中间异步函数"""
    print(f"中间函数处理数据: {data}")

    # 并发调用内部函数
    tasks = [inner_async_function(item) for item in data]
    results = await asyncio.gather(*tasks)

    return results


async def outer_async_function() -> list:
    """外部异步函数"""
    print("外部函数开始")

    # 调用中间函数
    data = [1, 2, 3, 4, 5]
    results = await middle_async_function(data)

    print("外部函数完成")
    return results


async def demonstrate_nesting():
    """演示嵌套调用"""
    print("异步函数嵌套调用演示:")

    final_result = await outer_async_function()
    print(f"最终结果: {final_result}")


asyncio.run(demonstrate_nesting())

# 6. async函数的错误处理
print("\n6. async函数的错误处理:")


async def failing_async_function(should_fail: bool = False) -> str:
    """可能失败的异步函数"""
    await asyncio.sleep(0.3)

    if should_fail:
        raise ValueError("异步函数执行失败")

    return "异步函数执行成功"


async def demonstrate_error_handling():
    """演示错误处理"""
    print("异步函数错误处理演示:")

    # 6.1 在await处捕获异常
    print("\n1. 在await处捕获异常:")
    try:
        result = await failing_async_function(should_fail=True)
        print(f"成功: {result}")
    except ValueError as e:
        print(f"捕获异常: {e}")

    # 6.2 正常执行
    print("\n2. 正常执行:")
    try:
        result = await failing_async_function(should_fail=False)
        print(f"成功: {result}")
    except ValueError as e:
        print(f"异常: {e}")

    # 6.3 多个协程的异常处理
    print("\n3. 多个协程的异常处理:")
    tasks = [
        failing_async_function(False),
        failing_async_function(True),
        failing_async_function(False),
        failing_async_function(True),
    ]

    # 使用return_exceptions=True来处理异常
    results = await asyncio.gather(*tasks, return_exceptions=True)

    for i, result in enumerate(results):
        if isinstance(result, Exception):
            print(f"任务 {i+1} 失败: {result}")
        else:
            print(f"任务 {i+1} 成功: {result}")


asyncio.run(demonstrate_error_handling())

# 7. async函数的执行顺序
print("\n7. async函数的执行顺序:")


async def print_with_delay(message: str, delay: float):
    """带延迟的打印函数"""
    print(f"开始: {message}")
    await asyncio.sleep(delay)
    print(f"结束: {message}")
    return message


async def demonstrate_execution_order():
    """演示执行顺序"""
    print("执行顺序演示:")
    print("注意观察打印的顺序，理解异步执行")

    # 顺序执行（串行）
    print("\n1. 顺序执行:")
    await print_with_delay("任务A", 0.5)
    await print_with_delay("任务B", 0.5)
    await print_with_delay("任务C", 0.5)

    # 并发执行
    print("\n2. 并发执行:")
    await asyncio.gather(
        print_with_delay("任务X", 0.5),
        print_with_delay("任务Y", 0.5),
        print_with_delay("任务Z", 0.5),
    )

    # 混合执行
    print("\n3. 混合执行:")
    # 先并发执行两个任务
    await asyncio.gather(
        print_with_delay("并发任务1", 0.3), print_with_delay("并发任务2", 0.3)
    )
    # 再顺序执行一个任务
    await print_with_delay("顺序任务", 0.2)


asyncio.run(demonstrate_execution_order())

# 8. async函数的类型注解
print("\n8. async函数的类型注解:")

from typing import Awaitable, Coroutine


async def typed_async_function(x: int, y: str) -> dict:
    """带类型注解的异步函数"""
    await asyncio.sleep(0.1)
    return {"x": x, "y": y, "result": f"{x}-{y}"}


async def demonstrate_typing():
    """演示类型注解"""
    print("类型注解演示:")

    # 调用带类型注解的函数
    result = await typed_async_function(42, "hello")
    print(f"结果: {result}")

    # 检查返回类型
    coro = typed_async_function(1, "test")
    print(f"协程类型: {type(coro)}")
    print(f"协程是Coroutine: {isinstance(coro, Coroutine)}")
    print(f"协程是Awaitable: {isinstance(coro, Awaitable)}")


asyncio.run(demonstrate_typing())

# 9. async函数的限制
print("\n9. async函数的限制:")

print("async函数的限制:")
print("1. async函数只能在其他async函数中调用（通过await）")
print("2. async函数不能在同步代码中直接调用")
print("3. async函数不能使用yield（与生成器冲突）")
print("4. async函数的参数和返回值处理与普通函数相同")


async def demonstrate_limitations():
    """演示限制"""
    print("\n演示async函数的限制:")

    # 正确的方式：在async函数中await
    print("正确方式:")
    result = await simple_async_function()
    print(f"结果: {result}")

    # 错误的方式：不能在同步代码中await
    print("\n注意：不能在同步函数中直接使用await")
    print("这会导致SyntaxError或RuntimeError")


asyncio.run(demonstrate_limitations())

# 10. 实际应用模式
print("\n10. async/await的实际应用模式:")


async def fetch_data_from_api(api_name: str, delay: float) -> dict:
    """模拟API调用"""
    print(f"调用 {api_name} API...")
    await asyncio.sleep(delay)  # 模拟网络延迟
    return {
        "api": api_name,
        "data": f"{api_name} 的响应数据",
        "timestamp": time.time(),
    }


async def process_data_in_parallel():
    """并行处理数据的实际模式"""
    print("实际应用：并行API调用")

    # 模拟调用多个API
    apis = [
        ("用户服务", 0.5),
        ("订单服务", 0.8),
        ("支付服务", 0.3),
        ("库存服务", 0.6),
    ]

    # 创建并发任务
    tasks = [fetch_data_from_api(api, delay) for api, delay in apis]

    # 等待所有任务完成
    start_time = time.time()
    results = await asyncio.gather(*tasks)
    end_time = time.time()

    print(f"\n所有API调用完成，耗时: {end_time - start_time:.2f}秒")

    # 处理结果
    for result in results:
        print(f"✓ {result['api']}: {result['data']}")


async def sequential_vs_concurrent():
    """顺序vs并发对比"""
    print("\n顺序vs并发对比:")

    apis = [("API1", 0.5), ("API2", 0.5), ("API3", 0.5)]

    # 顺序执行
    print("顺序执行:")
    start = time.time()
    results_seq = []
    for api, delay in apis:
        result = await fetch_data_from_api(api, delay)
        results_seq.append(result)
    seq_time = time.time() - start
    print(f"顺序执行耗时: {seq_time:.2f}秒")
    # 并发执行
    print("\n并发执行:")
    start = time.time()
    tasks = [fetch_data_from_api(api, delay) for api, delay in apis]
    results_conc = await asyncio.gather(*tasks)
    conc_time = time.time() - start
    print(f"并发执行耗时: {conc_time:.2f}秒")
    print(
        f"性能提升: {seq_time/conc_time:.1f}倍"
        if conc_time > 0
        else "性能提升: 无法计算"
    )


asyncio.run(process_data_in_parallel())
asyncio.run(sequential_vs_concurrent())

print("\n" + "=" * 30 + " async/await语法详解总结 " + "=" * 30)
print("1. async def定义异步函数，返回协程对象")
print("2. await暂停协程执行，等待异步操作完成")
print("3. 协程通过事件循环并发执行，提高I/O密集型任务性能")
print("4. 可以使用asyncio.gather、asyncio.create_task等进行任务管理")
print("5. 异常处理与同步代码类似，但要考虑并发场景")
print("6. async函数的参数、返回值处理与普通函数相同")
print("7. 适用于I/O密集型任务，不适用于CPU密集型任务")
print("8. 需要正确理解执行顺序和并发模型")
