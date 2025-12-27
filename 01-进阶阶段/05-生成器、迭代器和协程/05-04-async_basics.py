#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
05-04 异步编程初步
Python魔法学院 - 生成器、迭代器和协程示例代码
"""

# ========== 异步编程初步 ==========
print("\n" + "=" * 50 + " 异步编程初步 " + "=" * 50)

# 1. 同步vs异步编程
print("1. 同步vs异步编程:")

print(
    """
同步编程（Synchronous）：
- 任务按顺序执行
- 一个任务完成后再执行下一个
- 简单直观，但可能效率低下
- 阻塞等待I/O操作

异步编程（Asynchronous）：
- 任务可以并发执行
- 不等待I/O操作完成
- 高效利用系统资源
- 代码复杂度较高
- 需要处理并发和同步问题
"""
)

import time
from concurrent.futures import ThreadPoolExecutor
import asyncio
import threading

# 2. 异步编程的基本概念
print("\n2. 异步编程的基本概念:")

print(
    """
关键概念：
- 协程（Coroutine）：可以暂停和恢复的函数
- 事件循环（Event Loop）：管理协程执行的调度器
- 异步函数（async def）：定义协程的语法
- await：暂停协程等待异步操作完成的语法
- Future/Task：表示异步操作结果的对象
"""
)

# 3. 同步版本的示例
print("\n3. 同步版本的示例:")


def sync_download_file(filename, delay):
    """同步下载文件（模拟）"""
    print(f"开始下载 {filename}...")
    time.sleep(delay)  # 模拟网络延迟
    print(f"{filename} 下载完成")
    return f"{filename} 内容"


def sync_process_files():
    """同步处理多个文件"""
    start_time = time.time()

    files = [("file1.txt", 1), ("file2.txt", 2), ("file3.txt", 1.5)]

    results = []
    for filename, delay in files:
        result = sync_download_file(filename, delay)
        results.append(result)

    end_time = time.time()
    print(f"同步处理耗时: {end_time - start_time:.2f}秒")
    return results


print("同步处理:")
sync_results = sync_process_files()

# 4. 异步版本的示例
print("\n4. 异步版本的示例:")


async def async_download_file(filename, delay):
    """异步下载文件"""
    print(f"开始下载 {filename}...")
    await asyncio.sleep(delay)  # 异步等待，不阻塞
    print(f"{filename} 下载完成")
    return f"{filename} 内容"


async def async_process_files():
    """异步处理多个文件"""
    start_time = time.time()

    files = [("file1.txt", 1), ("file2.txt", 2), ("file3.txt", 1.5)]

    # 创建任务列表
    tasks = [async_download_file(filename, delay) for filename, delay in files]

    # 并发执行所有任务
    results = await asyncio.gather(*tasks)

    end_time = time.time()
    print(f"异步处理耗时: {end_time - start_time:.2f}秒")
    return results


print("\n异步处理:")
async_results = asyncio.run(async_process_files())

print(f"结果一致: {sync_results == async_results}")

# 5. async/await语法详解
print("\n5. async/await语法详解:")


async def simple_coroutine():
    """简单的协程示例"""
    print("协程开始执行")
    await asyncio.sleep(1)  # 异步等待
    print("协程执行完成")
    return "协程结果"


async def demonstrate_async_await():
    """演示async/await语法"""
    print("1. 调用协程但不等待:")
    coroutine = simple_coroutine()
    print(f"协程对象: {coroutine}")

    print("\n2. 使用await等待协程完成:")
    result = await coroutine
    print(f"协程结果: {result}")

    print("\n3. 直接await协程函数:")
    result2 = await simple_coroutine()
    print(f"直接调用结果: {result2}")


# 运行演示
asyncio.run(demonstrate_async_await())

# 6. 任务和并发
print("\n6. 任务和并发:")


async def worker(worker_id, delay):
    """工作协程"""
    print(f"Worker {worker_id} 开始工作")
    await asyncio.sleep(delay)
    print(f"Worker {worker_id} 完成工作")
    return f"Worker {worker_id} 结果"


async def demonstrate_tasks():
    """演示任务并发"""
    print("创建多个并发任务:")

    # 方法1：使用asyncio.gather
    print("\n方法1: asyncio.gather")
    results1 = await asyncio.gather(worker(1, 1), worker(2, 2), worker(3, 1.5))
    print(f"gather结果: {results1}")

    # 方法2：创建Task对象
    print("\n方法2: asyncio.create_task")
    task1 = asyncio.create_task(worker(4, 1))
    task2 = asyncio.create_task(worker(5, 1.5))
    task3 = asyncio.create_task(worker(6, 2))

    results2 = await asyncio.gather(task1, task2, task3)
    print(f"Task结果: {results2}")

    # 方法3：手动管理任务
    print("\n方法3: 手动管理")
    tasks = []
    for i in range(3):
        task = asyncio.create_task(worker(f"A{i+1}", 1 + i * 0.5))
        tasks.append(task)

    # 逐个等待任务完成
    manual_results = []
    for task in tasks:
        result = await task
        manual_results.append(result)

    print(f"手动管理结果: {manual_results}")


asyncio.run(demonstrate_tasks())

# 7. 异步I/O操作
print("\n7. 异步I/O操作:")

import aiofiles
import os


async def async_file_operations():
    """异步文件操作示例"""
    filename = "async_test.txt"
    content = "这是异步写入的文件内容\n包含多行文本\n用于测试异步I/O操作"

    try:
        # 异步写入文件
        print("异步写入文件...")
        async with aiofiles.open(filename, "w", encoding="utf-8") as f:
            await f.write(content)
        print("文件写入完成")

        # 异步读取文件
        print("异步读取文件...")
        async with aiofiles.open(filename, "r", encoding="utf-8") as f:
            read_content = await f.read()
        print("文件读取完成")
        print(f"读取的内容: {repr(read_content)}")

        # 验证内容一致性
        print(f"内容一致: {content == read_content}")

    except ImportError:
        print("aiofiles未安装，使用标准库模拟异步文件操作")

        # 使用线程池模拟异步文件操作
        def write_file():
            with open(filename, "w", encoding="utf-8") as f:
                time.sleep(0.1)  # 模拟I/O延迟
                f.write(content)

        def read_file():
            with open(filename, "r", encoding="utf-8") as f:
                time.sleep(0.1)  # 模拟I/O延迟
                return f.read()

        # 在线程池中执行
        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, write_file)
        read_content = await loop.run_in_executor(None, read_file)

        print(f"线程池模拟异步结果: {repr(read_content[:50])}...")
    finally:
        # 清理文件
        if os.path.exists(filename):
            os.remove(filename)
            print("清理测试文件")


asyncio.run(async_file_operations())

# 8. 异常处理
print("\n8. 异步编程中的异常处理:")


async def risky_operation(name, should_fail=False):
    """可能失败的操作"""
    print(f"{name} 开始执行")
    await asyncio.sleep(1)

    if should_fail:
        raise ValueError(f"{name} 执行失败")

    print(f"{name} 执行成功")
    return f"{name} 结果"


async def handle_exceptions():
    """处理异步异常"""
    print("测试异常处理:")

    # 单个任务异常处理
    print("\n1. 单个任务异常处理:")
    try:
        result = await risky_operation("Task1", should_fail=True)
        print(f"结果: {result}")
    except ValueError as e:
        print(f"捕获异常: {e}")

    # 多个任务异常处理
    print("\n2. 多个任务异常处理:")
    tasks = [
        risky_operation("TaskA", should_fail=False),
        risky_operation("TaskB", should_fail=True),
        risky_operation("TaskC", should_fail=False),
    ]

    results = await asyncio.gather(*tasks, return_exceptions=True)

    for i, result in enumerate(results):
        if isinstance(result, Exception):
            print(f"Task{i+1} 失败: {result}")
        else:
            print(f"Task{i+1} 成功: {result}")


asyncio.run(handle_exceptions())

# 9. 异步编程的最佳实践
print("\n9. 异步编程的最佳实践:")

best_practices = """
异步编程最佳实践：

1. 合理使用async/await
   - 只有I/O密集型任务才需要异步
   - CPU密集型任务使用线程池或进程池

2. 避免阻塞操作
   - 不要在async函数中使用time.sleep()
   - 使用asyncio.sleep()代替

3. 异常处理
   - 在协程中使用try/except处理异常
   - 使用asyncio.gather的return_exceptions参数

4. 任务管理
   - 使用asyncio.create_task()创建任务
   - 使用asyncio.gather()等待多个任务

5. 资源管理
   - 使用async with进行异步上下文管理
   - 确保异步资源正确清理

6. 性能考虑
   - 避免过度并发（可能导致资源耗尽）
   - 使用信号量控制并发数量
   - 合理设置超时时间

7. 调试技巧
   - 使用asyncio.run()作为程序入口
   - 使用logging记录异步操作
   - 注意任务取消和清理
"""

print(best_practices)

# 10. 异步编程的限制
print("\n10. 异步编程的限制:")

limitations = """
异步编程的限制：

1. 学习曲线陡峭
   - 概念复杂，理解困难
   - 调试相对复杂

2. 代码复杂性增加
   - 需要处理并发和同步问题
   - 错误传播机制不同

3. 适用场景有限
   - 只对I/O密集型任务有效
   - CPU密集型任务效果不佳

4. 生态系统不完善
   - 不是所有库都支持异步
   - 需要选择合适的异步库

5. 性能陷阱
   - 过度并发可能适得其反
   - 上下文切换有开销
"""

print(limitations)

print("\n" + "=" * 30 + " 异步编程初步总结 " + "=" * 30)
print("1. 异步编程适用于I/O密集型任务，提高并发性能")
print("2. async/await是Python异步编程的核心语法")
print("3. asyncio提供了事件循环和任务管理")
print("4. 协程是非阻塞的，可以并发执行")
print("5. 需要注意异常处理和资源管理")
print("6. 异步编程不是万能的，要根据场景选择")
print("7. 合理使用可以显著提高程序性能和响应性")
