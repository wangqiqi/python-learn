# -*- coding: utf-8 -*-
"""魔法主题标题：魔法学院的特殊课程 - 类装饰器与属性装饰器

学习目标：
- 理解类装饰器的实现原理和使用方法
- 掌握带参数的类装饰器的设计和应用
- 学会使用属性装饰器管理类属性的访问和修改
- 了解这些高级装饰器在实际项目中的应用场景

学徒注意事项：
- 类装饰器可以维护状态信息，适合需要记录历史或计数的场景
- 带参数的类装饰器提供了更大的灵活性和可配置性
- 属性装饰器可以控制属性的读写行为，实现数据封装和验证
- 这些高级装饰器在框架和库的开发中尤为常见
"""

import functools
import sys
import time
import os

# 清屏魔法
def clear_screen():
    """使用魔法清除屏幕上的所有内容"""
    # 根据不同操作系统使用不同的清屏命令
    os.system('cls' if os.name == 'nt' else 'clear')

# 魔法开场动画
def show_magic_intro():
    """显示魔法学院的欢迎动画"""
    print("\n" + "="*50)
    print("🌟 欢迎来到装饰器魔法学院 🌟")
    print("🧙‍♂️ 魔法学院的特殊课程 - 类装饰器与属性装饰器 🧙‍♀️")
    print("="*50)
    
    for i in range(3):
        sys.stdout.write("\r正在准备高级魔法书... " + "✨"*(i+1))
        sys.stdout.flush()
        time.sleep(0.5)
    print("\n\n")

# 1. 神奇的魔法生物装饰器
class MagicCreatureDecorator:
    """一个魔法生物形态的装饰器
    
    魔法功能：召唤魔法生物为咒语提供魔力加成，同时记录咒语的使用次数
    
    说明:
        这是一个类形式的装饰器，它可以维护状态信息，
        比如记录魔法被施展的次数
    
    示例:
        >>> @MagicCreatureDecorator
        ... def summon_dragon_spell(location):
        ...     return f"🐉 巨龙已在{location}被成功召唤！"
        >>> summon_dragon_spell("山顶")
        🐉 魔法生物已被召唤！这是第1次使用summon_dragon_spell魔法
        🧙‍♂️ 魔法参数: args=('山顶',), kwargs={}
        '🐉 巨龙已在山顶被成功召唤！'
    """
    def __init__(self, spell):
        self.spell = spell
        self.cast_count = 0  # 记录施法次数
        functools.update_wrapper(self, spell)  # 保留原函数信息
        
    def __call__(self, *args, **kwargs):
        self.cast_count += 1
        print(f"🐉 魔法生物已被召唤！这是第{self.cast_count}次使用{self.spell.__name__}魔法")
        print(f"🧙‍♂️ 魔法参数: args={args}, kwargs={kwargs}")
        return self.spell(*args, **kwargs)

@MagicCreatureDecorator
def summon_dragon_spell(location):
    """召唤巨龙的魔法咒语
    
    参数:
        location: 召唤巨龙的地点
    
    返回:
        str: 召唤结果的描述
    """
    return f"🐉 巨龙已在{location}被成功召唤！"

# 2. 带参数的类装饰器魔法
class EnchantmentDecorator:
    """带有魔法属性的类装饰器
    
    魔法功能：为武器或物品附加不同类型的魔法属性，增强其能力
    
    参数:
        enchantment_type: 魔法属性的类型
    
    说明:
        这是一个带参数的类装饰器，允许在装饰函数时传入配置参数，
        使得装饰器更加灵活和可配置
    
    示例:
        >>> @EnchantmentDecorator("火焰强化")
        ... def weapon_enchantment_spell(weapon):
        ...     return f"🗡️ {weapon}已被附加魔法属性！"
        >>> weapon_enchantment_spell("精钢长剑")
        '✨ [火焰强化] 🗡️ 精钢长剑已被附加魔法属性！'
        
        >>> @EnchantmentDecorator("冰霜守护")
        ... def shield_enchantment_spell(shield):
        ...     return f"🛡️ {shield}已被附加魔法属性！"
        >>> shield_enchantment_spell("魔法盾牌")
        '✨ [冰霜守护] 🛡️ 魔法盾牌已被附加魔法属性！'
    """
    def __init__(self, enchantment_type):
        self.enchantment_type = enchantment_type  # 魔法属性类型
        
    def __call__(self, spell):
        @functools.wraps(spell)
        def wrapper(*args, **kwargs):
            result = spell(*args, **kwargs)
            return f"✨ [{self.enchantment_type}] {result}"
        return wrapper

@EnchantmentDecorator("火焰强化")
def weapon_enchantment_spell(weapon):
    """为武器附加魔法属性的咒语
    
    参数:
        weapon: 需要附加魔法属性的武器
    
    返回:
        str: 附加魔法属性后的描述
    """
    return f"🗡️ {weapon}已被附加魔法属性！"

# 3. 魔法属性装饰器
class MagicItem:
    """一个具有魔法属性的物品类
    
    魔法功能：通过属性装饰器(property)控制魔法物品属性的访问和修改，实现魔力值的安全管理
    
    说明:
        这个类展示了如何使用属性装饰器(property)来管理类属性的访问和修改，
        实现数据封装、验证和计算属性等功能
    
    示例:
        >>> magic_sword = MagicItem(80)
        >>> print(magic_sword.magic_power)  # 获取魔力值
        🔮 正在读取魔法物品的魔力值...
        80
        >>> magic_sword.magic_power = 120   # 修改魔力值
        ✨ 正在为魔法物品注入120点魔力值...
        >>> print(magic_sword.status)       # 获取计算属性
        🌟 魔法物品处于超强状态！
        >>> try:
        ...     magic_sword.magic_power = -10  # 尝试设置无效值
        ... except ValueError as e:
        ...     print(e)
        🚫 魔力值不能为负数！
    """
    def __init__(self, magic_power):
        self._magic_power = magic_power  # 使用下划线表示私有属性
        
    @property
    def magic_power(self):
        """获取魔法物品的魔力值
        
        返回:
            int: 魔法物品当前的魔力值
        """
        print("🔮 正在读取魔法物品的魔力值...")
        return self._magic_power
        
    @magic_power.setter
    def magic_power(self, value):
        """设置魔法物品的魔力值
        
        参数:
            value: 要设置的新魔力值
        
        异常:
            ValueError: 当魔力值为负数时抛出
        """
        if value < 0:
            raise ValueError("🚫 魔力值不能为负数！")
        print(f"✨ 正在为魔法物品注入{value}点魔力值...")
        self._magic_power = value
        
    @property
    def status(self):
        """获取魔法物品的状态(计算属性)
        
        返回:
            str: 基于当前魔力值的状态描述
        """
        if self._magic_power > 100:
            return "🌟 魔法物品处于超强状态！"
        elif self._magic_power > 50:
            return "✨ 魔法物品状态良好"
        else:
            return "💧 魔法物品魔力不足，需要充能"

# 测试类装饰器和属性装饰器效果
def test_class_decorators():
    """测试类装饰器和属性装饰器的效果，包含互动环节和知识小测试"""
    clear_screen()  # 使用清屏魔法
    show_magic_intro()
    
    print("📜 第四章：魔法学院的特殊课程 - 类装饰器与属性装饰器\n")
    print("在这一章节，我们将学习装饰器的高级应用形式——类装饰器和属性装饰器，")
    print("它们能够为我们的魔法提供更加强大和灵活的增强效果！\n")
    
    # 测试类装饰器效果
    print("[示例10] 类装饰器效果：")
    print("类装饰器是一种使用类来实现的装饰器，它可以维护状态信息，")
    print("比如记录魔法被施展的次数。让我们召唤几次巨龙看看效果：\n")
    print(f"魔法名称: {summon_dragon_spell.__name__}")
    print(f"魔法描述: {summon_dragon_spell.__doc__}")
    print(summon_dragon_spell("山顶"))
    print(summon_dragon_spell("城堡上空"))
    print("\n" + "-"*50 + "\n")
    
    # 测试带参数的类装饰器效果
    print("[示例11] 带参数的类装饰器效果：")
    print("带参数的类装饰器更加灵活，可以在装饰函数时传入配置参数，")
    print("比如为武器附加不同类型的魔法属性：\n")
    print(weapon_enchantment_spell("精钢长剑"))
    print("\n" + "-"*50 + "\n")
    
    # 测试属性装饰器效果
    print("[示例12] 属性装饰器效果：")
    print("属性装饰器(property)可以帮助我们控制类属性的访问和修改，")
    print("实现数据封装、验证和计算属性等高级功能：\n")
    magic_sword = MagicItem(80)
    print(f"魔法剑的魔力值: {magic_sword.magic_power}")
    print(f"魔法剑的状态: {magic_sword.status}")

    # 尝试修改魔力值
    magic_sword.magic_power = 120
    print(f"增强后的魔力值: {magic_sword.magic_power}")
    print(f"增强后的状态: {magic_sword.status}")

    try:
        # 尝试设置无效的魔力值
        magic_sword.magic_power = -10
    except ValueError as e:
        print(f"值错误: {e}")
    print("\n" + "-"*50 + "\n")
    
    # 类装饰器和属性装饰器的工作原理和应用场景
    print("\n💡 魔法奥秘解析：类装饰器和属性装饰器的工作原理\n")
    print("1. 类装饰器魔法：通过类实例来装饰函数，可以维护状态信息，适合需要计数或跟踪历史的场景\n")
    print("   魔法原理：当一个函数被类装饰器装饰后，实际上是用类的实例替换了原函数\n")
    print("2. 带参数的类装饰器魔法：提供了更大的灵活性，可以根据参数定制装饰行为\n")
    print("   魔法原理：当使用带参数的装饰器时，先调用装饰器类创建实例，再用该实例装饰函数\n")
    print("3. 属性装饰器魔法：允许我们控制类属性的访问、修改和删除，实现数据封装和验证\n")
    print("   魔法原理：@property装饰器将类方法转换为类属性，实现了属性的getter方法\n")
    print("4. 计算属性魔法：通过@property装饰器可以创建动态计算的属性，根据其他属性的值自动更新\n")
    print("5. 这些高级装饰器在框架开发、ORM工具和API设计中尤为常见\n")
    
    print("\n🎉 类装饰器与属性装饰器模块学习完成！\n")
    
    # 知识小测试
    print("🧠 魔法知识小测试：\n")
    
    # 问题1
    print("问题1：以下哪个是属性装饰器的正确用法？")
    print("A. @property")
    print("B. @decorator(param)")
    answer1 = input("请选择答案(A/B): ").lower()
    if answer1 == 'a':
        print("✅ 回答正确！@property是属性装饰器的正确用法。\n")
    else:
        print("❌ 回答错误！正确答案是A：@property。\n")
    
    # 问题2
    print("问题2：类装饰器相比函数装饰器的主要优势是什么？")
    print("A. 速度更快")
    print("B. 可以维护状态信息")
    answer2 = input("请选择答案(A/B): ").lower()
    if answer2 == 'b':
        print("✅ 回答正确！类装饰器可以维护状态信息。\n")
    else:
        print("❌ 回答错误！正确答案是B：可以维护状态信息。\n")
    
    # 问题3
    print("问题3：带参数的类装饰器中，哪个方法会接收被装饰的函数？")
    print("A. __init__")
    print("B. __call__")
    answer3 = input("请选择答案(A/B): ").lower()
    if answer3 == 'b':
        print("✅ 回答正确！__call__方法接收被装饰的函数。\n")
    else:
        print("❌ 回答错误！正确答案是B：__call__。\n")
    
    input("\n按回车键继续学习下一模块...")
    
    # 清理屏幕
    clear_screen()

if __name__ == "__main__":
    """当直接运行此模块时，启动类装饰器与属性装饰器的学习课程"""
    clear_screen()  # 使用清屏魔法
    
    # 魔法学院欢迎信息
    print("""
🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟

        🧙‍♂️ 欢迎来到Python魔法学院 - 高级装饰器课程 🧙‍♀️
        
        📚 当前课程: 类装饰器与属性装饰器的魔法奥秘
        
        这是装饰器魔法的高级课程，你将学习如何使用类来创建装饰器，
        以及如何使用属性装饰器来控制类属性的访问和修改。
        
        通过本课程的学习，你将掌握更强大、更灵活的装饰器魔法，
        为你的Python编程之路增添更多可能性！
        
        准备好了吗？让我们开始这段奇妙的魔法之旅吧！
        
🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟🌟
        """)
    
    # 等待用户准备就绪
    input("按回车键开始探索类装饰器与属性装饰器的魔法世界...")
    
    # 启动测试函数
    test_class_decorators()