# -*- coding: utf-8 -*-
"""
魔法主题标题：魔法学院的魔法卷轴 - 模块的基本概念与使用

学习目标：
- 掌握Python模块的基本概念和创建方法
- 理解模块在代码组织和重用中的重要作用
- 学会创建和使用简单的Python模块

学徒注意事项：
- 重点关注模块的创建和导入机制
- 练习时注意变量、函数和类在模块中的组织方式
- 可尝试创建自己的魔法模块来封装常用功能
"""
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到霍格沃茨魔法学院的编程分院！\n")
    print("🧙‍♂️ 正在打开魔法卷轴...\n")

    # 炫酷的加载动画
    for i in range(3):
        print("🌟 " * (i + 1) + "正在注入魔力" + "..." * (i + 1))
        time.sleep(0.5)

    print("\n✨ 魔法卷轴已激活！让我们开始学习模块的神奇魔法吧！\n")


show_magic_intro()

# =======================================================
# 📜 第一部分：魔法卷轴（模块）的基本概念
# =======================================================
print("📜 第一部分：魔法卷轴（模块）的基本概念\n")

print("在魔法世界中，魔法卷轴是记载魔法咒语的重要媒介。")
print("在Python中，模块就是我们的魔法卷轴！一个.py文件就是一个模块！\n")

# 模拟创建一个魔法卷轴
print("🎯 让我们创建一个简单的魔法卷轴 'my_spellbook.py'...\n")

# 定义魔法卷轴内容
spellbook_content = """# my_spellbook.py - 魔法师的基础咒语书

# 定义魔法水晶（变量）
MAGIC_CONSTANT = 3.14159
MAGIC_WORDS = "Abracadabra!"

# 记录问候咒语（函数）
def greet(name):
    # 向指定的人施展友好问候咒
    return f"欢迎来到魔法学院，{name}！"

# 定义火球魔法（类）
class Fireball:
    # 火球魔法类
    def __init__(self, size):
        self.size = size
    
    def cast(self):
        # 施展火球魔法
        return f"你释放了一个{self.size}级火球！"
"""

# 展示魔法卷轴内容
print("📜 魔法卷轴内容：")
print(spellbook_content)
print()

print("🎉 恭喜你完成了模块基本概念的学习！\n")

# 炫酷的结束动画
for i in range(3, 0, -1):
    print("🌟 " * i + "魔法卷轴即将关闭" + "..." * i)
    time.sleep(0.5)

print(
    "\n🧙‍♂️ 记住：模块是Python代码的组织单元，帮助我们重用代码、管理命名空间。继续探索模块的奇妙世界吧！"
)
