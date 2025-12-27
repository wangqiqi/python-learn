# -*- coding: utf-8 -*-
"""🧙‍♂️ 初级魔法管家：基础上下文管理器示例

学习目标：
- 理解上下文管理器的基本概念和工作原理
- 掌握使用__enter__和__exit__方法创建自定义上下文管理器
- 能够应用上下文管理器来安全管理魔法资源

学徒注意事项：
- 重点关注__enter__和__exit__方法的实现
- 练习时注意资源的正确打开和关闭
- 可尝试创建不同类型的魔法资源管理器
"""

import time


# 魔法开场动画
def show_magic_intro():
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    print("  🧙‍♂️ 欢迎来到Python魔法学院! 🧙‍♀️")
    print("  📜 今天学习：上下文管理器基础魔法 ")
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    time.sleep(1)


# 清屏函数
def clear_screen():
    # 在不同操作系统上模拟清屏效果
    print("\n" * 5)


# 显示魔法开场动画
show_magic_intro()

# ======================== 初级魔法管家：基础示例 ========================
print("\n🧙‍♂️ 初级魔法增强师 - 基础上下文管理器\n")


# 1. 基本文件管理精灵
class MagicBookKeeper:
    """魔法书管理员：负责安全地管理魔法书资源

    魔法功能：自动处理魔法书的打开和关闭，确保魔法资源不会泄露

    参数：
        book_name: 魔法书的名称
        mode: 打开方式 ('r'读取, 'w'写入等)
    """

    def __init__(self, book_name, mode):
        self.book_name = book_name
        self.mode = mode
        self.book = None

    def __enter__(self):
        print(f"📚 管理员：正在从书架上取下《{self.book_name}》...")
        self.book = open(self.book_name, self.mode)
        return self.book  # 将魔法书交给魔法师使用

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.book:
            print(f"📚 管理员：正在将《{self.book_name}》放回书架...")
            self.book.close()
        # 如果我们想消除魔法事故，可以返回True
        # return True


# 测试基本的魔法书管理员
print("\n🧪 测试1: 基本的魔法书管理员")
# 注意：运行此代码前，请确保当前目录下有'咒语大全.txt'文件
# 如果没有，可以先创建一个
try:
    with MagicBookKeeper("咒语大全.txt", "r") as magic_book:
        spell = magic_book.read()
        print(f"✨ 发现咒语：{spell[:20]}...")
except FileNotFoundError:
    print("⚠️ 魔法警告：'咒语大全.txt'文件不存在，请先创建一个测试文件。")
    # 创建一个示例文件
    with open("咒语大全.txt", "w") as f:
        f.write(
            "火球术: 需要3个火焰符文\n冰冻术: 需要5个水符文\n闪电术: 需要7个雷符文"
        )
    print("✅ 已为您创建示例的'咒语大全.txt'文件。")


# 2. 魔法计时器
class MagicTimer:
    """魔法计时器：负责记录魔法施法的时间

    魔法功能：自动测量魔法施法的开始和结束时间，并计算施法耗时

    参数：
        task_name: 魔法任务的名称
    """

    def __init__(self, task_name):
        self.task_name = task_name
        self.start_time = None

    def __enter__(self):
        print(f"⏱️ 计时精灵：开始为「{self.task_name}」计时...")
        self.start_time = time.time()
        return self  # 将自己交给魔法师使用

    def __exit__(self, exc_type, exc_val, exc_tb):
        end_time = time.time()
        print(
            f"⏱️ 计时精灵：「{self.task_name}」施法完成，耗时: {end_time - self.start_time:.6f} 秒"
        )
        # 如果发生魔法事故，可以在这里记录
        if exc_type:
            print(f"⚠️ 魔法事故：{exc_type.__name__}: {exc_val}")
        # 返回False，不消除魔法事故
        return False


# 测试魔法计时器
print("\n🧪 测试2: 魔法计时器")
with MagicTimer("高级变形术") as timer:
    # 模拟施法过程
    time.sleep(0.5)
    print("🧙‍♂️ 魔法师：正在施展变形术...")

# 运行指南
print("\n📝 运行指南：")
print("1. 这个示例展示了如何创建和使用基本的上下文管理器")
print("2. 魔法书管理员演示了如何安全地管理文件资源")
print("3. 魔法计时器展示了如何使用上下文管理器记录操作时间")
print("4. 尝试修改代码，创建你自己的上下文管理器！")

# 互动小问题
input(
    "\n🧙‍♂️ 魔法师：你已经学会了基础的上下文管理器魔法！按回车键继续探索更高级的魔法..."
)
clear_screen()
