#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
05-02 高级生成器特性
Python魔法学院 - 生成器、迭代器和协程示例代码
"""

# ========== 高级生成器特性 ==========
print("\n" + "=" * 50 + " 高级生成器特性 " + "=" * 50)

# 1. 生成器的send()方法
print("1. 生成器的send()方法:")


def accumulator():
    """累加器生成器，可以接收外部输入"""
    total = 0
    while True:
        value = yield total  # 接收外部发送的值
        if value is not None:
            total += value
        else:
            break


print("send()方法演示:")
gen = accumulator()

# 启动生成器
print(f"初始值: {next(gen)}")

# 发送值进行累加
print(f"累加5: {gen.send(5)}")
print(f"累加3: {gen.send(3)}")
print(f"累加10: {gen.send(10)}")

# 发送None结束生成器
try:
    gen.send(None)
except StopIteration:
    print("生成器已结束")

# 2. 生成器的throw()方法
print("\n2. 生成器的throw()方法:")


def error_handling_generator():
    """可以处理异常的生成器"""
    try:
        while True:
            value = yield "ready"
            print(f"收到值: {value}")
    except ValueError as e:
        print(f"生成器中捕获异常: {e}")
        yield "error_handled"
    except GeneratorExit:
        print("生成器被关闭")
        # 执行清理工作
        print("执行清理工作...")


print("throw()方法演示:")
gen = error_handling_generator()

print(f"启动: {next(gen)}")
print(f"发送数据: {gen.send('hello')}")
print(f"抛出异常: {gen.throw(ValueError('测试异常'))}")

# 关闭生成器
gen.close()

# 3. 生成器的close()方法
print("\n3. 生成器的close()方法:")


def cleanup_generator():
    """演示清理工作的生成器"""
    try:
        count = 0
        while True:
            count += 1
            value = yield f"计数: {count}"
            print(f"收到: {value}")
    finally:
        print("生成器被关闭，正在清理...")
        print("清理完成！")


print("close()方法演示:")
gen = cleanup_generator()

print(next(gen))
print(gen.send("first"))
print(gen.send("second"))

gen.close()  # 关闭生成器，会触发finally块

# 4. 子生成器和委托生成器
print("\n4. 子生成器和委托生成器:")


def sub_generator(name):
    """子生成器"""
    for i in range(3):
        yield f"{name}: {i}"


def delegating_generator():
    """委托生成器，使用yield from"""
    yield "开始委托"

    # 委托给子生成器
    yield from sub_generator("子生成器A")
    yield from sub_generator("子生成器B")

    yield "委托结束"


print("委托生成器演示:")
for item in delegating_generator():
    print(item)

# 5. 生成器的管道模式
print("\n5. 生成器的管道模式:")


def producer():
    """生产者生成器"""
    for i in range(5):
        print(f"生产: {i}")
        yield i


def processor(generator):
    """处理器生成器"""
    for item in generator:
        processed = item * 2
        print(f"处理: {item} -> {processed}")
        yield processed


def consumer(generator):
    """消费者生成器"""
    for item in generator:
        result = item + 10
        print(f"消费: {item} -> {result}")
        yield result


print("生成器管道演示:")
# 创建管道
pipeline = consumer(processor(producer()))

# 消费最终结果
for final_result in pipeline:
    print(f"最终结果: {final_result}")

# 6. 生成器的状态管理
print("\n6. 生成器的状态管理:")


class GeneratorManager:
    """生成器管理器"""

    def __init__(self, generator_func, *args, **kwargs):
        self.generator_func = generator_func
        self.args = args
        self.kwargs = kwargs
        self.generator = None
        self.is_running = False

    def start(self):
        """启动生成器"""
        if self.generator is None:
            self.generator = self.generator_func(*self.args, **self.kwargs)
            self.is_running = True
        return self

    def next(self):
        """获取下一个值"""
        if not self.is_running or self.generator is None:
            raise RuntimeError("生成器未启动")

        try:
            return next(self.generator)
        except StopIteration as e:
            self.is_running = False
            return e.value if hasattr(e, "value") else None

    def send(self, value):
        """发送值给生成器"""
        if not self.is_running or self.generator is None:
            raise RuntimeError("生成器未启动")

        return self.generator.send(value)

    def close(self):
        """关闭生成器"""
        if self.generator:
            self.generator.close()
            self.is_running = False


def stateful_generator():
    """有状态的生成器"""
    state = {"count": 0, "total": 0}

    while True:
        command = yield state.copy()

        if command == "increment":
            state["count"] += 1
            state["total"] += state["count"]
        elif command == "reset":
            state["count"] = 0
            state["total"] = 0
        elif command == "stop":
            break


print("生成器状态管理演示:")
manager = GeneratorManager(stateful_generator).start()

print(f"初始状态: {manager.next()}")

print(f"增量后: {manager.send('increment')}")
print(f"增量后: {manager.send('increment')}")
print(f"增量后: {manager.send('increment')}")

print(f"重置后: {manager.send('reset')}")
print(f"增量后: {manager.send('increment')}")

manager.close()

# 7. 生成器的异常处理
print("\n7. 生成器的异常处理:")


def robust_generator():
    """健壮的生成器，处理各种异常"""
    try:
        count = 0
        while True:
            try:
                value = yield f"当前计数: {count}"

                if value == "error":
                    raise ValueError("用户请求的错误")
                elif value == "stop":
                    break
                elif isinstance(value, int):
                    count += value
                else:
                    count += 1

            except ValueError as e:
                yield f"处理值错误: {e}"
            except TypeError as e:
                yield f"处理类型错误: {e}"

    except GeneratorExit:
        print("生成器正常退出")
    finally:
        print("执行最终清理")


print("异常处理生成器演示:")
gen = robust_generator()

print(f"启动: {next(gen)}")

test_cases = ["normal", 5, "error", "type_error", "stop"]

for case in test_cases:
    if case == "stop":
        gen.close()
        break
    else:
        try:
            result = gen.send(case)
            print(f"发送 '{case}' -> {result}")
        except Exception as e:
            print(f"异常: {e}")

# 8. 生成器的内存效率演示
print("\n8. 生成器的内存效率:")

import sys


def memory_comparison():
    """比较列表和生成器的内存使用"""

    # 使用列表
    big_list = [x**2 for x in range(100000)]
    list_size = sys.getsizeof(big_list)

    # 使用生成器
    big_generator = (x**2 for x in range(100000))
    gen_size = sys.getsizeof(big_generator)

    print(f"列表内存使用: {list_size} bytes")
    print(f"生成器内存使用: {gen_size} bytes")
    print(
        f"内存效率差异: {gen_size/list_size:.1f}"
        if list_size > 0
        else "内存效率差异: 无法计算"
    )
    # 实际使用
    print("使用列表的前10个元素:")
    for i, value in enumerate(big_list[:10]):
        print(f"  {i}: {value}")

    print("使用生成器的前10个元素:")
    for i, value in enumerate(big_generator):
        if i >= 10:
            break
        print(f"  {i}: {value}")


memory_comparison()

print("\n" + "=" * 30 + " 高级生成器特性总结 " + "=" * 30)
print("1. send()方法：向生成器发送值")
print("2. throw()方法：在生成器中引发异常")
print("3. close()方法：关闭生成器并执行清理")
print("4. yield from：委托给子生成器")
print("5. 管道模式：连接多个生成器")
print("6. 状态管理：维护生成器的内部状态")
print("7. 异常处理：在生成器中处理异常")
print("8. 内存效率：生成器比列表更节省内存")
