#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01-05 魔术方法（特殊方法）
Python魔法学院 - 面向对象编程高级特性示例代码
"""

# ========== 魔术方法 ==========
print("\n" + "=" * 50 + " 魔术方法（特殊方法） " + "=" * 50)

# 字符串表示
print("\n" + "=" * 30 + " 字符串表示魔术方法 " + "=" * 30)


class CarMagic:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def __str__(self):
        return f"{self.brand} {self.model}"

    def __repr__(self):
        return f"CarMagic(brand='{self.brand}', model='{self.model}')"


car_magic = CarMagic("BMW", "X5")
print(f"str(): {str(car_magic)}")
print(f"print(): {car_magic}")
print(f"repr(): {repr(car_magic)}")

# 运算符重载
print("\n" + "=" * 30 + " 运算符重载魔术方法 " + "=" * 30)


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(3, 4)
v2 = Vector(1, 2)
print(f"v1 + v2 = {v1 + v2}")
print(f"v1 - v2 = {v1 - v2}")
print(f"v1 * 2 = {v1 * 2}")
print(f"v1 == Vector(3, 4): {v1 == Vector(3, 4)}")

# 容器行为魔术方法
print("\n" + "=" * 30 + " 容器行为魔术方法 " + "=" * 30)


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]

    def __contains__(self, item):
        return item in self.items

    def __str__(self):
        return f"购物车中有{len(self)}件商品: {', '.join(self.items)}"


cart = ShoppingCart()
cart.add_item("苹果")
cart.add_item("香蕉")
cart.add_item("橙子")

print(f"购物车商品数量: {len(cart)}")
print(f"购物车第一件商品: {cart[0]}")
print(f"购物车中有苹果吗? {'苹果' in cart}")
print(f"购物车中有西瓜吗? {'西瓜' in cart}")
print(cart)

# 上下文管理器魔术方法
print("\n" + "=" * 30 + " 上下文管理器魔术方法 " + "=" * 30)


class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connected = False

    def __enter__(self):
        self.connected = True
        print(f"连接到数据库: {self.db_name}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.connected = False
        print(f"断开数据库连接: {self.db_name}")
        if exc_type:
            print(f"发生异常: {exc_val}")
        return False  # 不抑制异常


# 使用上下文管理器
with DatabaseConnection("my_database") as db:
    print("执行数据库操作...")
    # 这里可以执行数据库操作
print("上下文管理器已退出")

# 比较魔术方法
print("\n" + "=" * 30 + " 比较魔术方法 " + "=" * 30)


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __eq__(self, other):
        return self.price == other.price

    def __lt__(self, other):
        return self.price < other.price

    def __le__(self, other):
        return self.price <= other.price

    def __gt__(self, other):
        return self.price > other.price

    def __ge__(self, other):
        return self.price >= other.price

    def __str__(self):
        return f"{self.name}: ¥{self.price}"


p1 = Product("键盘", 299)
p2 = Product("鼠标", 199)
p3 = Product("耳机", 299)

print(f"p1 == p3: {p1 == p3}")  # 价格相等
print(f"p2 < p1: {p2 < p1}")  # 价格比较
print(f"p1 >= p3: {p1 >= p3}")  # 价格比较

# 常用的魔术方法总结
print("\n" + "=" * 30 + " 常用魔术方法总结 " + "=" * 30)
print("__init__: 构造函数")
print("__str__: 字符串表示（用户友好）")
print("__repr__: 字符串表示（开发者友好）")
print("__eq__, __lt__, __gt__: 比较运算符")
print("__add__, __sub__, __mul__: 算术运算符")
print("__len__: 长度")
print("__getitem__, __setitem__: 索引访问")
print("__enter__, __exit__: 上下文管理器")
