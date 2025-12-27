# -*- coding: utf-8 -*-
"""🧙‍♂️ 魔法学院特殊课程：contextlib高级工具

学习目标：
- 掌握使用ExitStack管理多个上下文管理器
- 理解suppress工具的异常抑制机制
- 学习nullcontext在条件上下文中的应用
- 能够灵活组合这些工具解决实际问题

学徒注意事项：
- 重点关注ExitStack的使用场景和优势
- 练习时注意异常处理的合理性
- 可尝试创建自己的上下文管理器组合
"""

import os
from contextlib import ExitStack, suppress, nullcontext
from contextlib import contextmanager


# 魔法开场动画
def show_magic_intro():
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    print("  🧙‍♂️ 欢迎来到Python魔法学院! 🧙‍♀️")
    print("  📜 今天学习：contextlib高级魔法工具 ")
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    time.sleep(1)


# 清屏函数
def clear_screen():
    # 在不同操作系统上模拟清屏效果
    print("\n" * 5)


# 显示魔法开场动画
# show_magic_intro()  # 已经在上一个文件中显示过了

# ======================== 魔法学院特殊课程：contextlib高级工具 ========================
print("\n🧙‍♂️ 魔法学院特殊课程 - contextlib高级工具\n")

# 1. 多重结界（ExitStack）
print("\n🧪 测试8: 多重结界（ExitStack）")
# 我们需要同时研究多本魔法书
magic_books_list = ["咒语大全.txt", "魔法生物图鉴.txt", "元素魔法入门.txt"]

# 先创建这些测试文件
for book_name in magic_books_list:
    try:
        with open(book_name, "r") as f:
            pass  # 文件已存在，不需要创建
    except FileNotFoundError:
        with open(book_name, "w") as f:
            if book_name == "咒语大全.txt":
                f.write("火球术: 需要3个火焰符文\n冰冻术: 需要5个水符文")
            elif book_name == "魔法生物图鉴.txt":
                f.write(
                    "火凤凰: 火焰属性，会涅槃重生\n水精灵: 水属性，擅长治疗"
                )
            else:
                f.write(
                    "元素魔法基础: 掌握四大元素的平衡\n高级元素融合: 创造新属性"
                )

# 使用ExitStack同时管理多本魔法书
with ExitStack() as magic_bookcase:
    """魔法书架：同时管理多个上下文管理器

    魔法功能：使用ExitStack可以动态管理任意数量的上下文管理器，
    就像一个可以容纳多本魔法书的魔法书架

    示例：
        >>> with ExitStack() as stack:
        ...     files = [stack.enter_context(open(f, 'r')) for f in file_list]
        ...     # 同时操作多个文件
    """
    try:
        # 同时打开所有魔法书
        opened_books = [
            magic_bookcase.enter_context(open(f, "r"))
            for f in magic_books_list
        ]

        # 读取每本书的内容
        for i, book in enumerate(opened_books):
            content = book.readline().strip()
            print(f"📚 《{magic_books_list[i]}》: {content}")
    except Exception as e:
        print(f"⚠️ 魔法事故：{e}")

# 2. 沉默术（suppress）
print("\n🧪 测试9: 沉默术（suppress）")
# 消除除零魔法事故
with suppress(ZeroDivisionError):
    """沉默术：有选择地抑制特定类型的异常

    魔法功能：就像一个沉默魔法，可以让指定类型的错误"消失"而不中断程序

    示例：
        >>> with suppress(ZeroDivisionError):
        ...     result = 1 / 0  # 除零错误会被抑制
        ...     print("这行不会执行")
        >>> print("程序继续执行")
    """
    result = 1 / 0  # 这里会触发除零魔法事故，但会被消除
    print("这行咒语不会生效")

print("✅ 程序继续执行，没有被魔法事故打断")

# 可以同时消除多种类型的魔法事故
with suppress(ZeroDivisionError, ValueError, TypeError):
    # 尝试多种可能的魔法事故
    # 1/0  # 除零错误
    int("不是数字")  # 值错误
    # '魔法' + 123  # 类型错误

print("✅ 多种魔法事故都被成功抑制！")

# 3. 隐形管家（nullcontext）
print("\n🧪 测试10: 隐形管家（nullcontext）")


# 先定义魔法结界函数
@contextmanager
def magic_barrier(barrier_name):
    """魔法结界：创建一个可以保护魔法师的安全屏障"""
    print(f"✨ 正在创建「{barrier_name}」魔法结界...")
    # 准备魔法结界
    try:
        yield "结界已激活"
    finally:
        print(f"✨ 正在关闭「{barrier_name}」魔法结界...")


# 根据条件选择不同的魔法管家
def get_magic_keeper(need_protection):
    """获取魔法管家：根据需要返回不同类型的上下文管理器

    魔法功能：根据安全需求决定是使用真正的魔法结界还是隐形管家

    参数：
        need_protection: 是否需要保护结界

    返回：
        上下文管理器对象（魔法结界或隐形管家）

    示例：
        >>> with get_magic_keeper(need_protection=True):
        ...     print("在结界内安全施法")
        >>> with get_magic_keeper(need_protection=False):
        ...     print("没有结界保护")
    """
    if need_protection:
        return magic_barrier("安全防护")  # 使用真正的防护结界
    else:
        return nullcontext()  # 使用隐形管家，什么都不做


# 测试隐形管家
print("\n情况1: 需要防护")
with get_magic_keeper(need_protection=True):
    print("🧙‍♂️ 魔法师：在防护结界内施法")

print("\n情况2: 不需要防护")
with get_magic_keeper(need_protection=False):
    print("🧙‍♂️ 魔法师：没有结界保护，小心施法")

# 运行指南
print("\n📝 运行指南：")
print("1. 这个示例展示了contextlib模块提供的高级工具")
print("2. ExitStack展示了如何同时管理多个上下文管理器")
print("3. suppress展示了如何有选择地抑制特定类型的异常")
print("4. nullcontext展示了如何在不需要实际上下文管理时提供空实现")
print("5. 尝试在你的代码中应用这些高级工具来简化资源管理！")

# 互动小问题
input(
    "\n🧙‍♂️ 魔法师：contextlib的高级工具让上下文管理变得更加灵活！按回车键继续探索最后一个魔法..."
)
clear_screen()
