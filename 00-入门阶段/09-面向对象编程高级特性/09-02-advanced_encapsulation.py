# -*- coding: utf-8 -*-
"""魔法宝藏的守护者：高级封装技术魔法详解

学习目标：
- 掌握Python私有属性与私有方法的实现方式
- 理解保护属性与保护方法的命名约定
- 学习属性装饰器(@property)的高级用法
- 了解描述符(descriptor)的基本原理和应用
- 掌握封装在实际开发中的最佳实践

学徒注意事项：
- 重点关注属性装饰器的getter、setter和deleter用法
- 练习时注意私有成员的命名规则和访问限制
- 可尝试设计包含完整封装机制的类
"""
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法宝藏的守护者世界！✨")
    print("正在打开魔法封装卷轴...")
    for i in range(5):
        print("🔮" * (i + 1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 魔法封装卷轴已完全打开！\n")


show_magic_intro()

# 一、魔法属性访问控制


# 魔法日志对象：记录所有属性访问和修改操作
class LoggingMagicObject:
    def __init__(self):
        self._attributes = {}  # 内部魔法字典，存储实际属性
        print("✨ 魔法日志对象已创建，将记录所有属性操作")

    def __getattr__(self, name):
        """当访问不存在的魔法属性时调用"""
        if name in self._attributes:
            print(f"📖 读取魔法属性: '{name}' = {self._attributes[name]}")
            return self._attributes[name]
        else:
            print(f"⚠️ 警告: 尝试访问不存在的魔法属性 '{name}'")
            return None

    def __setattr__(self, name, value):
        """当设置魔法属性时调用"""
        if name == "_attributes":
            # 直接设置内部字典，避免无限递归
            super().__setattr__(name, value)
        else:
            print(f"✏️ 设置魔法属性: '{name}' = {value}")
            self._attributes[name] = value

    def __delattr__(self, name):
        """当删除魔法属性时调用"""
        if name == "_attributes":
            super().__delattr__(name)
        elif name in self._attributes:
            print(f"🗑️ 删除魔法属性: '{name}'")
            del self._attributes[name]
        else:
            print(f"⚠️ 警告: 尝试删除不存在的魔法属性 '{name}'")


# 测试魔法属性访问控制
print("=== 魔法属性访问控制示例 ===")
spell_book = LoggingMagicObject()
spell_book.spell_name = "火球术"
spell_book.damage = 100
spell_book.mana_cost = 25

# 读取已存在的属性
print(f"当前魔法名称: {spell_book.spell_name}")

# 读取不存在的属性
print(f"魔法元素类型: {spell_book.element_type}")

# 删除属性
print("准备删除魔法消耗属性...")
del spell_book.mana_cost
print(f"尝试再次访问已删除的属性: {spell_book.mana_cost}")

# 二、魔法属性访问拦截器


# 魔法门禁对象：控制对不同类型属性的访问权限
class MagicAccessControl:
    def __init__(self):
        self.public_spell = "这是一个公共魔法咒语，可以自由访问"
        self._protected_spell = (
            "这是一个受保护的魔法咒语，只有内部魔法师可以修改"
        )
        self.__private_spell = "这是一个私密魔法咒语，不允许直接访问"
        print("🔒 魔法门禁对象已创建，将严格控制属性访问权限")

    def __getattribute__(self, name):
        """每次访问魔法属性时都会调用此拦截器"""
        print(f"🔍 检测到对魔法属性 '{name}' 的访问请求")

        if name.startswith("__") and not name.endswith("__"):
            # 拦截对私有魔法属性的直接访问
            raise AttributeError(
                f"🚫 不允许直接访问私有魔法属性 '{name}'！\n请通过适当的魔法方法或名称修饰后的名称访问。"
            )

        # 使用super()获取属性值，避免无限递归
        return super().__getattribute__(name)

    def get_private_spell(self):
        """通过魔法方法安全地获取私有魔法咒语"""
        print("🔑 使用魔法钥匙打开了私密咒语的保护屏障")
        return self.__private_spell

    def set_private_spell(self, new_spell):
        """通过魔法方法安全地修改私有魔法咒语"""
        print("📜 使用魔法卷轴更新了私密咒语")
        self.__private_spell = new_spell


# 测试魔法属性访问拦截器
print("\n=== 魔法属性访问拦截器示例 ===")
access_obj = MagicAccessControl()

# 访问公共属性 - 允许
print(f"\n访问公共魔法咒语:")
print(access_obj.public_spell)

# 访问受保护属性 - 可以访问但不建议直接修改
print(f"\n访问受保护魔法咒语:")
print(access_obj._protected_spell)

# 尝试直接访问私有属性 - 将被拦截
print(f"\n尝试直接访问私密魔法咒语:")
try:
    print(access_obj.__private_spell)
except AttributeError as e:
    print(f"❌ 访问被拒绝: {e}")

# 通过魔法方法访问私有属性
print(f"\n通过魔法方法访问私密魔法咒语:")
print(access_obj.get_private_spell())

# 通过名称修饰后的名称访问私有属性（Python内部机制）
print(f"\n通过名称修饰后的名称访问私密魔法咒语:")
print(f"(魔法学院提示: 这种方式不推荐，违背了封装的魔法原则)")
print(access_obj._MagicAccessControl__private_spell)

# 更新私有属性
print(f"\n通过魔法方法更新私密魔法咒语:")
access_obj.set_private_spell("新的私密魔法咒语 - 隐形术")
print(f"更新后的私密咒语: {access_obj.get_private_spell()}")

# 三、魔法代理模式实现


# 魔法代理：为其他对象提供一个代理以控制对这个对象的访问
class MagicProxy:
    def __init__(self, target):
        self._target = target  # 被代理的目标对象
        print(
            f"🔮 魔法代理已创建，将代表对象 '{type(target).__name__}' 进行交互"
        )

    def __getattr__(self, name):
        """代理获取属性的请求"""
        if hasattr(self._target, name):
            print(f"🔄 代理转发属性访问请求: '{name}'")
            attr = getattr(self._target, name)

            # 如果是方法，返回包装后的方法
            if callable(attr):

                def wrapped_method(*args, **kwargs):
                    print(f"✨ 代理执行目标对象的方法: '{name}'")
                    return attr(*args, **kwargs)

                return wrapped_method
            return attr
        else:
            raise AttributeError(f"❌ 目标对象没有属性 '{name}'")

    def __setattr__(self, name, value):
        """代理设置属性的请求"""
        if name == "_target":
            super().__setattr__(name, value)
        else:
            print(f"🔄 代理转发属性设置请求: '{name}' = {value}")
            setattr(self._target, name, value)


# 测试魔法代理模式
print("\n=== 魔法代理模式示例 ===")


# 定义一个简单的魔法对象作为被代理的目标
class SimpleMagicBox:
    def __init__(self):
        self.contents = []
        print("📦 简单魔法盒已创建")

    def add_item(self, item):
        """向魔法盒中添加物品"""
        self.contents.append(item)
        print(f"🎁 已向魔法盒中添加物品: {item}")

    def remove_item(self, item):
        """从魔法盒中移除物品"""
        if item in self.contents:
            self.contents.remove(item)
            print(f"🧹 已从魔法盒中移除物品: {item}")
            return True
        return False


# 创建被代理对象和代理对象
magic_box = SimpleMagicBox()
proxy = MagicProxy(magic_box)

# 通过代理访问和修改属性
proxy.add_item("魔法宝石")
proxy.add_item("神秘卷轴")
print(f"📋 魔法盒当前内容: {proxy.contents}")
proxy.remove_item("魔法宝石")
print(f"📋 魔法盒更新后内容: {proxy.contents}")

# 魔法课堂总结
print("\n🧙‍♂️ 魔法课堂总结：")
print("1. 🧩 __getattr__ 魔法：当访问不存在的属性时被调用")
print("2. 📝 __setattr__ 魔法：当设置任何属性时都会被调用")
print("3. 🗑️ __delattr__ 魔法：当删除任何属性时都会被调用")
print(
    "4. 🔍 __getattribute__ 魔法：每次访问属性时都会被调用，是属性访问的第一道防线"
)
print("5. 🔒 私有属性：以双下划线开头的属性会被Python自动名称修饰")
print("6. 🎭 代理模式：通过魔法方法可以轻松实现代理模式，控制对目标对象的访问")
print("7. ⚠️ 注意事项：在这些方法中使用super()避免无限递归")

# 魔法练习挑战
print("\n🎯 魔法练习挑战：")
print("1. 创建一个MagicSafe类，使用__getattribute__保护所有私有属性")
print("2. 为MagicSafe添加__setattr__验证所有属性设置的有效性")
print("3. 实现一个魔法审计代理，记录对目标对象的所有操作")
print(
    "4. 创建一个只读的魔法对象视图，通过重写__setattr__和__delattr__来禁止修改"
)
