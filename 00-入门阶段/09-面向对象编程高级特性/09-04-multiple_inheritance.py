# -*- coding: utf-8 -*-
"""魔法生物的融合艺术：多重继承与Mixin模式魔法详解

学习目标：
- 掌握Python多重继承的基础实现方法
- 理解Mixin类的设计理念和应用场景
- 掌握方法解析顺序(MRO)与C3算法的工作原理
- 学习解决菱形继承问题的策略
- 能够在实际项目中灵活应用Mixin模式构建可复用代码

学徒注意事项：
- 重点关注多个父类之间的初始化顺序和方法调用优先级
- 练习时注意理解MRO的计算过程和影响因素
- 可尝试设计自己的Mixin类来增强现有类的功能
"""
import time

# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法生物融合的奇妙世界！✨")
    print("正在打开魔法融合卷轴...")
    for i in range(5):
        print("🔮" * (i+1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 魔法融合卷轴已完全打开！\n")

show_magic_intro()

# 一、基础多重继承实现

# 基础魔法生物类
class MagicCreature:
    def __init__(self, name, magic_affinity):
        self.name = name
        self.magic_affinity = magic_affinity
        self.health = 100
        print(f"🐉 魔法生物 '{name}' 已诞生，魔法亲和力: {magic_affinity}")
    
    def cast_basic_spell(self):
        """施放基础魔法"""
        return f"{self.name} 施放了基础 {self.magic_affinity} 魔法！"
    
    def take_damage(self, amount):
        """受到伤害"""
        self.health = max(0, self.health - amount)
        return f"{self.name} 受到了 {amount} 点伤害，剩余生命值: {self.health}"

# 飞行能力类
class FlyingAbility:
    def __init__(self):
        self.can_fly = True
        self.fly_height = 0
        print("🕊️ 获得了飞行能力！")
    
    def fly(self, height):
        """飞行到指定高度"""
        self.fly_height = height
        return f"{self.name} 飞到了 {height} 米的高度！"
    
    def land(self):
        """降落"""
        prev_height = self.fly_height
        self.fly_height = 0
        return f"{self.name} 从 {prev_height} 米的高度降落了！"

# 喷火能力类
class FireBreathingAbility:
    def __init__(self):
        self.can_breath_fire = True
        self.fire_damage = 50
        print("🔥 获得了喷火能力！")
    
    def breath_fire(self, target):
        """向目标喷火"""
        return f"{self.name} 向 {target} 喷出了熊熊烈火，造成了 {self.fire_damage} 点伤害！"

# 魔法龙：继承自多个类
class MagicDragon(MagicCreature, FlyingAbility, FireBreathingAbility):
    def __init__(self, name, magic_affinity, dragon_type):
        # 调用所有父类的初始化方法
        MagicCreature.__init__(self, name, magic_affinity)
        FlyingAbility.__init__(self)
        FireBreathingAbility.__init__(self)
        self.dragon_type = dragon_type
        print(f"🐉 魔法龙 '{name}' (类型: {dragon_type}) 已完全觉醒！")
    
    def roar(self):
        """龙吼"""
        return f"{self.name} 发出了震撼天地的龙吼！"

# 测试基础多重继承
print("=== 基础多重继承示例 ===")
dragon = MagicDragon("卓耿", "火", "太古巨龙")
print(dragon.cast_basic_spell())
print(dragon.fly(1000))
print(dragon.breath_fire("敌军城堡"))
print(dragon.take_damage(20))
print(dragon.land())
print(dragon.roar())

# 二、Mixin模式设计与应用

# 基础Mixin类：提供额外功能，但不作为主要继承层次
class SpellCastingMixin:
    """魔法咒语施放能力Mixin"""
    def __init__(self):
        if not hasattr(self, "spells"):
            self.spells = []
        print("📜 获得了魔法咒语施放能力！")
    
    def learn_spell(self, spell_name, spell_power):
        """学习新咒语"""
        self.spells.append({"name": spell_name, "power": spell_power})
        return f"学会了新咒语 '{spell_name}' (威力: {spell_power})！"
    
    def cast_advanced_spell(self, spell_name):
        """施放高级咒语"""
        for spell in self.spells:
            if spell["name"] == spell_name:
                return f"{self.name} 施放了高级咒语 '{spell_name}'，造成了 {spell['power']} 点伤害！"
        return f"❌ 尚未学会咒语 '{spell_name}'！"

class HealingMixin:
    """治疗能力Mixin"""
    def __init__(self):
        print("💊 获得了治疗能力！")
    
    def heal(self, target, amount):
        """治疗目标"""
        if hasattr(target, "health"):
            if hasattr(target, "max_health"):
                target.health = min(target.max_health, target.health + amount)
            else:
                target.health += amount
            return f"{self.name} 治愈了 {getattr(target, 'name', '目标')}，恢复了 {amount} 点生命值！"
        return "❌ 无法治疗该目标！"

class InvisibilityMixin:
    """隐身能力Mixin"""
    def __init__(self):
        self.is_invisible = False
        print("👻 获得了隐身能力！")
    
    def become_invisible(self):
        """隐身"""
        self.is_invisible = True
        return f"{self.name} 变得透明，进入了隐身状态！"
    
    def become_visible(self):
        """显形"""
        self.is_invisible = False
        return f"{self.name} 从隐身状态中显形！"

# 魔法师类：使用Mixin模式
class Wizard(MagicCreature, SpellCastingMixin, HealingMixin):
    def __init__(self, name, magic_affinity, level=1):
        MagicCreature.__init__(self, name, magic_affinity)
        SpellCastingMixin.__init__(self)
        HealingMixin.__init__(self)
        self.level = level
        self.max_health = 80 + level * 20
        self.health = self.max_health
        print(f"🧙‍♂️ 魔法师 '{name}' (等级: {level}) 已准备就绪！")
    
    def meditate(self):
        """冥想恢复生命值"""
        restore_amount = self.level * 10
        self.health = min(self.max_health, self.health + restore_amount)
        return f"{self.name} 开始冥想，恢复了 {restore_amount} 点生命值！"

# 盗贼类：使用不同的Mixin组合
class Thief(MagicCreature, InvisibilityMixin):
    def __init__(self, name, magic_affinity):
        MagicCreature.__init__(self, name, magic_affinity)
        InvisibilityMixin.__init__(self)
        self.sneak_skill = 100
        print(f"🗡️ 盗贼 '{name}' 已潜入阴影之中！")
    
    def sneak_attack(self, target):
        """偷袭目标"""
        if self.is_invisible:
            damage = 150  # 隐身状态下偷袭伤害更高
            self.become_visible()
            return f"{self.name} 发动了隐身偷袭，对 {getattr(target, 'name', '目标')} 造成了 {damage} 点伤害！"
        else:
            damage = 75
            return f"{self.name} 发动了偷袭，对 {getattr(target, 'name', '目标')} 造成了 {damage} 点伤害！"

# 测试Mixin模式
print("\n=== Mixin模式示例 ===")
merlin = Wizard("梅林", "水", 20)
print(merlin.learn_spell("水元素护盾", 30))
print(merlin.learn_spell("洪水术", 100))
print(merlin.cast_advanced_spell("洪水术"))

# 创建一个受伤的魔法生物
print("\n创建一个受伤的魔法生物...")
familiar = MagicCreature("小精灵", "自然")
familiar.take_damage(60)
print(f"小精灵当前生命值: {familiar.health}")

# 魔法师治疗受伤的生物
print(merlin.heal(familiar, 40))
print(f"治疗后小精灵生命值: {familiar.health}")

# 测试盗贼类的能力
print("\n测试盗贼的隐身和偷袭能力...")
garrett = Thief("加勒特", "阴影")
garrett.become_invisible()
print(garrett.sneak_attack(merlin))
merlin.take_damage(150)
print(merlin.meditate())

# 三、方法解析顺序(MRO)与C3算法

# 基类A
class SpellA:
    def cast(self):
        return "施放魔法A！"
    
    def describe(self):
        return "这是魔法A的描述"

# 类B继承自A
class SpellB(SpellA):
    def cast(self):
        return "施放魔法B！"
    
    def effect_b(self):
        return "魔法B的特殊效果"

# 类C继承自A
class SpellC(SpellA):
    def cast(self):
        return "施放魔法C！"
    
    def effect_c(self):
        return "魔法C的特殊效果"

# 类D多重继承自B和C
class SpellD(SpellB, SpellC):
    def cast(self):
        return "施放终极魔法D！"
    
    def ultimate_effect(self):
        # 调用父类方法
        return f"{super().cast()} + {super(SpellB, self).cast()} + {super(SpellC, self).cast()}"

# 测试MRO
print("\n=== 方法解析顺序(MRO)示例 ===")
spell_d = SpellD()

# 查看MRO顺序
print(f"魔法D的方法解析顺序: {SpellD.__mro__}")

# 测试方法调用
print(f"直接调用cast(): {spell_d.cast()}")
print(f"调用ultimate_effect(): {spell_d.ultimate_effect()}")
print(f"调用effect_b(): {spell_d.effect_b()}")
print(f"调用effect_c(): {spell_d.effect_c()}")
print(f"调用describe(): {spell_d.describe()}")

# 四、菱形继承问题及其解决方案

# 菱形继承示例
class MagicEntity:
    def __init__(self, name):
        self.name = name
        print(f"✨ 魔法实体 '{name}' 已创建")
    
    def get_info(self):
        return f"魔法实体: {self.name}"

class MagicBeing(MagicEntity):
    def __init__(self, name, magic_type):
        super().__init__(name)  # 使用super()避免重复初始化
        self.magic_type = magic_type
        print(f"🧙‍♂️ 魔法生物 '{name}' (类型: {magic_type}) 已觉醒")
    
    def get_info(self):
        return f"{super().get_info()}, 魔法类型: {self.magic_type}"

class SpellCaster(MagicEntity):
    def __init__(self, name, spell_count=10):
        # 在多继承场景中，必须确保这个类的初始化能够独立工作
        # 所以我们直接调用MagicEntity的__init__而不是使用super()
        MagicEntity.__init__(self, name)  # 直接调用父类初始化
        self.spell_count = spell_count
        print(f"📜 施法者 '{name}' 掌握了 {spell_count} 个咒语")
    
    def get_info(self):
        return f"{super().get_info()}, 掌握咒语数: {self.spell_count}"

# 正确使用super()解决菱形继承问题
class ArchWizard(MagicBeing, SpellCaster):
    def __init__(self, name, magic_type, spell_count, title):
        # 在多继承情况下，我们需要明确地初始化两个父类
        # 但使用super()会根据MRO自动处理，这里我们需要确保正确传递参数
        SpellCaster.__init__(self, name, spell_count)  # 先初始化SpellCaster，传递spell_count参数
        MagicBeing.__init__(self, name, magic_type)    # 然后初始化MagicBeing
        self.title = title
        print(f"🧙‍♂️ 大魔法师 '{name}({title})' 已诞生！")
    
    def get_info(self):
        # 使用super()调用父类的get_info方法
        return f"{super().get_info()}, 称号: {self.title}"

# 测试菱形继承解决方案
print("\n=== 菱形继承问题及其解决方案示例 ===")

# 查看MRO顺序
print(f"大魔法师的方法解析顺序: {ArchWizard.__mro__}")

# 创建大魔法师实例
gandalf = ArchWizard("甘道夫", "光", 100, "灰袍巫师")
print(f"\n完整信息: {gandalf.get_info()}")

# 五、Mixin模式的实际应用场景

# 实际应用中的Mixin设计
class LoggingMixin:
    """日志记录功能Mixin"""
    def log(self, message, level="info"):
        """记录日志"""
        print(f"[{level.upper()}] {self.name}: {message}")

class PersistenceMixin:
    """持久化功能Mixin"""
    def save_to_file(self, filename):
        """保存对象状态到文件"""
        print(f"💾 将 {self.name} 的状态保存到文件 '{filename}'")
        # 实际项目中这里会有文件写入逻辑
        return True
    
    def load_from_file(self, filename):
        """从文件加载对象状态"""
        print(f"📂 从文件 '{filename}' 加载 {self.name} 的状态")
        # 实际项目中这里会有文件读取逻辑
        return True

class NotificationsMixin:
    """通知功能Mixin"""
    def notify(self, message):
        """发送通知"""
        print(f"📢 [{self.name}] 通知: {message}")

# 完整的魔法学院管理系统类
class MagicAcademySystem(MagicEntity, LoggingMixin, PersistenceMixin, NotificationsMixin):
    def __init__(self, name):
        MagicEntity.__init__(self, name)
        LoggingMixin.__init__(self)
        PersistenceMixin.__init__(self)
        NotificationsMixin.__init__(self)
        self.students = []
        self.teachers = []
        print(f"🏰 {name} 魔法学院系统已初始化")
    
    def enroll_student(self, student):
        """招收学生"""
        self.students.append(student)
        self.log(f"招收了新学生: {student.name}")
        self.notify(f"欢迎 {student.name} 加入魔法学院！")
        return f"✅ {student.name} 已成功加入 {self.name} 魔法学院"
    
    def hire_teacher(self, teacher):
        """聘请教师"""
        self.teachers.append(teacher)
        self.log(f"聘请了新教师: {teacher.name}")
        self.notify(f"热烈欢迎 {teacher.name} 加入教师团队！")
        return f"✅ {teacher.name} 已成功成为 {self.name} 魔法学院的教师"
    
    def get_statistics(self):
        """获取学院统计信息"""
        return f"🏫 {self.name} 魔法学院统计信息:\n  学生人数: {len(self.students)}\n  教师人数: {len(self.teachers)}"

# 测试实际应用场景
print("\n=== Mixin模式实际应用场景示例 ===")
hogwarts = MagicAcademySystem("霍格沃茨")

# 创建一些学生和教师
student1 = Wizard("哈利·波特", "火", 1)
student2 = Wizard("赫敏·格兰杰", "水", 1)
teacher = Wizard("阿不思·邓布利多", "光", 100)

# 招收学生和聘请教师
hogwarts.enroll_student(student1)
hogwarts.enroll_student(student2)
hogwarts.hire_teacher(teacher)

# 获取统计信息
print(f"\n{hogwarts.get_statistics()}")

# 保存学院数据
hogwarts.save_to_file("hogwarts_data.json")

# 魔法课堂总结
print("\n🧙‍♂️ 魔法课堂总结：")
print("1. 🔗 多重继承：一个类可以同时继承多个父类的特性")
print("2. 🧩 Mixin模式：一种特殊的多重继承，用于添加额外功能而不改变继承层次")
print("3. 📊 MRO (Method Resolution Order)：Python使用C3算法确定方法调用顺序")
print("4. 💡 super()函数：根据MRO自动调用正确的父类方法，解决菱形继承问题")
print("5. 🚫 菱形继承问题：当子类继承的两个父类又继承自同一个基类时可能出现的初始化问题")
print("6. 🎯 Mixin设计原则：")
print("   - Mixin类应该是功能单一的")
print("   - Mixin类不应该依赖于继承它的类的实现")
print("   - Mixin类不应该有自己的状态（即不应该定义__init__方法初始化实例变量）")
print("7. 🔧 实际应用：日志、持久化、通知等横切关注点非常适合使用Mixin模式")

# 魔法练习挑战
print("\n🎯 魔法练习挑战：")
print("1. 创建一个TimeLoggingMixin，记录方法的执行时间")
print("2. 实现一个ValidationMixin，为表单验证提供通用功能")
print("3. 设计一个DebugMixin，在开发环境下提供调试信息输出功能")
print("4. 创建一个完整的带有多个Mixin的项目，展示如何通过组合而非继承来扩展功能")