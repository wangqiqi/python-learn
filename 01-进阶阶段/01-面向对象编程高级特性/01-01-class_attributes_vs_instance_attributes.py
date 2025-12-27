#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01-01 类属性与实例属性的深入理解
Python魔法学院 - 面向对象编程高级特性示例代码
"""

# ========== 类属性与实例属性 ==========
print("\n" + "=" * 50 + " 类属性与实例属性 " + "=" * 50)


class Car:
    # 类属性
    total_cars = 0  # 统计创建的汽车总数
    manufacturer = "Global Motors"

    def __init__(self, brand, model):
        # 实例属性
        self.brand = brand
        self.model = model
        # 在构造函数中修改类属性
        Car.total_cars += 1


# 创建实例并测试
car1 = Car("Toyota", "Corolla")
car2 = Car("Honda", "Civic")

print(f"汽车制造商: {Car.manufacturer}")
print(f"创建的汽车总数: {Car.total_cars}")
print(f"car1的品牌: {car1.brand}")
print(f"通过实例访问类属性: {car1.manufacturer}")


# 类属性与实例属性同名时的行为
class CarWithSameName:
    color = "白色"  # 类属性

    def __init__(self, color=None):
        if color:
            self.color = color  # 实例属性，覆盖类属性


car_white = CarWithSameName()
car_red = CarWithSameName("红色")
print(f"\n默认颜色: {car_white.color}")
print(f"自定义颜色: {car_red.color}")
print(f"类属性未改变: {CarWithSameName.color}")

# 类属性修改的正确方式
print("\n" + "=" * 30 + " 类属性修改的正确方式 " + "=" * 30)
Car.total_cars = 5  # 通过类名修改
print(f"通过类名修改类属性: {Car.total_cars}")

car1.total_cars = 10  # 错误的方式，会创建实例属性
print(f"通过实例名修改只会创建实例属性: {car1.total_cars}")
print(f"但类属性不变: {Car.total_cars}")
print(f"其他实例不受影响: {car2.total_cars}")
