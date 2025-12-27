#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01-04 继承与多态
Python魔法学院 - 面向对象编程高级特性示例代码
"""

# ========== 继承与多态 ==========
print("\n" + "=" * 50 + " 继承与多态 " + "=" * 50)


# 父类（基类）
class Vehicle:
    def __init__(self, brand):
        self.brand = brand
        self.speed = 0

    def accelerate(self, increment):
        self.speed += increment
        return f"加速到{self.speed} km/h"

    def brake(self, decrement):
        self.speed = max(0, self.speed - decrement)
        return f"减速到{self.speed} km/h"

    def start_engine(self):
        return "引擎启动"


# 子类（派生类）
class CarInherit(Vehicle):
    def __init__(self, brand, model):
        # 调用父类的初始化方法
        super().__init__(brand)
        self.model = model
        self.number_of_doors = 4

    def honk(self):
        return f"{self.brand} {self.model}鸣笛: 滴滴！"

    # 重写父类方法
    def start_engine(self):
        return f"{self.brand} {self.model}引擎启动"


# 另一个子类
class ElectricCar(Vehicle):
    def __init__(self, brand, battery_capacity):
        super().__init__(brand)
        self.battery_capacity = battery_capacity
        self.charge_level = 100

    # 重写父类方法
    def start_engine(self):
        return "电动汽车安静启动"

    def charge(self, percentage):
        self.charge_level = min(100, self.charge_level + percentage)
        return f"充电至{self.charge_level}%"


# 多态示例
def start_vehicle(vehicle):
    # 不关心vehicle是哪个具体子类，只需要它有start_engine方法
    print(vehicle.start_engine())


# 创建不同类型的车辆
regular_vehicle = Vehicle("Generic")
car_inherit = CarInherit("Toyota", "Camry")
electric_car = ElectricCar("Tesla", "100kWh")

print("继承测试:")
print(car_inherit.honk())
print(car_inherit.accelerate(50))
print(electric_car.charge(20))

print("\n多态测试:")
start_vehicle(regular_vehicle)
start_vehicle(car_inherit)
start_vehicle(electric_car)

print("\n" + "=" * 30 + " 多重继承示例 " + "=" * 30)


class Flyable:
    def fly(self):
        return "正在飞行"


class Swimmable:
    def swim(self):
        return "正在游泳"


class AmphibiousVehicle(Vehicle, Flyable, Swimmable):
    def __init__(self, brand):
        super().__init__(brand)
        self.mode = "ground"  # ground, air, water

    def switch_mode(self, mode):
        self.mode = mode
        return f"切换到{mode}模式"


amphibious = AmphibiousVehicle("FutureCar")
print(f"品牌: {amphibious.brand}")
print(amphibious.switch_mode("air"))
print(amphibious.fly())
print(amphibious.switch_mode("water"))
print(amphibious.swim())

print("\n" + "=" * 30 + " MRO (Method Resolution Order) " + "=" * 30)
print(f"AmphibiousVehicle的MRO: {AmphibiousVehicle.__mro__}")

print("\n" + "=" * 30 + " 继承原则 " + "=" * 30)
print("1. 子类可以继承父类的属性和方法")
print("2. 子类可以重写父类的方法")
print("3. 子类可以添加新的属性和方法")
print("4. 使用super()调用父类方法")
print("5. 多态：相同接口，不同实现")
