# -*- coding: utf-8 -*-
"""魔法的魔法：元编程基础魔法详解

学习目标：
- 掌握type函数的高级用法，能够动态创建类
- 理解自定义元类的工作原理，控制类的创建过程
- 学习使用类装饰器动态修改类的行为
- 掌握类的动态修改技术，在运行时添加、修改属性和方法
- 了解元编程的实际应用场景和最佳实践

学徒注意事项：
- 重点关注type函数的三参数形式和自定义元类的__new__方法
- 练习时注意元编程可能带来的代码可读性和维护性问题
- 可尝试在小型项目中应用元编程技术来简化代码
"""
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法的魔法世界！✨")
    print("正在打开元魔法书...")
    for i in range(5):
        print("🔮" * (i + 1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 元魔法书已完全打开！\n")


show_magic_intro()

# 一、type函数的高级用法：动态创建类

print("=== type函数的高级用法示例 ===")


# 通常我们使用class关键字定义类
class NormalSpell:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

    def cast(self, target):
        return f"施放{self.name}，对{target}造成{self.damage}点伤害！"


# 使用type动态创建类
# type的三个参数：类名，父类元组，类字典（包含属性和方法）


def dynamic_spell_init(self, name, damage, mana_cost):
    self.name = name
    self.damage = damage
    self.mana_cost = mana_cost
    print(f"✨ 动态魔法 '{name}' 已创建！")


def dynamic_spell_cast(self, target):
    return f"施放{self.name}（消耗{self.mana_cost}魔力），对{target}造成{self.damage}点伤害！"


def dynamic_spell_enhance(self):
    self.damage *= 1.5
    self.mana_cost *= 1.2
    return f"{self.name}已被强化！现在伤害: {self.damage}，魔力消耗: {self.mana_cost}"


# 使用type动态创建MagicSpell类
MagicSpell = type(
    "MagicSpell",  # 类名
    (object,),  # 父类元组
    {
        "__init__": dynamic_spell_init,  # 初始化方法
        "cast": dynamic_spell_cast,  # 施法方法
        "enhance": dynamic_spell_enhance,  # 强化方法
        "spell_type": "高级魔法",  # 类属性
        "MAX_DAMAGE": 1000,  # 类常量
    },
)

# 测试动态创建的类
print("\n测试动态创建的MagicSpell类：")
fireball = MagicSpell("火球术", 100, 25)
print(fireball.cast("敌人"))
print(fireball.enhance())
print(fireball.cast("敌人"))
print(f"魔法类型: {MagicSpell.spell_type}")
print(f"最大伤害限制: {MagicSpell.MAX_DAMAGE}")

# 动态创建继承自其他类的类
print("\n测试动态创建继承类：")


# 定义一个正常的函数来避免元组返回值问题
def ice_spell_init(self, name, damage, mana_cost, freeze_chance):
    MagicSpell.__init__(self, name, damage, mana_cost)
    setattr(self, "freeze_chance", freeze_chance)


IceSpell = type(
    "IceSpell",  # 类名
    (MagicSpell,),  # 继承自MagicSpell
    {
        "__init__": ice_spell_init,
        "cast": lambda self, target: f"施放{self.name}，对{target}造成{self.damage}点伤害，并有{self.freeze_chance}%几率冻结目标！",
        "spell_type": "冰系魔法",
    },
)

ice_bolt = IceSpell("冰箭术", 80, 20, 30)
print(ice_bolt.cast("敌人"))
print(f"魔法类型: {IceSpell.spell_type}")
print(f"是否是MagicSpell的实例: {isinstance(ice_bolt, MagicSpell)}")

# 二、自定义元类：控制类的创建过程

print("\n=== 自定义元类示例 ===")


# 自定义元类的基本结构
class MagicMeta(type):
    def __new__(mcs, name, bases, attrs):
        """创建类时调用"""
        print(f"\n🔮 元类 {mcs.__name__} 正在创建类 {name}...")

        # 统计并打印类将要拥有的方法和属性数量
        methods_count = sum(1 for attr in attrs.values() if callable(attr))
        props_count = len(attrs) - methods_count
        print(
            f"   即将创建的类将包含 {methods_count} 个方法和 {props_count} 个属性"
        )

        # 可以在类创建前修改类的属性和方法
        # 1. 添加前缀到所有方法名
        modified_attrs = {}
        for attr_name, attr_value in attrs.items():
            if callable(attr_value) and not attr_name.startswith("__"):
                # 方法添加前缀
                new_name = f"spell_{attr_name}"
                modified_attrs[new_name] = attr_value
                print(f"   方法重命名: {attr_name} -> {new_name}")
            else:
                modified_attrs[attr_name] = attr_value

        # 2. 添加一些默认属性
        modified_attrs["created_by"] = "Python魔法学院"
        modified_attrs["creation_time"] = "魔法历3023年"

        # 调用type的__new__方法创建类
        return super().__new__(mcs, name, bases, modified_attrs)

    def __init__(cls, name, bases, attrs):
        """初始化类时调用"""
        print(f"✨ 类 {name} 已通过元类 {cls.__class__.__name__} 初始化完成！")
        super().__init__(name, bases, attrs)


# 使用自定义元类
class SpellBook(metaclass=MagicMeta):
    def __init__(self, title):
        self.title = title
        print(f"📚 魔法书 '{title}' 已打开")

    def add_spell(self, spell_name):
        """添加咒语到魔法书"""
        if not hasattr(self, "spells"):
            self.spells = []
        self.spells.append(spell_name)
        return f"✅ 咒语 '{spell_name}' 已添加到魔法书"

    def list_spells(self):
        """列出魔法书中的所有咒语"""
        if hasattr(self, "spells"):
            return f"📜 魔法书中的咒语: {', '.join(self.spells)}"
        return "📜 魔法书还是空的"


# 测试使用元类创建的类
print("\n测试使用元类创建的SpellBook类：")
spell_book = SpellBook("高级咒语大全")

# 注意：方法名已经被元类修改为以spell_开头
print(spell_book.spell_add_spell("火球术"))
print(spell_book.spell_add_spell("闪电术"))
print(spell_book.spell_list_spells())

# 查看元类添加的属性
print(f"创建者: {SpellBook.created_by}")
print(f"创建时间: {SpellBook.creation_time}")

# 三、类装饰器：动态修改类的行为

print("\n=== 类装饰器示例 ===")


def magic_annotator(cls):
    """为类添加魔法注释和功能"""
    # 添加类属性
    cls.is_magical = True
    cls.magic_level = 1

    # 保存原始的__init__方法
    original_init = cls.__init__

    # 装饰__init__方法
    def decorated_init(self, *args, **kwargs):
        print(f"🌟 魔法装饰器正在初始化 {cls.__name__} 对象...")
        original_init(self, *args, **kwargs)
        # 添加一些实例属性
        self.initialized_by = "魔法装饰器"
        self.creation_counter = getattr(cls, "_creation_count", 0)
        cls._creation_count = self.creation_counter + 1
        print(
            f"✨ {cls.__name__} 对象已初始化完成！这是第 {self.creation_counter + 1} 个实例"
        )

    # 替换__init__方法
    cls.__init__ = decorated_init

    # 添加新方法
    def cast_magic(self):
        return f"✨ {self} 正在释放魔法能量！"

    cls.cast_magic = cast_magic

    # 修改__str__方法
    original_str = (
        cls.__str__
        if hasattr(cls, "__str__")
        else lambda self: object.__str__(self)
    )

    def decorated_str(self):
        original_text = original_str(self)
        return f"🧙‍♂️ [魔法] {original_text}"

    cls.__str__ = decorated_str

    print(f"💫 类 {cls.__name__} 已被魔法装饰器增强！")
    return cls


# 使用类装饰器
@magic_annotator
class MagicItem:
    def __init__(self, name, power):
        self.name = name
        self.power = power

    def __str__(self):
        return f"魔法物品 '{self.name}' (威力: {self.power})"


# 测试类装饰器
print("\n测试被装饰的MagicItem类：")
sword = MagicItem("光明之剑", 100)
shield = MagicItem("守护之盾", 80)

print(f"\n物品信息:")
print(sword)
print(shield)

print(f"\n魔法属性:")
print(f"是否魔法物品: {sword.is_magical}")
print(f"魔法等级: {sword.magic_level}")
print(f"初始化者: {sword.initialized_by}")

# 调用装饰器添加的方法
print(f"\n调用添加的魔法方法:")
print(sword.cast_magic())
print(shield.cast_magic())

# 四、类的动态修改：运行时添加、修改属性和方法

print("\n=== 类的动态修改示例 ===")


# 定义一个基础类
class Wizard:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.mana = 50
        print(f"🧙‍♂️ 魔法师 '{name}' 已诞生！")

    def cast_fireball(self):
        if self.mana >= 10:
            self.mana -= 10
            return f"{self.name} 施放了火球术！剩余魔力: {self.mana}"
        return f"{self.name} 魔力不足，无法施放火球术！"


# 动态添加类属性和方法
print("\n动态修改Wizard类：")

# 添加类属性
Wizard.max_health = 200
Wizard.max_mana = 100
print(
    f"添加了类属性：max_health={Wizard.max_health}, max_mana={Wizard.max_mana}"
)


# 添加实例方法
def cast_lightning(self):
    if self.mana >= 15:
        self.mana -= 15
        return f"{self.name} 施放了闪电术！剩余魔力: {self.mana}"
    return f"{self.name} 魔力不足，无法施放闪电术！"


Wizard.cast_lightning = cast_lightning
print("添加了实例方法：cast_lightning")


# 添加静态方法
@staticmethod
def get_wizard_title(level):
    if level < 10:
        return "魔法学徒"
    elif level < 30:
        return "初级魔法师"
    elif level < 50:
        return "中级魔法师"
    else:
        return "高级魔法师"


Wizard.get_wizard_title = get_wizard_title
print("添加了静态方法：get_wizard_title")


# 添加类方法
@classmethod
def create_master_wizard(cls, name):
    wizard = cls(name)
    wizard.health = cls.max_health
    wizard.mana = cls.max_mana
    print(f"👑 大魔法师 '{name}' 已被特殊创建！")
    return wizard


Wizard.create_master_wizard = create_master_wizard
print("添加了类方法：create_master_wizard")

# 测试动态修改后的类
print("\n测试动态修改后的Wizard类：")

gandalf = Wizard.create_master_wizard("甘道夫")
print(gandalf.cast_fireball())
print(gandalf.cast_lightning())
print(f"甘道夫的称号：{Wizard.get_wizard_title(100)}")

# 动态修改实例的方法
print("\n动态修改实例方法：")


def enhanced_fireball(self):
    if self.mana >= 15:
        self.mana -= 15
        return f"{self.name} 施放了强化火球术！造成双倍伤害！剩余魔力: {self.mana}"
    return f"{self.name} 魔力不足，无法施加强化火球术！"


# 只为甘道夫实例修改cast_fireball方法
gandalf.cast_fireball = enhanced_fireball.__get__(gandalf)
print("已为甘道夫实例增强了火球术！")

print(gandalf.cast_fireball())

# 创建另一个魔法师，验证只有甘道夫的方法被修改
merlin = Wizard("梅林")
print(merlin.cast_fireball())  # 仍然是原始方法

# 五、元编程的实际应用场景

print("\n=== 元编程实际应用场景示例 ===")


# 1. 简单的ORM（对象关系映射）框架实现
class ModelMeta(type):
    """用于ORM模型的元类"""

    def __new__(mcs, name, bases, attrs):
        # 跳过基类
        if name == "Model":
            return super().__new__(mcs, name, bases, attrs)

        print(f"\n📊 创建ORM模型 {name}...")

        # 收集字段信息
        fields = {}
        for attr_name, attr_value in attrs.items():
            if isinstance(attr_value, Field):
                fields[attr_name] = attr_value
                # 设置字段名
                if not attr_value.name:
                    attr_value.name = attr_name

        # 添加到类属性
        attrs["_fields"] = fields
        attrs["_table_name"] = name.lower()

        # 添加数据库操作方法
        def save(self):
            values = {
                field_name: getattr(self, field_name)
                for field_name in self._fields
            }
            print(
                f"💾 保存 {self.__class__.__name__} 到表 '{self._table_name}': {values}"
            )
            # 实际项目中这里会有数据库插入逻辑
            return True

        def update(self):
            values = {
                field_name: getattr(self, field_name)
                for field_name in self._fields
            }
            print(
                f"🔄 更新 {self.__class__.__name__} 表 '{self._table_name}': {values}"
            )
            # 实际项目中这里会有数据库更新逻辑
            return True

        attrs["save"] = save
        attrs["update"] = update

        print(f"   模型包含 {len(fields)} 个字段：{', '.join(fields.keys())}")
        print(f"   映射到数据库表：{attrs['_table_name']}")

        return super().__new__(mcs, name, bases, attrs)


class Field:
    """ORM字段基类"""

    def __init__(
        self, name=None, type_="VARCHAR(100)", primary_key=False, nullable=True
    ):
        self.name = name
        self.type = type_
        self.primary_key = primary_key
        self.nullable = nullable


class IntegerField(Field):
    """整数字段"""

    def __init__(self, name=None, primary_key=False, nullable=True, default=0):
        super().__init__(name, "INTEGER", primary_key, nullable)
        self.default = default


class StringField(Field):
    """字符串字段"""

    def __init__(
        self,
        name=None,
        primary_key=False,
        nullable=True,
        default="",
        max_length=100,
    ):
        super().__init__(name, f"VARCHAR({max_length})")
        self.default = default
        self.max_length = max_length


class Model(metaclass=ModelMeta):
    """ORM模型基类"""

    def __init__(self, **kwargs):
        for field_name, field in self._fields.items():
            setattr(self, field_name, kwargs.get(field_name, field.default))


# 定义一个ORM模型
class Student(Model):
    id = IntegerField(primary_key=True)
    name = StringField(max_length=50, nullable=False)
    age = IntegerField()
    major = StringField(max_length=100)
    magic_level = IntegerField(default=1)


# 测试ORM框架
print("\n测试简单ORM框架：")
student = Student(name="哈利·波特", age=17, major="魔法防御术", magic_level=5)
student.save()
student.magic_level = 6
student.update()

# 魔法课堂总结
print("\n🧙‍♂️ 魔法课堂总结：")
print("1. 🔮 type函数：不仅可以检查类型，还可以动态创建类")
print("   type(class_name, bases_tuple, attributes_dict)")
print("2. 📜 元类：控制类的创建过程，是类的类")
print("   通过重写__new__和__init__方法来定制类的创建")
print("3. ✨ 类装饰器：在不修改类源码的情况下增强类的功能")
print("4. 🔧 动态修改类：运行时添加、修改类和实例的属性与方法")
print("5. 🚀 实际应用：ORM框架、配置系统、API构建等场景")
print("6. ⚠️ 注意事项：")
print("   - 元编程是强大的工具，但也增加了代码复杂性")
print("   - 合理使用，避免过度设计")
print("   - 在使用元编程前，先考虑是否有更简单的解决方案")
print("7. 💡 核心概念：Python中的一切皆对象，类也是对象！")

# 魔法练习挑战
print("\n🎯 魔法练习挑战：")
print("1. 创建一个Singleton元类，确保一个类只有一个实例")
print("2. 实现一个类装饰器，记录所有方法的调用次数")
print("3. 设计一个属性验证元类，自动验证类属性的类型")
print("4. 使用元编程创建一个简单的配置系统，支持从不同来源加载配置")
