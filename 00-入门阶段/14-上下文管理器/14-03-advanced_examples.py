# -*- coding: utf-8 -*-
"""🧙‍♂️ 高级魔法记忆大师：上下文管理器的高级应用

学习目标：
- 掌握上下文管理器在复杂场景中的应用
- 理解线程安全上下文管理器的实现
- 学习如何与数据库交互并确保资源正确释放
- 掌握动态环境变量管理技巧

学徒注意事项：
- 重点关注线程安全和资源管理的实现方式
- 练习时注意异常处理和资源清理
- 可尝试创建自己的高级上下文管理器组合
"""

import os
import time
from contextlib import contextmanager
import sqlite3
import threading


# 魔法开场动画
def show_magic_intro():
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    print("  🧙‍♂️ 欢迎来到Python魔法学院! 🧙‍♀️")
    print("  📜 今天学习：上下文管理器高级应用 ")
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    time.sleep(1)


# 清屏函数
def clear_screen():
    # 在不同操作系统上模拟清屏效果
    print("\n" * 5)


# 显示魔法开场动画
# show_magic_intro()  # 已经在上一个文件中显示过了

# ======================== 高级魔法记忆大师：复杂应用 ========================
print("\n🧙‍♂️ 高级魔法记忆大师 - 上下文管理器的高级应用\n")

# 1. 魔法宝库锁（线程安全）
print("\n🧪 测试5: 魔法宝库锁")
magic_treasure_lock = threading.Lock()
shared_magic_resources = []


@contextmanager
def treasure_guard():
    """魔法宝库守卫：确保多魔法师同时访问宝库时的安全

    魔法功能：使用线程锁保证共享资源访问的线程安全性
    防止多魔法师同时取出同一颗魔法水晶

    示例：
        >>> with treasure_guard():
        ...     # 安全地访问共享资源
        ...     shared_magic_resources.append('新的魔法物品')
    """
    print("🔒 宝库守卫：正在开启魔法宝库...")
    with magic_treasure_lock:
        try:
            yield
        finally:
            print("🔒 宝库守卫：已关闭魔法宝库，确保安全！")


# 模拟多个魔法师访问宝库
def wizard_assistant(assistant_id):
    """魔法助手：模拟多个魔法师同时访问魔法宝库的场景"""
    with treasure_guard():
        shared_magic_resources.append(f"魔法水晶-{assistant_id}")
        print(f"🧙‍♂️ 助手{assistant_id}：已获取一颗魔法水晶")
        time.sleep(0.1)  # 模拟处理时间


# 创建并启动多个助手
assistants = [
    threading.Thread(target=wizard_assistant, args=(i,)) for i in range(3)
]
for assistant in assistants:
    assistant.start()

# 等待所有助手完成
for assistant in assistants:
    assistant.join()

print(f"💎 宝库中的资源：{shared_magic_resources}")

# 2. 魔法生物数据库
print("\n🧪 测试6: 魔法生物数据库")
# 创建一个临时的魔法生物数据库
with sqlite3.connect(":memory:") as magic_connection:
    magic_recorder = magic_connection.cursor()

    # 创建魔法生物注册表
    magic_recorder.execute(
        """CREATE TABLE IF NOT EXISTS 魔法生物 
                     (id INTEGER PRIMARY KEY, 名称 TEXT, 类型 TEXT, 魔力值 INTEGER)"""
    )
    print("📝 魔法记录师：已创建魔法生物注册表")

    # 记录新发现的魔法生物
    magic_recorder.execute(
        "INSERT INTO 魔法生物 (名称, 类型, 魔力值) VALUES (?, ?, ?)",
        ("火凤凰", "飞行", 999),
    )
    magic_recorder.execute(
        "INSERT INTO 魔法生物 (名称, 类型, 魔力值) VALUES (?, ?, ?)",
        ("水精灵", "元素", 750),
    )
    magic_recorder.execute(
        "INSERT INTO 魔法生物 (名称, 类型, 魔力值) VALUES (?, ?, ?)",
        ("土巨人", "元素", 850),
    )

    # 提交魔法记录
    magic_connection.commit()
    print("✅ 魔法记录师：已记录3种魔法生物")

    # 查询魔法生物
    magic_recorder.execute("SELECT * FROM 魔法生物")
    creature_list = magic_recorder.fetchall()

    print("🐉 魔法生物清单：")
    for creature in creature_list:
        print(
            f"   ID: {creature[0]}, 名称: {creature[1]}, 类型: {creature[2]}, 魔力值: {creature[3]}"
        )

# 3. 环境变量魔法师
print("\n🧪 测试7: 环境变量魔法师")


def change_magic_environment(var_name, var_value):
    """环境变量魔法师：临时改变魔法环境变量，并在结束后自动恢复

    魔法功能：动态调整魔法环境参数，确保试验后自动恢复原状

    参数：
        var_name: 要更改的环境变量名称
        var_value: 新的环境变量值

    示例：
        >>> with change_magic_environment('MAGIC_POWER', '9999'):
        ...     # 在这里使用增强的魔法能量
        ...     print(f'当前魔法能量: {os.environ.get("MAGIC_POWER")}')
    """

    @contextmanager
    def magic_environment():
        original_value = os.environ.get(var_name)
        os.environ[var_name] = var_value
        print(f"🌍 环境法师：已将{var_name}设置为{var_value}")
        try:
            yield
        finally:
            if original_value is None:
                del os.environ[var_name]
                print(f"🌍 环境法师：已删除临时环境变量{var_name}")
            else:
                os.environ[var_name] = original_value
                print(f"🌍 环境法师：已恢复{var_name}为{original_value}")

    return magic_environment()


# 使用魔法环境
print(f'🔮 魔法能量初始值: {os.environ.get("MAGIC_POWER")}')
with change_magic_environment("MAGIC_POWER", "9999"):
    print(f'💥 增强魔法能量: {os.environ.get("MAGIC_POWER")}')
    # 这里可以施展需要高魔法能量的咒语
print(f'🔮 恢复魔法能量: {os.environ.get("MAGIC_POWER")}')

# 运行指南
print("\n📝 运行指南：")
print("1. 这个示例展示了上下文管理器在复杂场景中的应用")
print("2. 魔法宝库锁展示了如何使用上下文管理器确保线程安全")
print("3. 魔法生物数据库展示了如何与SQLite数据库交互")
print("4. 环境变量魔法师展示了如何临时更改环境变量")
print("5. 尝试将这些技术应用到你自己的项目中！")

# 互动小问题
input(
    "\n🧙‍♂️ 魔法师：上下文管理器的高级应用让我们可以处理更复杂的魔法场景！按回车键继续探索..."
)
clear_screen()
