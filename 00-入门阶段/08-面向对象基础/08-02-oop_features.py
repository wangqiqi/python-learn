# -*- coding: utf-8 -*-
"""魔法学院的咒语构造术：面向对象编程四大特性

学习目标：
- 理解封装、继承、多态和抽象的核心概念
- 掌握访问控制（公有、私有、保护）的实现方法
- 学会创建和使用继承关系
- 理解多态的实际应用场景

学徒注意事项：
- 重点关注四大特性在实际编程中的应用
- 练习时注意私有属性的访问方式
- 尝试通过继承扩展现有类的功能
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

print(
    "\n✨ 魔法卷轴已激活！让我们开始学习面向对象编程的四大高级魔法特性吧！\n"
)

# =======================================================
# 🎭 第二部分：四大高级魔法特性
# =======================================================
print("🎭 第二部分：四大高级魔法特性\n")

# 1. 魔法封印（封装，Encapsulation）
print("🔒 魔法封印（封装）示例：")


class MagicTreasureChest:
    def __init__(self, owner, treasure):
        self.owner = owner  # 公共信息
        self._guard_spell = "初级防护咒"  # 内部魔法（约定）
        self.__treasure = treasure  # 核心秘密（魔法隐藏）

    def view_treasure(self):
        return f"{self.owner}的宝箱中藏着{self.__treasure}"

    def change_treasure(self, new_treasure):
        self.__treasure = new_treasure
        print("宝物已更换！")


def demonstrate_encapsulation():
    chest = MagicTreasureChest("赫敏", "时光转换器")
    print(f"宝箱主人: {chest.owner}")  # 可以查看
    print(
        f"守卫咒语（不建议直接查看）: {chest._guard_spell}"
    )  # 技术上可以查看，但按照魔法师的约定不应该这样做
    # print(chest.__treasure)  # 会触发魔法防御，引发AttributeError错误
    print(
        f"通过魔法接口查看宝物: {chest.view_treasure()}"
    )  # 正确的查看方式：通过魔法接口
    chest.change_treasure("复方汤剂")  # 正确的更换方式：通过魔法接口
    print(f"更换后再次查看宝物: {chest.view_treasure()}")
    print()


demonstrate_encapsulation()

# 2. 魔法传承（继承，Inheritance）
print("📜 魔法传承（继承）示例：")


# 古老的魔法书：魔法生物
class MagicCreature:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print("魔法生物发出声音。")


# 传承自魔法生物的新咒语书：家养小精灵
class HouseElf(MagicCreature):
    def make_sound(self):  # 改进古老的魔法
        print("主人，有什么吩咐？")

    def cast_magic(self):  # 添加新魔法
        print("小精灵默默施展了清洁魔法。")


# 传承自魔法生物的新咒语书：凤凰
class Phoenix(MagicCreature):
    def make_sound(self):  # 改进古老的魔法
        print("凤凰发出清脆的歌声。")

    def rebirth(self):  # 添加新魔法
        print("凤凰浴火重生！")


def demonstrate_inheritance():
    # 创建新咒语书的魔法卷轴
    dobby = HouseElf("多比")
    fawkes = Phoenix("福克斯")

    # 施展传承的魔法
    print(f"{dobby.name}的声音：")
    dobby.make_sound()  # 输出: 主人，有什么吩咐？
    dobby.cast_magic()  # 输出: 小精灵默默施展了清洁魔法。

    print(f"{fawkes.name}的声音：")
    fawkes.make_sound()  # 输出: 凤凰发出清脆的歌声。
    fawkes.rebirth()  # 输出: 凤凰浴火重生！
    print()


demonstrate_inheritance()

# 3. 变形魔法（多态，Polymorphism）
print("🌀 变形魔法（多态）示例：")


def communicate_with_creature(creature):
    print(f"正在与{creature.name}交流...")
    creature.make_sound()  # 同样的指令，不同的生物会有不同的反应


def demonstrate_polymorphism():
    # 使用前面定义的家养小精灵和凤凰
    dobby = HouseElf("多比")
    fawkes = Phoenix("福克斯")

    # 施展多态魔法
    communicate_with_creature(dobby)  # 输出: 主人，有什么吩咐？
    communicate_with_creature(fawkes)  # 输出: 凤凰发出清脆的歌声。
    print()


demonstrate_polymorphism()

# 4. 幻影魔法（抽象，Abstraction）
print("👻 幻影魔法（抽象）示例：")
from abc import ABC, abstractmethod


# 抽象咒语书：魔法武器
class MagicWeapon(ABC):
    @abstractmethod
    def attack(self):  # 只定义攻击接口，不实现具体方法
        pass

    @abstractmethod
    def defend(self):  # 只定义防御接口，不实现具体方法
        pass


# 具体咒语书：魔杖
class MagicWand(MagicWeapon):
    def attack(self):
        return "魔杖射出一道咒语光束！"

    def defend(self):
        return "魔杖形成一道魔法护盾！"


# 具体咒语书：飞天扫帚
class Broomstick(MagicWeapon):
    def attack(self):
        return "飞天扫帚高速撞击敌人！"

    def defend(self):
        return "飞天扫帚快速闪避！"


def demonstrate_abstraction():
    # 创建具体咒语书的魔法卷轴
    harrys_wand = MagicWand()
    nimbus_2000 = Broomstick()

    print("哈利使用魔杖进行攻击：", harrys_wand.attack())
    print("哈利使用魔杖进行防御：", harrys_wand.defend())
    print("哈利使用飞天扫帚进行攻击：", nimbus_2000.attack())
    print("哈利使用飞天扫帚进行防御：", nimbus_2000.defend())
    print()


demonstrate_abstraction()

print("\n🎉 恭喜你完成了面向对象编程四大特性的学习！\n")

# 炫酷的结束动画
for i in range(3, 0, -1):
    print("🌟 " * i + "魔法卷轴即将关闭" + "..." * i)
    time.sleep(0.5)

print(
    "\n🧙‍♂️ 记住：封装、继承、多态和抽象是面向对象编程的四大魔法基石，掌握它们将让你的代码更加优雅和强大！"
)
