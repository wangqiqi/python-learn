# -*- coding: utf-8 -*-
"""魔法属性的掌控者：描述符魔法详解

学习目标：
- 掌握描述符协议的基本概念和实现方法
- 理解数据描述符与非数据描述符的区别
- 学习描述符的工作原理和调用机制
- 了解描述符在Python内置特性中的应用
- 能够在实际项目中创建和使用自定义描述符

学徒注意事项：
- 重点关注__get__、__set__和__delete__方法的实现
- 练习时注意描述符的优先级规则
- 可尝试使用描述符实现属性验证和计算属性
"""
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法属性的掌控者世界！✨")
    print("正在打开描述符魔法书...")
    for i in range(5):
        print("🔮" * (i + 1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 描述符魔法书已完全打开！\n")


show_magic_intro()

# 一、基本描述符协议


# 魔法属性描述符：实现基本的描述符协议
class MagicAttribute:
    def __init__(self, name="魔法属性", default=None):
        self.name = name
        self.default = default
        self.private_name = f"_{name}_value"
        print(f"✨ 魔法属性 '{name}' 已创建")

    def __get__(self, instance, owner):
        """获取属性值的魔法方法"""
        if instance is None:
            # 当通过类访问时，返回描述符本身
            return self
        # 如果实例中没有该属性，则返回默认值
        value = getattr(instance, self.private_name, self.default)
        print(f"📖 读取魔法属性 '{self.name}': {value}")
        return value

    def __set__(self, instance, value):
        """设置属性值的魔法方法"""
        print(f"✏️ 设置魔法属性 '{self.name}': {value}")
        setattr(instance, self.private_name, value)

    def __delete__(self, instance):
        """删除属性值的魔法方法"""
        if hasattr(instance, self.private_name):
            print(f"🗑️ 删除魔法属性 '{self.name}'")
            delattr(instance, self.private_name)
        else:
            print(f"⚠️ 警告: 尝试删除不存在的魔法属性 '{self.name}'")


# 使用魔法描述符
class MagicSpellBook:
    # 定义魔法属性
    spell_name = MagicAttribute("spell_name", "未知魔法")
    damage = MagicAttribute("damage", 0)
    mana_cost = MagicAttribute("mana_cost", 0)

    def __init__(self, spell_name=None, damage=None, mana_cost=None):
        print("📚 魔法咒语书已创建")
        if spell_name is not None:
            self.spell_name = spell_name
        if damage is not None:
            self.damage = damage
        if mana_cost is not None:
            self.mana_cost = mana_cost


# 测试基本描述符功能
print("=== 基本描述符协议示例 ===")
fireball = MagicSpellBook("火球术", 100, 25)
print(f"当前魔法: {fireball.spell_name}")
print(f"魔法伤害: {fireball.damage}")
print(f"魔法消耗: {fireball.mana_cost}")

# 修改魔法属性
print("\n准备升级魔法属性...")
fireball.damage = 150
fireball.mana_cost = 35

# 删除魔法属性
print("\n准备删除魔法名称属性...")
del fireball.spell_name
print(f"删除后的魔法名称: {fireball.spell_name}")

# 二、非数据描述符示例


# 魔法方法描述符：非数据描述符的例子（只有__get__方法）
class MagicMethodDescriptor:
    def __init__(self, func):
        self.func = func
        self.name = func.__name__
        print(f"🧙‍♂️ 魔法方法描述符 '{self.name}' 已创建")

    def __get__(self, instance, owner):
        """获取方法的魔法方法"""
        if instance is None:
            return self

        # 返回一个绑定到实例的方法
        def bound_method(*args, **kwargs):
            print(f"✨ 执行魔法方法 '{self.name}'")
            return self.func(instance, *args, **kwargs)

        return bound_method


# 使用魔法方法描述符
class Wizard:
    def __init__(self, name):
        self.name = name
        print(f"🧙 魔法师 '{name}' 已出现")

    @MagicMethodDescriptor
    def cast_spell(self, spell_name):
        """施放魔法"""
        return f"{self.name} 施放了 {spell_name}！"

    @MagicMethodDescriptor
    def meditate(self):
        """冥想恢复魔力"""
        return f"{self.name} 正在冥想，魔力正在恢复..."


# 测试非数据描述符
print("\n=== 非数据描述符示例 ===")
gandalf = Wizard("甘道夫")
print(gandalf.cast_spell("闪电术"))
print(gandalf.meditate())

# 三、惰性计算描述符


# 惰性计算描述符：只在第一次访问时计算值，之后缓存结果
class LazyMagicProperty:
    def __init__(self, func):
        self.func = func
        self.name = func.__name__
        self.cache_name = f"_cached_{func.__name__}"
        print(f"🔮 惰性魔法属性 '{self.name}' 已创建")

    def __get__(self, instance, owner):
        """惰性获取属性值"""
        if instance is None:
            return self

        # 检查缓存中是否已有结果
        if not hasattr(instance, self.cache_name):
            # 第一次访问，计算并缓存结果
            print(f"🧪 正在计算惰性魔法属性 '{self.name}' 的值...")
            value = self.func(instance)
            setattr(instance, self.cache_name, value)
            print(f"💾 惰性魔法属性 '{self.name}' 的值已缓存")
        else:
            print(f"🔍 从缓存中读取惰性魔法属性 '{self.name}' 的值")

        return getattr(instance, self.cache_name)


# 使用惰性计算描述符
class MagicLibrary:
    def __init__(self, books_count):
        self.books_count = books_count
        print(f"🏛️ 魔法图书馆已创建，包含 {books_count} 本魔法书")

    @LazyMagicProperty
    def spell_count(self):
        """计算图书馆中所有魔法书包含的咒语总数（模拟耗时操作）"""
        print(f"📚 正在统计 {self.books_count} 本魔法书中的咒语数量...")
        # 模拟耗时计算
        total_spells = self.books_count * 23  # 假设每本书平均有23个咒语
        print(f"✅ 咒语统计完成！")
        return total_spells

    @LazyMagicProperty
    def powerful_spells_count(self):
        """计算强力咒语的数量（模拟耗时操作）"""
        print(f"🌟 正在筛选强力咒语...")
        # 模拟耗时计算
        powerful_count = self.spell_count // 5  # 假设20%的咒语是强力咒语
        print(f"✅ 强力咒语筛选完成！")
        return powerful_count


# 测试惰性计算描述符
print("\n=== 惰性计算描述符示例 ===")
central_library = MagicLibrary(1000)

# 第一次访问，会触发计算
print(f"图书馆中的咒语总数: {central_library.spell_count}")

# 第二次访问，直接从缓存读取
print(f"再次访问咒语总数: {central_library.spell_count}")

# 访问依赖于其他惰性属性的属性
print(f"图书馆中的强力咒语数量: {central_library.powerful_spells_count}")

# 四、属性类型验证描述符


# 类型验证描述符：确保属性值符合指定类型
class TypedMagicAttribute:
    def __init__(self, name, expected_type, default=None):
        self.name = name
        self.expected_type = expected_type
        self.default = default
        self.private_name = f"_{name}_value"
        # 处理单个类型或类型元组的情况
        if isinstance(expected_type, tuple):
            type_names = ", ".join(t.__name__ for t in expected_type)
            print(
                f"🔒 类型验证魔法属性 '{name}' 已创建，期望类型: {type_names}"
            )
        else:
            print(
                f"🔒 类型验证魔法属性 '{name}' 已创建，期望类型: {expected_type.__name__}"
            )

    def __get__(self, instance, owner):
        """获取属性值"""
        if instance is None:
            return self
        return getattr(instance, self.private_name, self.default)

    def __set__(self, instance, value):
        """设置属性值并验证类型"""
        # 如果值为None且有默认值，则使用默认值
        if value is None and self.default is not None:
            setattr(instance, self.private_name, self.default)
            return

        # 检查值的类型是否符合要求
        if not isinstance(value, self.expected_type):
            # 处理单个类型或类型元组的情况
            if isinstance(self.expected_type, tuple):
                expected_type_names = ", ".join(
                    t.__name__ for t in self.expected_type
                )
            else:
                expected_type_names = self.expected_type.__name__
            raise TypeError(
                f"❌ 魔法属性 '{self.name}' 期望类型为 '{expected_type_names}'，但收到 '{type(value).__name__}'"
            )

        setattr(instance, self.private_name, value)
        print(f"✅ 魔法属性 '{self.name}' 已设置为 {value}")


# 使用类型验证描述符
class MagicPotion:
    # 定义带类型验证的属性
    name = TypedMagicAttribute("name", str, "未知药水")
    strength = TypedMagicAttribute("strength", (int, float), 0.0)
    ingredients = TypedMagicAttribute("ingredients", list, [])
    is_rare = TypedMagicAttribute("is_rare", bool, False)

    def __init__(
        self, name=None, strength=None, ingredients=None, is_rare=None
    ):
        print("🧪 魔法药水已创建")
        if name is not None:
            self.name = name
        if strength is not None:
            self.strength = strength
        if ingredients is not None:
            self.ingredients = ingredients
        if is_rare is not None:
            self.is_rare = is_rare

    def __str__(self):
        return f"{self.name} (强度: {self.strength}, 稀有度: {self.is_rare})\n  成分: {', '.join(self.ingredients)}"


# 测试类型验证描述符
print("\n=== 属性类型验证描述符示例 ===")
health_potion = MagicPotion()
health_potion.name = "治疗药水"
health_potion.strength = 50.5  # 正确类型
health_potion.ingredients = ["魔法蘑菇", "泉水", "太阳花"]  # 正确类型
health_potion.is_rare = True  # 正确类型
print(f"\n创建的药水信息:\n{health_potion}")

# 尝试设置错误类型的值
try:
    print("\n尝试设置错误类型的值...")
    health_potion.strength = "非常强"
    print("这行不应该被执行到！")
except TypeError as e:
    print(f"❌ 捕获到类型错误: {e}")

# 五、描述符的实际应用场景


# 魔法学院等级系统：使用描述符实现属性验证和计算
class MagicLevelAttribute:
    def __init__(self, name, min_value=1, max_value=100):
        self.name = name
        self.min_value = min_value
        self.max_value = max_value
        self.private_name = f"_{name}_value"
        print(
            f"🎯 魔法等级属性 '{name}' 已创建，范围: {min_value}-{max_value}"
        )

    def __get__(self, instance, owner):
        return getattr(instance, self.private_name, self.min_value)

    def __set__(self, instance, value):
        # 验证值是否在允许的范围内
        if not isinstance(value, int):
            raise TypeError(f"❌ 魔法等级必须是整数类型！")
        if value < self.min_value or value > self.max_value:
            raise ValueError(
                f"❌ 魔法等级必须在 {self.min_value} 到 {self.max_value} 之间！"
            )

        setattr(instance, self.private_name, value)
        # 自动更新等级描述
        instance.level_description = self.get_level_description(value)
        print(
            f"✨ 魔法等级 '{self.name}' 已更新为 {value}: {instance.level_description}"
        )

    def get_level_description(self, level):
        """根据等级返回描述"""
        if level < 20:
            return "魔法学徒"
        elif level < 40:
            return "初级魔法师"
        elif level < 60:
            return "中级魔法师"
        elif level < 80:
            return "高级魔法师"
        else:
            return "传奇魔法师"


# 使用描述符构建的完整魔法学院学生类
class MagicAcademyStudent:
    # 使用描述符定义属性
    magic_level = MagicLevelAttribute("magic_level", 1, 100)
    theory_score = TypedMagicAttribute("theory_score", (int, float), 0.0)
    practical_score = TypedMagicAttribute("practical_score", (int, float), 0.0)

    def __init__(self, name, magic_level=1):
        self.name = name
        self.magic_level = magic_level
        self.level_description = "魔法学徒"  # 初始描述
        print(f"🧙‍♂️ 魔法学院学生 '{name}' 已注册")

    @LazyMagicProperty
    def overall_score(self):
        """计算综合评分（理论60% + 实践40%）"""
        score = (self.theory_score * 0.6) + (self.practical_score * 0.4)
        print(f"📊 计算综合评分: {score:.1f}")
        return score

    def __str__(self):
        return f"{self.name}: {self.level_description} (等级: {self.magic_level})\n  理论成绩: {self.theory_score}, 实践成绩: {self.practical_score}, 综合评分: {self.overall_score:.1f}"


# 测试完整应用场景
print("\n=== 描述符实际应用场景示例 ===")
harry = MagicAcademyStudent("哈利", 15)
harry.theory_score = 85.5
harry.practical_score = 90
print(f"\n学生信息:\n{harry}")

# 升级等级，观察自动更新
print("\n学生完成了高级魔法课程，升级啦！")
harry.magic_level = 25
print(f"\n升级后的学生信息:\n{harry}")

# 魔法课堂总结
print("\n🧙‍♂️ 魔法课堂总结：")
print("1. 🔮 描述符是实现了 __get__、__set__ 或 __delete__ 方法的对象")
print("2. 📊 数据描述符：同时实现了 __get__ 和 __set__ 的描述符")
print("3. 📄 非数据描述符：只实现了 __get__ 的描述符（通常是方法）")
print("4. 💾 惰性计算：使用描述符可以实现属性的惰性计算和缓存")
print("5. 🔒 类型验证：描述符可以强制属性类型和值的有效性")
print("6. 🧩 实际应用：描述符常用于属性验证、计算属性、代理模式等场景")
print(
    "7. ⚡ Python内置装饰器：@property、@classmethod、@staticmethod 都是基于描述符实现的"
)

# 魔法练习挑战
print("\n🎯 魔法练习挑战：")
print("1. 创建一个RangeValidator描述符，验证数值在指定范围内")
print("2. 实现一个ReadOnly描述符，禁止修改已设置的属性")
print("3. 创建一个Loggable描述符，记录所有属性的访问和修改操作")
print("4. 使用描述符实现一个简单的ORM（对象关系映射）系统的属性映射功能")
