#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
05-03 协程基础
Python魔法学院 - 生成器、迭代器和协程示例代码
"""

# ========== 协程基础 ==========
print("\n" + "=" * 50 + " 协程基础 " + "=" * 50)

# 1. 协程的概念
print("1. 协程的概念:")

print(
    """
协程（Coroutine）是一种更通用的子程序形式：

传统子程序（函数）：
- 调用时开始执行
- 执行到返回语句或结尾结束
- 每次调用都是独立的

协程：
- 可以暂停执行并保存状态
- 可以从暂停处恢复执行
- 可以在多个入口点恢复执行
- 可以与其他协程协作

协程 vs 生成器：
- 生成器是协程的一种特殊形式
- 所有生成器都是协程，但不是所有协程都是生成器
- 协程更注重协作和状态管理
"""
)

# 2. 简单的协程示例
print("\n2. 简单的协程示例:")


def simple_coroutine():
    """简单的协程"""
    print("协程启动")
    x = yield "协程已准备好"
    print(f"协程收到: {x}")
    y = yield f"处理了 {x}"
    print(f"协程再次收到: {y}")
    return f"协程结束，结果: {x} + {y} = {x + y}"


print("简单协程演示:")
coroutine = simple_coroutine()

# 启动协程
print(f"启动: {next(coroutine)}")

# 发送数据
print(f"发送10: {coroutine.send(10)}")

# 发送更多数据
try:
    result = coroutine.send(20)
    print(f"最终结果: {result}")
except StopIteration as e:
    print(f"协程返回值: {e.value}")

# 3. 协程的状态管理
print("\n3. 协程的状态管理:")


def state_machine_coroutine():
    """状态机协程"""
    state = "INIT"

    while True:
        command = yield f"当前状态: {state}"

        if state == "INIT":
            if command == "start":
                state = "RUNNING"
            elif command == "stop":
                state = "STOPPED"
                break

        elif state == "RUNNING":
            if command == "pause":
                state = "PAUSED"
            elif command == "stop":
                state = "STOPPED"
                break

        elif state == "PAUSED":
            if command == "resume":
                state = "RUNNING"
            elif command == "stop":
                state = "STOPPED"
                break


print("状态机协程演示:")
sm_coroutine = state_machine_coroutine()

print(f"初始: {next(sm_coroutine)}")
print(f"启动: {sm_coroutine.send('start')}")
print(f"暂停: {sm_coroutine.send('pause')}")
print(f"恢复: {sm_coroutine.send('resume')}")
try:
    result = sm_coroutine.send('stop')
    print(f"停止: {result}")
except StopIteration:
    print("停止: 协程已正常结束")

# 4. 协程的异常处理
print("\n4. 协程的异常处理:")


def exception_handling_coroutine():
    """处理异常的协程"""
    try:
        while True:
            try:
                value = yield "准备接收数据"
                if not isinstance(value, (int, float)):
                    raise TypeError(f"期望数字类型，收到 {type(value)}")
                result = value**2
                yield f"{value} 的平方是 {result}"

            except ValueError as e:
                yield f"值错误: {e}"
            except TypeError as e:
                yield f"类型错误: {e}"
            except Exception as e:
                yield f"未知错误: {e}"

    except GeneratorExit:
        print("协程被关闭")
        # 执行清理工作


print("异常处理协程演示:")
eh_coroutine = exception_handling_coroutine()

print(f"启动: {next(eh_coroutine)}")

test_values = [5, "hello", 3.14, [1, 2, 3], 7]

for value in test_values:
    try:
        response = eh_coroutine.send(value)
        print(f"发送 {value}: {response}")
    except Exception as e:
        print(f"发送 {value} 时发生异常: {e}")

eh_coroutine.close()

# 5. 协程的协作
print("\n5. 协程的协作:")


def producer_coroutine(consumer):
    """生产者协程"""
    for i in range(5):
        data = f"数据-{i}"
        print(f"生产者: 生成 {data}")
        response = yield data
        consumer.send(data)
        print(f"生产者: 收到响应 {response}")


def consumer_coroutine():
    """消费者协程"""
    processed_count = 0
    while True:
        data = yield f"已处理 {processed_count} 项数据"
        print(f"消费者: 接收到 {data}")
        # 模拟处理
        processed_count += 1
        print(f"消费者: {data} 处理完成")


print("协程协作演示:")
consumer = consumer_coroutine()
next(consumer)  # 启动消费者

producer = producer_coroutine(consumer)
producer_data = next(producer)  # 启动生产者

# 模拟协作过程
for i in range(3):
    response = f"响应-{i}"
    try:
        producer_data = producer.send(response)
        print(f"协作循环 {i+1}: {producer_data}")
    except StopIteration:
        break

producer.close()
consumer.close()

# 6. 协程的生命周期
print("\n6. 协程的生命周期:")


def lifecycle_coroutine():
    """演示协程生命周期的协程"""
    print("协程: 创建")
    try:
        yield "协程: 启动"
        yield "协程: 运行中"
        yield "协程: 继续运行"
        return "协程: 正常结束"
    except GeneratorExit:
        print("协程: 被关闭")
        # 执行清理工作
        print("协程: 执行清理")
        return "协程: 被强制结束"
    finally:
        print("协程: 最终清理（总是执行）")


print("协程生命周期演示:")

# 正常生命周期
print("\n--- 正常生命周期 ---")
normal_coroutine = lifecycle_coroutine()
print(next(normal_coroutine))
print(normal_coroutine.send(None))
print(normal_coroutine.send(None))

try:
    result = next(normal_coroutine)
    print(result)
except StopIteration as e:
    print(f"返回值: {e.value}")

# 异常生命周期
print("\n--- 异常生命周期 ---")
error_coroutine = lifecycle_coroutine()
print(next(error_coroutine))
error_coroutine.close()  # 强制关闭

# 7. 协程的实际应用模式
print("\n7. 协程的实际应用模式:")


# 事件处理协程
def event_handler():
    """事件处理器协程"""
    events_handled = 0
    event_log = []

    try:
        while True:
            event = yield f"已处理 {events_handled} 个事件"

            if event:
                events_handled += 1
                event_log.append(event)
                print(f"处理事件: {event}")

                # 模拟事件处理逻辑
                if "error" in event.lower():
                    yield f"错误事件已记录: {event}"
                elif "quit" in event.lower():
                    yield "收到退出信号"
                    break
                else:
                    yield f"事件 {event} 处理完成"

    except GeneratorExit:
        print(f"事件处理器关闭，共处理 {events_handled} 个事件")
        print(f"事件日志: {event_log}")


print("\n事件处理协程演示:")
handler = event_handler()
print(f"启动: {next(handler)}")

events = ["用户登录", "数据更新", "错误：网络连接失败", "文件保存", "quit"]

for event in events:
    try:
        response = handler.send(event)
        print(f"响应: {response}")
        if "退出信号" in response:
            break
    except StopIteration:
        break

handler.close()

# 8. 协程的优缺点
print("\n8. 协程的优缺点:")

advantages = """
协程的优点：
1. 轻量级：创建和切换开销小
2. 协作式：主动让出控制权
3. 状态保持：自动保存执行状态
4. 内存效率：使用少量内存
5. 灵活性：可以在任意点暂停和恢复
6. 组合性：可以轻松组合多个协程
"""

disadvantages = """
协程的缺点：
1. 复杂性：理解和调试相对复杂
2. 同步性：同一时间只能有一个协程运行
3. 异常处理：异常可能在多个协程间传播
4. 调试困难：调用栈不如传统函数清晰
5. 学习曲线：概念相对抽象
"""

print(advantages)
print(disadvantages)

print("\n" + "=" * 30 + " 协程基础总结 " + "=" * 30)
print("1. 协程是可以暂停和恢复的函数")
print("2. 使用yield实现协程的基本功能")
print("3. send()方法向协程发送数据")
print("4. throw()和close()处理异常和清理")
print("5. 协程适用于协作式多任务")
print("6. 理解协程的生命周期很重要")
print("7. 协程是异步编程的基础")
