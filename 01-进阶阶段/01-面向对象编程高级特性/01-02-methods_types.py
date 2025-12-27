#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01-02 类方法、静态方法与实例方法
Python魔法学院 - 面向对象编程高级特性示例代码
"""

# ========== 类方法、静态方法与实例方法 ==========
print("\n" + "=" * 50 + " 类方法、静态方法与实例方法 " + "=" * 50)


class CarMethods:
    total_cars = 0

    def __init__(self, brand):
        self.brand = brand
        CarMethods.total_cars += 1

    # 实例方法
    def honk(self):
        return f"{self.brand}汽车鸣笛: 滴滴！"

    # 类方法
    @classmethod
    def get_total_cars(cls):
        return f"总共创建了{cls.total_cars}辆汽车"

    # 类方法作为替代构造函数
    @classmethod
    def from_configuration(cls, config_dict):
        return cls(config_dict["brand"])

    # 静态方法
    @staticmethod
    def is_valid_brand(brand):
        valid_brands = ["Toyota", "Honda", "BMW", "Audi"]
        return brand in valid_brands


# 测试各种方法
car3 = CarMethods("BMW")
car4 = CarMethods.from_configuration({"brand": "Audi"})

print("实例方法调用:")
print(car3.honk())  # 调用实例方法

print("\n类方法调用:")
print(CarMethods.get_total_cars())  # 调用类方法

print("\n静态方法调用:")
print(
    f"Is Toyota valid? {CarMethods.is_valid_brand('Toyota')}"
)  # 调用静态方法
print(f"Is Tesla valid? {CarMethods.is_valid_brand('Tesla')}")  # 调用静态方法

print("\n方法调用方式对比:")
print(f"实例方法: {car3.honk()}")
print(f"类方法: {CarMethods.get_total_cars()}")
print(f"静态方法: {CarMethods.is_valid_brand('Honda')}")

# 方法绑定对象说明
print("\n" + "=" * 30 + " 方法绑定对象说明 " + "=" * 30)
print("实例方法绑定到实例对象")
print("类方法绑定到类对象")
print("静态方法不绑定到任何对象，可以独立调用")

# 实际应用场景
print("\n" + "=" * 30 + " 实际应用场景 " + "=" * 30)
print("实例方法: 操作具体对象的状态")
print("类方法: 创建对象、访问类级信息")
print("静态方法: 工具函数，与类逻辑相关但不依赖实例或类状态")
