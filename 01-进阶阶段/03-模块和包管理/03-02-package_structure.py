#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
03-02 包的结构与设计
Python魔法学院 - 模块和包管理示例代码
"""

# ========== 包的结构与设计 ==========
print("\n" + "=" * 50 + " 包的结构与设计 " + "=" * 50)

# 1. 基本的包结构
print("1. 创建基本的包结构:")

# 在实际项目中，你会创建如下目录结构：
# my_package/
# ├── __init__.py
# ├── module1.py
# ├── module2.py
# └── subpackage/
#     ├── __init__.py
#     └── submodule.py

# 让我们模拟创建一个包
import os
import sys


def create_package_structure():
    """创建示例包结构"""
    package_name = "example_package"

    # 创建包目录
    os.makedirs(package_name, exist_ok=True)

    # 创建__init__.py
    with open(f"{package_name}/__init__.py", "w", encoding="utf-8") as f:
        f.write(
            '''"""
示例包
这是一个用于演示包结构的示例包
"""

__version__ = "1.0.0"
__author__ = "Python魔法学院"

from . import calculator
from . import utils

def get_package_info():
    """获取包信息"""
    return {
        "name": __name__,
        "version": __version__,
        "author": __author__
    }

print("包已初始化")
'''
        )

    # 创建calculator模块
    with open(f"{package_name}/calculator.py", "w", encoding="utf-8") as f:
        f.write(
            '''"""
计算器模块
提供基本的数学运算功能
"""

def add(a, b):
    """加法运算"""
    return a + b

def subtract(a, b):
    """减法运算"""
    return a - b

def multiply(a, b):
    """乘法运算"""
    return a * b

def divide(a, b):
    """除法运算"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

def power(base, exponent):
    """幂运算"""
    return base ** exponent

# 模块级别的常量
PI = 3.14159
E = 2.71828
'''
        )

    # 创建utils模块
    with open(f"{package_name}/utils.py", "w", encoding="utf-8") as f:
        f.write(
            '''"""
工具函数模块
提供常用的工具函数
"""

import math

def is_prime(n):
    """检查是否为质数"""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def fibonacci(n):
    """生成斐波那契数列"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]

    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[-1] + fib[-2])
    return fib

def factorial(n):
    """计算阶乘"""
    if n < 0:
        raise ValueError("阶乘不能为负数")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def format_number(num, decimals=2):
    """格式化数字"""
    return f"{num:.{decimals}f}"
'''
        )

    # 创建subpackage
    os.makedirs(f"{package_name}/subpackage", exist_ok=True)

    # 创建subpackage的__init__.py
    with open(
        f"{package_name}/subpackage/__init__.py", "w", encoding="utf-8"
    ) as f:
        f.write(
            '''"""
子包初始化
"""

from . import geometry

__all__ = ["geometry"]
'''
        )

    # 创建geometry子模块
    with open(
        f"{package_name}/subpackage/geometry.py", "w", encoding="utf-8"
    ) as f:
        f.write(
            '''"""
几何计算模块
提供几何形状的计算功能
"""

import math

class Circle:
    """圆类"""
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        """计算圆的面积"""
        return math.pi * self.radius ** 2

    def circumference(self):
        """计算圆的周长"""
        return 2 * math.pi * self.radius

class Rectangle:
    """矩形类"""
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """计算矩形的面积"""
        return self.width * self.height

    def perimeter(self):
        """计算矩形的周长"""
        return 2 * (self.width + self.height)

def triangle_area(base, height):
    """计算三角形的面积"""
    return 0.5 * base * height
'''
        )

    print(f"包结构创建完成: {package_name}")
    return package_name


# 创建包结构
package_name = create_package_structure()

# 2. 使用创建的包
print("\n2. 使用创建的包:")

# 将包路径添加到sys.path
if package_name not in sys.path:
    sys.path.insert(0, package_name)

try:
    # 导入包
    import example_package as ep

    print(f"包信息: {ep.get_package_info()}")

    # 使用包中的模块
    from example_package import calculator, utils

    # 测试计算器功能
    print(f"\n计算器功能测试:")
    print(f"5 + 3 = {calculator.add(5, 3)}")
    print(f"10 - 4 = {calculator.subtract(10, 4)}")
    print(f"6 * 7 = {calculator.multiply(6, 7)}")
    print(f"15 / 3 = {calculator.divide(15, 3)}")
    print(f"2^3 = {calculator.power(2, 3)}")
    print(f"PI = {calculator.PI}")

    # 测试工具函数
    print(f"\n工具函数测试:")
    print(f"7是质数: {utils.is_prime(7)}")
    print(f"4是质数: {utils.is_prime(4)}")
    print(f"斐波那契数列前8项: {utils.fibonacci(8)}")
    print(f"5! = {utils.factorial(5)}")
    print(f"格式化数字: {utils.format_number(3.14159, 3)}")

    # 使用子包
    print(f"\n子包功能测试:")
    from example_package.subpackage import geometry

    circle = geometry.Circle(5)
    print(f"半径为5的圆面积: {circle.area():.2f}")
    print(f"半径为5的圆周长: {circle.circumference():.2f}")

    rect = geometry.Rectangle(4, 6)
    print(f"4x6矩形面积: {rect.area()}")
    print(f"4x6矩形周长: {rect.perimeter()}")

    print(f"三角形面积(底=6,高=4): {geometry.triangle_area(6, 4)}")

except ImportError as e:
    print(f"导入错误: {e}")

# 3. 包的__init__.py的作用
print("\n3. __init__.py文件的作用:")

print(
    """
__init__.py文件的主要作用：
1. 将目录标识为Python包
2. 定义包级别的属性和方法
3. 控制包的导入行为(__all__)
4. 执行包级别的初始化代码
5. 提供包的文档字符串
"""
)

# 4. 包的设计原则
print("\n4. 包的设计原则:")

print(
    """
良好的包设计原则：
1. 功能内聚：相关功能放在同一个包中
2. 层次清晰：使用子包组织复杂的结构
3. 接口明确：通过__init__.py暴露公共API
4. 命名规范：使用小写字母和下划线
5. 文档完善：为包和模块提供文档字符串
6. 依赖清晰：避免循环依赖
7. 测试完整：为包提供单元测试
"""
)

# 5. 实际项目中的包结构示例
print("\n5. 实际项目包结构示例:")

project_structure = """
my_project/
├── __init__.py
├── core/                    # 核心功能
│   ├── __init__.py
│   ├── models.py           # 数据模型
│   └── services.py         # 业务服务
├── utils/                  # 工具函数
│   ├── __init__.py
│   ├── helpers.py
│   └── validators.py
├── api/                    # API接口
│   ├── __init__.py
│   ├── routes.py
│   └── handlers.py
├── config/                 # 配置管理
│   ├── __init__.py
│   └── settings.py
├── tests/                  # 测试代码
│   ├── __init__.py
│   ├── test_models.py
│   └── test_services.py
├── docs/                   # 文档
├── scripts/                # 脚本工具
└── requirements.txt        # 依赖列表
"""

print("推荐的项目结构:")
print(project_structure)

# 清理创建的示例包
import shutil

try:
    shutil.rmtree(package_name)
    print(f"\n已清理示例包: {package_name}")
except Exception as e:
    print(f"清理失败: {e}")

print("\n" + "=" * 30 + " 包结构设计总结 " + "=" * 30)
print("1. 使用__init__.py定义包的接口")
print("2. 合理组织子包和模块层次")
print("3. 通过__all__控制公共API")
print("4. 遵循Python命名约定")
print("5. 提供完善的文档和测试")
print("6. 考虑包的发布和分发")
