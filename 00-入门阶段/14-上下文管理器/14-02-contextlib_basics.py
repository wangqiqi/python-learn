# -*- coding: utf-8 -*-
"""🧙‍♂️ 中级魔法符文师：contextlib基础示例

学习目标：
- 掌握使用@contextmanager装饰器创建简洁的上下文管理器
- 理解生成器函数在上下文管理器中的应用
- 学习如何通过yield传递魔法状态和返回值

学徒注意事项：
- 重点关注@contextmanager装饰器的使用方式
- 练习时注意try-finally结构的正确使用
- 可尝试创建不同类型的带返回值的上下文管理器
"""

import time
from contextlib import contextmanager


# 魔法开场动画
def show_magic_intro():
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    print("  🧙‍♂️ 欢迎来到Python魔法学院! 🧙‍♀️")
    print("  📜 今天学习：contextlib模块高级魔法 ")
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    time.sleep(1)


# 清屏函数
def clear_screen():
    # 在不同操作系统上模拟清屏效果
    print("\n" * 5)


# 显示魔法开场动画
# show_magic_intro()  # 已经在上一个文件中显示过了

# ======================== 中级魔法符文师：contextlib模块 ========================
print("\n🧙‍♂️ 中级魔法符文师 - 使用contextlib模块\n")


# 1. 快速计时器（基于contextlib）
@contextmanager
def quick_timer(task_name):
    """快速魔法计时器：使用contextlib简化的计时器实现

    魔法功能：记录魔法施法时间，比传统类实现更加简洁

    参数：
        task_name: 魔法任务的名称

    示例：
        >>> with quick_timer('火球术'):
        ...     # 执行魔法操作
        ...     time.sleep(0.3)
        ...     print('🧙‍♂️ 魔法师：发射火球！🔥')
    """
    print(f"⏱️ 迷你计时精灵：开始为「{task_name}」计时...")
    start_time = time.time()

    try:
        yield  # 将控制权交给魔法师
    except Exception as e:
        print(f"⚠️ 魔法事故：{type(e).__name__}: {e}")
        raise  # 重新引发魔法事故
    finally:
        end_time = time.time()
        print(
            f"⏱️ 迷你计时精灵：「{task_name}」施法完成，耗时: {end_time - start_time:.6f} 秒"
        )


# 测试快速计时器
print("\n🧪 测试3: 快速计时器")
with quick_timer("火球术"):
    # 模拟施法
    time.sleep(0.3)
    print("🧙‍♂️ 魔法师：发射火球！🔥")


# 2. 魔法结界（带返回值的上下文管理器）
@contextmanager
def magic_barrier(barrier_name):
    """魔法结界：创建一个带返回值的上下文管理器

    魔法功能：创建一个安全的魔法空间，并向魔法师反馈当前结界状态

    参数：
        barrier_name: 结界的名称

    返回：
        结界的激活状态

    示例：
        >>> with magic_barrier('防护结界') as status:
        ...     print(f'🛡️ 当前状态: {status}')
        ...     # 在结界内安全地施展魔法
    """
    print(f"✨ 正在创建「{barrier_name}」魔法结界...")
    # 准备魔法结界
    try:
        yield "结界已激活"  # 将魔法状态传递给魔法师
    finally:
        print(f"✨ 正在关闭「{barrier_name}」魔法结界...")
        # 清理魔法残余能量


# 测试魔法结界
print("\n🧪 测试4: 魔法结界")
with magic_barrier("防护结界") as status:
    print(f"🛡️ 当前状态: {status}")
    # 在结界内安全地施展魔法
    time.sleep(0.2)
    print("🧙‍♂️ 魔法师：在结界内施法非常安全！")

# 运行指南
print("\n📝 运行指南：")
print("1. 这个示例展示了如何使用@contextmanager装饰器创建上下文管理器")
print("2. 快速计时器展示了如何简化之前的魔法计时器实现")
print("3. 魔法结界展示了如何通过yield向with语句传递返回值")
print("4. 尝试创建自己的@contextmanager装饰的上下文管理器！")

# 互动小问题
input(
    "\n🧙‍♂️ 魔法师：contextlib模块让创建上下文管理器变得更加简单！按回车键继续探索更高级的魔法..."
)
clear_screen()
