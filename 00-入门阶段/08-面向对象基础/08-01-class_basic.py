# -*- coding: utf-8 -*-
"""魔法学院的咒语构造术：类与对象的基本概念

学习目标：
- 理解类与对象的基本概念
- 掌握如何创建类和实例化对象
- 了解类的属性和方法的定义与使用
- 掌握self参数的作用

学徒注意事项：
- 重点关注类的定义格式和对象的创建过程
- 练习时注意属性初始化的时机
- 理解实例属性和类属性的区别
"""
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法学院的咒语构造术课堂！✨")
    print("正在打开魔法书...")
    for i in range(5):
        print("🔮" * (i + 1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 魔法书已完全打开！\n")


show_magic_intro()

print("\n✨ 魔法卷轴已激活！让我们开始学习类与对象的神奇魔法吧！\n")

# =======================================================
# 📜 第一部分：咒语书（类）与魔法卷轴（对象）的基本概念
# =======================================================
print("📜 第一部分：咒语书（类）与魔法卷轴（对象）的基本概念\n")


# 定义一本变形术咒语书
class Transfiguration:
    # 共享魔法能量（类变量，所有卷轴共享）
    magic_source = "变形学院"

    # 卷轴激活咒语（初始化方法/构造函数）
    def __init__(self, original_object, target_form, caster):
        # 卷轴专属魔法印记（实例变量，每个卷轴独有）
        self.original_object = original_object
        self.target_form = target_form
        self.caster = caster
        self.transfiguration_state = False  # 初始状态为未变形

    # 魔法方法：启动变形
    def activate_transfiguration(self):
        self.transfiguration_state = True
        print(
            f"{self.caster}施展变形术，将{self.original_object}变成了{self.target_form}！"
        )

    # 魔法方法：增强变形效果
    def enhance_transfiguration(self, magic_power):
        if self.transfiguration_state:
            print(f"{self.caster}注入了{magic_power}点魔力，变形更加稳定了！")
        else:
            print("请先启动变形术！")

    # 魔法方法：解除变形
    def dispel_transfiguration(self):
        if self.transfiguration_state:
            self.transfiguration_state = False
            print(
                f"{self.caster}解除了变形术，{self.target_form}变回了{self.original_object}。"
            )
        else:
            print("没有正在进行的变形术！")


# 创造变形术卷轴
def demonstrate_transfiguration():
    print("🎯 演示变形术魔法：")
    harry_transfiguration = Transfiguration("老鼠", "茶杯", "哈利·波特")

    # 施展魔法
    harry_transfiguration.activate_transfiguration()  # 输出: 哈利·波特施展变形术，将老鼠变成了茶杯！
    harry_transfiguration.enhance_transfiguration(
        50
    )  # 输出: 哈利·波特注入了50点魔力，变形更加稳定了！
    harry_transfiguration.dispel_transfiguration()  # 输出: 哈利·波特解除了变形术，茶杯变回了老鼠。

    # 查看魔法卷轴的属性
    print(
        f"这个变形术卷轴记录了：将{harry_transfiguration.original_object}变成{harry_transfiguration.target_form}，由{harry_transfiguration.caster}施展"
    )

    # 查看咒语书的共享魔法
    print(
        f"变形术的魔法来源: {Transfiguration.magic_source}"
    )  # 通过咒语书查看
    print(
        f"变形术的魔法来源: {harry_transfiguration.magic_source}"
    )  # 通过魔法卷轴查看
    print()


# 执行演示
demonstrate_transfiguration()

print("\n🎉 恭喜你完成了类与对象基本概念的学习！\n")

# 炫酷的结束动画
for i in range(3, 0, -1):
    print("🌟 " * i + "魔法卷轴即将关闭" + "..." * i)
    time.sleep(0.5)

print(
    "\n🧙‍♂️ 记住：类是创建对象的蓝图，对象是类的实例化魔法产物。继续探索面向对象编程的奇妙世界吧！"
)
