#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
03-01 模块基础知识
Python魔法学院 - 模块和包管理示例代码
"""

# ========== 模块基础知识 ==========
print("\n" + "=" * 50 + " 模块基础知识 " + "=" * 50)

# 模块的导入方式
print("1. 导入整个模块:")
import math

print(f"math.sqrt(16) = {math.sqrt(16)}")

print("\n2. 导入特定函数:")
from math import pi, sin, cos

print(f"pi = {pi}")
print(f"sin(pi/2) = {sin(pi/2)}")

print("\n3. 导入并重命名:")
import numpy as np  # 假设已安装numpy

# print(f"np.array([1,2,3]) = {np.array([1,2,3])}")

# 模块的内置属性
print("\n4. 模块的内置属性:")
print(f"math.__name__ = {math.__name__}")
print(f"math.__file__ = {math.__file__}")
print(f"'pi' in dir(math) = {'pi' in dir(math)}")

# __name__ 属性的特殊用途
print("\n5. __name__ 属性的特殊用途:")
if __name__ == "__main__":
    print("这个模块被直接运行")
else:
    print("这个模块被导入")

print("\n模块搜索路径:")
import sys

for i, path in enumerate(sys.path[:3], 1):  # 只显示前3个
    print(f"{i}. {path}")
