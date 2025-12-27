#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01-03 私有属性与私有方法
Python魔法学院 - 面向对象编程高级特性示例代码
"""

# ========== 私有属性与私有方法 ==========
print("\n" + "=" * 50 + " 私有属性与私有方法 " + "=" * 50)


class CarPrivate:
    def __init__(self):
        self._engine_status = "off"  # 内部属性（约定私有）
        self.__max_speed = 200  # 私有属性（真正的私有）

    def _check_engine(self):
        # 内部方法（约定私有）
        return self._engine_status == "on"

    def __calculate_fuel_efficiency(self):
        # 私有方法（真正的私有）
        return "高效省油"

    def start_engine(self):
        self._engine_status = "on"
        print("引擎已启动")
        print(f"燃油效率: {self.__calculate_fuel_efficiency()}")

    def get_max_speed(self):
        # 通过公共方法访问私有属性
        return self.__max_speed


car_private = CarPrivate()
car_private.start_engine()
print(
    f"检查引擎状态: {car_private._check_engine()}"
)  # 不建议这样做，但可以访问
print(f"最大速度: {car_private.get_max_speed()}")

print("\n" + "=" * 30 + " Python私有机制说明 " + "=" * 30)
print("以双下划线开头(__)的属性/方法会被Python重命名")
print("例如: __max_speed 变成 _CarPrivate__max_speed")
print("这是一种名称混淆，而不是真正的访问控制")

# 属性访问控制示例
print("\n" + "=" * 30 + " 属性访问控制 - @property装饰器 " + "=" * 30)


class CarProperty:
    def __init__(self, brand):
        self._brand = brand
        self._speed = 0

    # 属性装饰器，将方法转换为只读属性
    @property
    def speed(self):
        return f"当前速度: {self._speed} km/h"

    # setter装饰器，允许修改属性
    @speed.setter
    def speed(self, value):
        if value < 0:
            raise ValueError("速度不能为负值")
        if value > 200:
            raise ValueError("速度不能超过200 km/h")
        self._speed = value

    # deleter装饰器，允许删除属性
    @speed.deleter
    def speed(self):
        self._speed = 0
        print("速度已重置为0")


car_property = CarProperty("Mercedes")
car_property.speed = 100  # 使用setter
print(car_property.speed)  # 使用getter

print("\n测试边界条件:")
try:
    car_property.speed = 250  # 会引发ValueError
except ValueError as e:
    print(f"错误: {e}")

try:
    car_property.speed = -10  # 会引发ValueError
except ValueError as e:
    print(f"错误: {e}")

# 使用deleter
del car_property.speed
print(car_property.speed)  # 速度已被重置

print("\n" + "=" * 30 + " 封装原则 " + "=" * 30)
print("1. 使用私有属性存储数据")
print("2. 使用@property提供受控的访问")
print("3. 使用setter进行数据验证")
print("4. 使用deleter进行清理操作")
