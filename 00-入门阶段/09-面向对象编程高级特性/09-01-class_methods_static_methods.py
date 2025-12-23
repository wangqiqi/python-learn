# -*- coding: utf-8 -*-
"""魔法师的工具箱：类方法与静态方法魔法详解

学习目标：
- 掌握Python类方法的定义与使用方法
- 理解静态方法的概念和适用场景
- 区分实例方法、类方法和静态方法的差异
- 学习在不同场景下选择合适的方法类型
- 能够在实际项目中灵活应用各类方法

学徒注意事项：
- 重点关注@classmethod和@staticmethod装饰器的使用
- 练习时注意各类方法可以访问的成员变量差异
- 可尝试设计包含多种方法类型的综合类
"""
import time

# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法师的工具箱！✨")
    print("正在打开魔法方法卷轴...")
    for i in range(5):
        print("🔮" * (i+1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 魔法方法卷轴已完全打开！\n")

show_magic_intro()

# 一、类方法：与类绑定的魔法

# 魔法汽车工厂：使用类方法创建和跟踪汽车实例
class MagicCar:
    total_cars = 0  # 类魔法变量，用于跟踪创建的汽车总数
    
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        MagicCar.total_cars += 1  # 每创建一辆魔法车，总数加1
        print(f"✨ 魔法车已召唤: {brand} {model}")
    
    @classmethod
    def get_total_cars(cls):
        """获取已召唤的魔法车总数"""
        return cls.total_cars
    
    @classmethod
    def create_from_enchanted_string(cls, car_string):
        """从魔法字符串中召唤一辆新的魔法车（工厂方法）"""
        brand, model = car_string.split(",")
        return cls(brand.strip(), model.strip())

# 测试类方法的魔法
print("=== 类方法魔法展示 ===")
car1 = MagicCar("飞天扫帚", "光轮2000")
car2 = MagicCar("魔法马车", "南瓜特快")
print(f"📊 已召唤的魔法车总数: {MagicCar.get_total_cars()}")
print(f"📊 通过实例查看总数: {car1.get_total_cars()}")

# 使用魔法工厂方法创建新的魔法车
car3 = MagicCar.create_from_enchanted_string("魔法飞毯, 波斯传奇")
print(f"📊 新增后魔法车总数: {MagicCar.get_total_cars()}")
print(f"🚗 新召唤的魔法车: {car3.brand} {car3.model}")

# 二、静态方法：无状态的辅助魔法

# 魔法数学工具：提供与魔法数学相关的通用功能
class MagicMathUtils:
    @staticmethod
    def add_spells(a, b):
        """将两个魔法能量相加"""
        return a + b
    
    @staticmethod
    def multiply_potions(a, b):
        """将两个魔法药剂的效力相乘"""
        return a * b
    
    @staticmethod
    def is_even_magic_number(number):
        """检查一个数字是否为魔法偶数"""
        return number % 2 == 0
    
    @staticmethod
    def calculate_magic_power(level, experience):
        """计算魔法师的总魔力值"""
        return level * 10 + experience // 100

# 测试静态方法的魔法
print("\n=== 静态方法魔法展示 ===")
spell_result = MagicMathUtils.add_spells(5, 3)
potion_result = MagicMathUtils.multiply_potions(4, 6)
print(f"✨ 魔法能量相加结果: {spell_result}")
print(f"🧪 魔法药剂效力相乘结果: {potion_result}")
print(f"🔢 数字10是否为魔法偶数: {MagicMathUtils.is_even_magic_number(10)}")
print(f"⚡ 5级魔法师(经验250)的魔力值: {MagicMathUtils.calculate_magic_power(5, 250)}")

# 三、属性装饰器：将方法变为魔法属性

# 魔法水晶球：使用属性装饰器保护和计算魔法属性
class MagicCrystalBall:
    def __init__(self, radius):
        self._radius = radius  # 使用下划线表示这是一个内部魔法属性
        print(f"🔮 新的魔法水晶球已创建，半径: {radius}")
    
    @property
    def radius(self):
        """获取魔法水晶球的半径"""
        return self._radius
    
    @radius.setter
    def radius(self, value):
        """设置魔法水晶球的半径，确保半径为正数"""
        if value > 0:
            print(f"✨ 魔法水晶球半径已变更为: {value}")
            self._radius = value
        else:
            raise ValueError("❌ 魔法水晶球半径必须为正数！")
    
    @property
    def magical_energy(self):
        """计算魔法水晶球蕴含的魔法能量（只读属性）"""
        import math
        energy = math.pi * self._radius ** 3  # 能量与半径的立方成正比
        print(f"💫 魔法水晶球当前蕴含的魔法能量: {energy:.2f}")
        return energy
    
    @property
    def surface_area(self):
        """计算魔法水晶球的表面积（只读属性）"""
        import math
        area = 4 * math.pi * self._radius ** 2
        return area

# 测试属性装饰器的魔法
print("\n=== 属性装饰器魔法展示 ===")
crystal = MagicCrystalBall(5)
print(f"🔮 当前半径: {crystal.radius}")
crystal.magical_energy  # 调用属性方法
print(f"📏 表面积: {crystal.surface_area:.2f}")

# 修改半径
crystal.radius = 10
print(f"🔮 新半径: {crystal.radius}")
crystal.magical_energy  # 再次调用，显示新的能量值

# 尝试设置无效半径（取消注释查看错误）
# try:
#     crystal.radius = -5  # 会引发ValueError异常
# except ValueError as e:
#     print(e)

# 尝试修改只读属性（取消注释查看错误）
# try:
#     crystal.magical_energy = 1000  # 会引发AttributeError异常
# except AttributeError as e:
#     print("❌ 无法修改只读魔法属性！")

# 魔法课堂总结
print("\n🧙‍♂️ 魔法课堂总结：")
print("1. 🔤 类方法(@classmethod)：与类绑定，可访问和修改类状态，常用于工厂方法")
print("2. ⚖️ 静态方法(@staticmethod)：与类关联但不访问类或实例状态的辅助函数")
print("3. 🔮 属性装饰器(@property)：将方法转换为属性访问，提供属性保护和计算属性")
print("4. ✏️ 属性设置器(@xxx.setter)：允许控制属性赋值时的逻辑和验证")
print("5. 🔒 只读属性：不提供setter方法的属性只能读取，不能修改")

# 魔法练习挑战
print("\n🎯 魔法练习挑战：")
print("1. 创建一个MagicBook类，使用类方法跟踪已创建的书籍数量")
print("2. 为MagicBook添加静态方法来验证书籍标题格式")
print("3. 使用属性装饰器保护书籍的页数属性，确保页数为正数")
print("4. 创建一个计算书籍重量的只读属性（每页0.1克）")