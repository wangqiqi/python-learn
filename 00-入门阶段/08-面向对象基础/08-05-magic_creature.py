# -*- coding: utf-8 -*-
"""魔法学院的咒语构造术：魔法生物创建挑战

学习目标：
- 掌握类的完整设计和实现过程
- 理解如何为类设计合理的属性和方法
- 学会实现类之间的差异化功能
- 了解如何模拟真实世界的对象行为

学徒注意事项：
- 重点关注魔法生物类的设计思路
- 练习时注意属性和方法的合理搭配
- 尝试创建自己独特的魔法生物类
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

print("\n✨ 魔法卷轴已激活！准备好接受毕业考核了吗？\n")

# =======================================================
# 🎓 魔法学院毕业考核
# =======================================================
print("🎓 魔法学院毕业考核 - 创建你自己的魔法生物！\n")
print(
    "任务：创建一个你自己的魔法生物类，它可以发出独特的声音，并具有特殊的能力。\n"
)


# 示例实现：创建一个独特的魔法生物
class MagicDragon:
    def __init__(self, name, color, age):
        self.name = name
        self.color = color
        self.age = age
        self.hunger = 100  # 初始饱食度

    def make_sound(self):
        print(f"{self.name}（{self.color}龙）发出震耳欲聋的吼声！")

    def breathe_fire(self):
        if self.hunger >= 30:
            self.hunger -= 30
            print(
                f"{self.name}喷出了一团{self.color}的火焰！"
                if self.color != "彩虹"
                else f"{self.name}喷出了一道彩虹火焰！"
            )
        else:
            print(f"{self.name}太饿了，无法喷火！需要进食补充能量。")

    def eat(self, food):
        self.hunger = min(100, self.hunger + 20)
        print(f"{self.name}享用了{food}，饱食度恢复到{self.hunger}%")

    def display_status(self):
        print(
            f"🐉 魔法龙状态：\n  名称：{self.name}\n  颜色：{self.color}\n  年龄：{self.age} 岁\n  饱食度：{self.hunger}%"
        )


def demonstrate_magic_dragon():
    # 创建一只魔法龙
    noctalis = MagicDragon("诺克塔利斯", "星光", 500)
    noctalis.display_status()
    noctalis.make_sound()
    noctalis.breathe_fire()
    noctalis.breathe_fire()
    noctalis.breathe_fire()
    noctalis.breathe_fire()  # 这时饱食度应该不足
    noctalis.eat("流星碎片")
    noctalis.breathe_fire()
    print()


# 你的挑战：创建另一种魔法生物
class MagicElf:
    def __init__(self, name, element, level):
        self.name = name
        self.element = element  # 火、水、土、风、光、暗等
        self.level = level
        self.magic_power = 100 * level  # 魔力值与等级相关

    def make_sound(self):
        element_sounds = {
            "火": "噼啪作响的火焰声",
            "水": "潺潺的流水声",
            "土": "沉闷的震动声",
            "风": "轻盈的风声",
            "光": "清脆的铃铛声",
            "暗": "低沉的嗡鸣声",
        }
        sound = element_sounds.get(self.element, "神秘的声音")
        print(f"{self.name}（{self.element}精灵）发出{sound}！")

    def cast_element_spell(self):
        if self.magic_power >= 20:
            self.magic_power -= 20
            element_attacks = {
                "火": "一团炽热的火球",
                "水": "一道湍急的水流",
                "土": "一块坚硬的岩石",
                "风": "一阵强劲的风刃",
                "光": "一束耀眼的光芒",
                "暗": "一团浓稠的黑暗",
            }
            attack = element_attacks.get(self.element, "一股神秘的能量")
            print(f"{self.name}释放了{attack}！")
        else:
            print(f"{self.name}魔力不足，需要休息恢复魔力！")

    def meditate(self):
        self.magic_power = min(100 * self.level, self.magic_power + 30)
        print(f"{self.name}进入冥想状态，魔力值恢复到{self.magic_power}点！")

    def display_status(self):
        print(
            f"🧚‍♂️ 魔法精灵状态：\n  名称：{self.name}\n  元素属性：{self.element}\n  等级：{self.level}\n  魔力值：{self.magic_power}/{100 * self.level}"
        )


def demonstrate_magic_elf():
    # 创建一只魔法精灵
    phoenix = MagicElf("菲尼克斯", "光", 5)
    phoenix.display_status()
    phoenix.make_sound()

    # 连续施展魔法
    print("\n连续施展元素魔法：")
    for _ in range(6):
        phoenix.cast_element_spell()

    # 恢复魔力
    print("\n冥想恢复魔力：")
    phoenix.meditate()
    phoenix.meditate()
    phoenix.display_status()
    print()


# 运行示例演示
def run_all_examples():
    print("🐉 示例1：魔法龙演示\n")
    demonstrate_magic_dragon()

    print("🧚‍♂️ 示例2：魔法精灵演示\n")
    demonstrate_magic_elf()


# 执行演示
run_all_examples()

# 你的挑战：在这里创建你自己的魔法生物类
print("🧙‍♂️ 你的挑战：\n")
print("现在轮到你了！创建一个你自己的魔法生物类，赋予它独特的能力和特性。\n")
print("提示：\n")
print("1. 思考你的魔法生物的名称和独特特征\n")
print("2. 定义它的属性（如名称、年龄、能量等）\n")
print("3. 设计它的方法（如发出声音、施展魔法、进食等）\n")
print("4. 添加一些条件逻辑（如能量不足时无法施展魔法）\n")
print("5. 创建一个实例并测试它的功能\n")
print("\n示例框架：\n")
print("class 你自己的魔法生物名称:\n")
print("    def __init__(self, 名称, 属性1, 属性2, ...):\n")
print("        self.名称 = 名称\n")
print("        self.属性1 = 属性1\n")
print("        self.属性2 = 属性2\n")
print("        # 添加更多属性...\n")
print("\n    def 方法1(self):\n")
print("        # 实现方法逻辑\n")
print("\n    def 方法2(self, 参数1, 参数2, ...):\n")
print("        # 实现带参数的方法\n")
print("\n# 创建实例并测试\n")
print("实例 = 你自己的魔法生物名称(参数1, 参数2, ...)\n")
print("实例.方法1()\n")
print("实例.方法2(值1, 值2, ...)\n")

print("\n🎉 恭喜你完成了魔法学院的毕业考核挑战！\n")

# 炫酷的结束动画
for i in range(3, 0, -1):
    print("🌟 " * i + "魔法卷轴即将关闭" + "..." * i)
    time.sleep(0.5)

print(
    "\n🧙‍♂️ 记住：创造是魔法的核心！通过面向对象编程，你可以创造出无限可能的魔法世界。继续你的编程冒险吧！"
)
