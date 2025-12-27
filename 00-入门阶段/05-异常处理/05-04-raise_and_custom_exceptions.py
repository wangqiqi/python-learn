# -*- coding: utf-8 -*-
"""🚀 主动抛出异常与自定义异常魔法

学习目标：
- 掌握使用raise语句主动抛出异常
- 理解如何创建自定义异常类
- 学习构建异常层次结构

学徒注意事项：
- 学会在适当的时机主动抛出异常
- 理解如何设计有意义的自定义异常
- 练习创建和使用异常层次结构"""

import time


# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python异常处理魔法学院！")
    for i in range(5):
        print("✨ " * (i + 1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")

    print(
        "🧙‍♂️ 今天我们将学习更高级的异常处理魔法：\n主动抛出异常和创建你自己的专属魔法异常！\n"
    )


show_magic_intro()

print("===== 🚀 主动抛出异常魔法 =====")
print("高级魔法师还可以主动抛出异常，就像主动释放魔法能量一样！\n")

# 示例7：主动抛出异常
print("📜 正在学习'主动防护'魔法...")


def magical_divide(a, b):
    """一个带有魔法防护的除法函数"""
    if b == 0:
        # 主动抛出异常，就像释放一个防护魔法
        raise ZeroDivisionError("⚠️ 魔法警告：除数不能为零！这会导致魔法爆炸！")
    return a / b


try:
    # 尝试用魔法除法函数
    result = magical_divide(10, 0)  # 这里会触发主动抛出的异常
except ZeroDivisionError as e:
    print(f"🛡️ 捕获到主动抛出的魔法异常：{e}")

print("\n===== 🎭 自定义异常魔法 =====")
print(
    "最强大的魔法师可以创造自己独特的异常类型，就像创造自己的专属魔法一样！\n"
)

# 示例8：自定义异常
print("📜 正在创造'专属魔法异常'...")


class MagicError(Exception):
    """所有魔法异常的基类"""

    pass


class DarkMagicError(MagicError):
    """处理黑魔法的异常"""

    pass


class LightMagicError(MagicError):
    """处理光魔法的异常"""

    pass


class BalanceError(MagicError):
    """处理魔法平衡的异常"""

    def __init__(self, magic_type, message):
        self.magic_type = magic_type
        super().__init__(message)


def check_magic_balance(magic_type, power_level):
    """检查魔法的平衡状态"""
    if magic_type == "dark" and power_level > 100:
        raise DarkMagicError(
            f"🌑 黑魔法过于强大！当前魔力值：{power_level}，超过了安全限制！"
        )
    elif magic_type == "light" and power_level < 50:
        raise LightMagicError(
            f"☀️ 光魔法过于微弱！当前魔力值：{power_level}，需要补充能量！"
        )
    elif abs(power_level - 75) > 30:
        raise BalanceError(
            magic_type,
            f"⚖️ 魔法能量失衡！当前魔力值：{power_level}，请保持在45-105之间。",
        )
    else:
        print(f"✨ 魔法平衡良好！{magic_type}魔法，魔力值：{power_level}")


try:
    print("\n🧪 测试黑魔法：")
    check_magic_balance("dark", 150)
except DarkMagicError as e:
    print(f"🛡️ 捕获到黑魔法异常：{e}")

try:
    print("\n🧪 测试光魔法：")
    check_magic_balance("light", 30)
except LightMagicError as e:
    print(f"🛡️ 捕获到光魔法异常：{e}")

try:
    print("\n🧪 测试魔法平衡：")
    check_magic_balance("neutral", 20)
except BalanceError as e:
    print(f"🛡️ 捕获到魔法平衡异常 ({e.magic_type}): {e}")

try:
    print("\n🧪 测试正常魔法：")
    check_magic_balance("neutral", 80)
except MagicError as e:
    print(f"🛡️ 捕获到魔法异常：{e}")

print("\n🏆 高级魔法总结：")
print("- 使用raise语句可以主动抛出异常")
print("- 可以创建自定义异常类，继承自Exception或其子类")
print("- 自定义异常可以有自己的属性和方法")
print("- 可以创建异常层次结构，便于分类处理不同类型的异常")
