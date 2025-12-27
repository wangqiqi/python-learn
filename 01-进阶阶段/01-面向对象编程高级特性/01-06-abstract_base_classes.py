#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01-06 抽象基类
Python魔法学院 - 面向对象编程高级特性示例代码
"""

# ========== 抽象基类 ==========
print("\n" + "=" * 50 + " 抽象基类 (ABC - Abstract Base Classes) " + "=" * 50)

from abc import ABC, abstractmethod


# 定义抽象基类
class Shape(ABC):
    @abstractmethod
    def area(self):
        # 抽象方法，子类必须实现
        pass

    @abstractmethod
    def perimeter(self):
        # 抽象方法，子类必须实现
        pass

    # 普通方法
    def description(self):
        return f"这是一个{self.__class__.__name__}"


# 具体子类
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"矩形 [宽={self.width}, 高={self.height}]"


# 具体子类
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math

        return math.pi * self.radius**2

    def perimeter(self):
        import math

        return 2 * math.pi * self.radius

    def __str__(self):
        return f"圆形 [半径={self.radius}]"


# 测试抽象基类
print("创建各种形状:")
shapes = [Rectangle(5, 3), Circle(4)]

for shape in shapes:
    print(f"{shape}")
    print(f"  面积: {shape.area():.2f}")
    print(f"  周长: {shape.perimeter():.2f}")
    print(f"  描述: {shape.description()}")
    print()

print("=" * 30 + " 抽象基类的作用 " + "=" * 30)
print("1. 定义接口规范")
print("2. 确保子类实现必要的方法")
print("3. 提供多态支持")
print("4. 代码设计更加清晰")

# 尝试实例化抽象类（会失败）
print("\n尝试实例化抽象类:")
try:
    shape = Shape()  # 这会引发错误
except TypeError as e:
    print(f"错误: {e}")

# 自定义抽象基类
print("\n" + "=" * 30 + " 自定义抽象基类示例 " + "=" * 30)


class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def move(self):
        pass


class Dog(Animal):
    def make_sound(self):
        return "汪汪汪"

    def move(self):
        return "跑步"


class Bird(Animal):
    def make_sound(self):
        return "叽叽喳喳"

    def move(self):
        return "飞翔"


# 使用多态
def animal_show(animal):
    print(
        f"{animal.__class__.__name__}: {animal.make_sound()}, 移动方式: {animal.move()}"
    )


animals = [Dog(), Bird()]
for animal in animals:
    animal_show(animal)

print("\n" + "=" * 30 + " 抽象基类最佳实践 " + "=" * 30)
print("1. 使用ABC模块定义抽象基类")
print("2. 使用@abstractmethod装饰器标记抽象方法")
print("3. 抽象类不能被直接实例化")
print("4. 子类必须实现所有抽象方法")
print("5. 可以包含普通方法和属性")
print("6. 常用于框架设计和接口定义")
