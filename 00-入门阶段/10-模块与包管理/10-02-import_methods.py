# -*- coding: utf-8 -*-
"""
魔法主题标题：魔法学院的导入魔法 - Python模块的四种导入方式

学习目标：
- 掌握Python中四种不同的导入方式及其使用场景
- 理解各种导入方式的优缺点和适用情况
- 学会使用__name__和__main__变量控制模块的执行行为

学徒注意事项：
- 重点关注不同导入方式的语法和用法差异
- 练习时注意避免命名冲突问题
- 可尝试在自己的代码中合理运用各种导入方式
"""
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到霍格沃茨魔法学院的导入魔法课堂！\n")
    print("🧙‍♂️ 今天我们将学习四种强大的导入魔法！\n")

    # 炫酷的加载动画
    for i in range(3):
        print("🌟 " * (i + 1) + "正在注入魔力" + "..." * (i + 1))
        time.sleep(0.5)

    print("\n✨ 魔法能量已充满！准备学习四种导入魔法吧！\n")


show_magic_intro()


# 添加延迟的打印函数
def print_with_delay(text, delay=0.5):
    print(text)
    time.sleep(delay)


# 模拟创建一个魔法卷轴模块
class MockSpellbook:
    """模拟魔法卷轴模块"""

    MAGIC_CONSTANT = 3.14159

    @staticmethod
    def greet(name):
        return f"欢迎来到魔法学院，{name}！"

    class Fireball:
        def __init__(self, size):
            self.size = size

        def cast(self):
            return f"你释放了一个{self.size}级火球，造成{MockSpellbook.MAGIC_CONSTANT * self.size}点伤害！"


print_with_delay("\n🔮 四种导入魔法展示\n")

# =======================================================
# 📜 导入方式1：完整导入魔法卷轴
# =======================================================
print_with_delay("\n📜 导入方式1：完整导入魔法卷轴")
print_with_delay("  import my_spellbook")

# 模拟导入模块
my_spellbook = MockSpellbook()

# 测试导入方式1
result = my_spellbook.greet("魔法师学徒")
print_with_delay(f"  使用魔法: {result}")
fireball = my_spellbook.Fireball(3)
print_with_delay(f"  释放魔法: {fireball.cast()}")

# =======================================================
# 📜 导入方式2：从魔法卷轴中导入特定咒语
# =======================================================
print_with_delay("\n📜 导入方式2：从魔法卷轴中导入特定咒语")
print_with_delay("  from my_spellbook import greet, Fireball")


# 模拟从模块导入特定内容
def mock_greet(name):
    return f"欢迎来到魔法学院，{name}！"


class MockFireball:
    def __init__(self, size):
        self.size = size

    def cast(self):
        return (
            f"你释放了一个{self.size}级火球，造成{3.14159 * self.size}点伤害！"
        )


# 测试导入方式2
result = mock_greet("魔法师学徒")
print_with_delay(f"  使用魔法: {result}")
fireball = MockFireball(3)
print_with_delay(f"  释放魔法: {fireball.cast()}")

# =======================================================
# 📜 导入方式3：给魔法卷轴起别名
# =======================================================
print_with_delay("\n📜 导入方式3：给魔法卷轴起别名")
print_with_delay("  import my_spellbook as ms")

# 模拟导入模块并重命名
ms = MockSpellbook()

# 测试导入方式3
result = ms.greet("魔法师学徒")
print_with_delay(f"  使用魔法: {result}")
fireball = ms.Fireball(3)
print_with_delay(f"  释放魔法: {fireball.cast()}")

# =======================================================
# 📜 导入方式4：导入魔法卷轴中的所有内容
# =======================================================
print_with_delay("\n📜 导入方式4：导入魔法卷轴中的所有内容")
print_with_delay("  from my_spellbook import *")
print_with_delay("  # 警告：这种方式可能会导致命名冲突！\n")

# =======================================================
# 🧠 魔法小贴士：__name__ 和 __main__ 的作用
# =======================================================
print_with_delay("\n🧠 魔法小贴士：__name__ 和 __main__ 的作用")
print_with_delay(
    "当我们运行一个模块时，Python会设置一个特殊变量 __name__ = '__main__'"
)
print_with_delay("当我们导入一个模块时，__name__ 会被设置为模块的名称")
print_with_delay("\n这让我们可以在模块中添加这样的代码：")
print_with_delay("  if __name__ == '__main__':")
print_with_delay("      # 当模块被直接运行时执行的代码")
print_with_delay("      # 当模块被导入时不会执行")

print_with_delay("\n🎉 恭喜你掌握了四种强大的导入魔法！\n")

print_with_delay(
    "🧙‍♂️ 记住：选择合适的导入方式可以让你的魔法代码更加清晰、高效！"
)
