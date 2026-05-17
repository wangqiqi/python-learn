#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
NumPy模块基础代码示例
本文件包含NumPy的基本操作示例，包括数组创建、索引切片、数学运算等功能
"""

import numpy as np


def numpy_array_creation():
    """创建NumPy数组的各种方法"""
    print("=" * 50)
    print("1. NumPy数组的创建")
    print("=" * 50)
    
    # 从Python列表创建
    arr1 = np.array([1, 2, 3, 4, 5])
    print("一维数组:", arr1)
    
    arr2 = np.array([[1, 2, 3], [4, 5, 6]])
    print("二维数组:\n", arr2)
    
    # 使用NumPy内置函数创建
    zeros = np.zeros((3, 4))
    print("全0数组:\n", zeros)
    
    ones = np.ones((2, 3))
    print("全1数组:\n", ones)
    
    identity = np.eye(3)
    print("单位矩阵:\n", identity)
    
    arange = np.arange(0, 10, 2)
    print("等差数组:", arange)
    
    linspace = np.linspace(0, 1, 5)
    print("等距数组:", linspace)
    
    # 从现有数据创建
    arr = np.array([1, 2, 3, 4, 5])
    new_arr = np.array(arr)
    print("新数组:", new_arr)
    
    ones_like = np.ones_like(arr)
    print("与arr形状相同的全1数组:", ones_like)
    
    copy_arr = arr.copy()
    print("复制的数组:", copy_arr)
    print()


def numpy_array_attributes():
    """数组的形状和维度属性"""
    print("=" * 50)
    print("2. 数组的形状和维度")
    print("=" * 50)
    
    # 创建一个3×4的二维数组
    arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
    print("原始数组:\n", arr)
    
    # 获取数组的基本属性
    print("数组形状:", arr.shape)
    print("数组维度:", arr.ndim)
    print("数组元素总数:", arr.size)
    print("数组数据类型:", arr.dtype)
    
    # 改变数组的形状
    reshaped = arr.reshape(4, 3)
    print("重塑后的数组:\n", reshaped)
    
    # 展平数组
    flattened = arr.flatten()
    print("展平后的数组:", flattened)
    print()


def numpy_indexing_slicing():
    """数组的索引和切片操作"""
    print("=" * 50)
    print("3. 数组的索引和切片")
    print("=" * 50)
    
    # 一维数组的索引和切片
    arr = np.arange(10)
    print("原始数组:", arr)
    print("索引为3的元素:", arr[3])
    print("从索引2到索引7的元素:", arr[2:7])
    print("从索引0到索引10，步长为2的元素:", arr[0:10:2])
    print("从索引5到末尾的元素:", arr[5:])
    print("从头到索引5的元素:", arr[:5])
    print("反转数组:", arr[::-1])
    print()
    
    # 多维数组的索引和切片
    arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
    print("二维数组:\n", arr)
    print("第2行第3列的元素:", arr[1, 2])
    print("前两行的所有元素:\n", arr[:2, :])
    print("所有行的前两列元素:\n", arr[:, :2])
    print("第1行到第2行，第2列到第3列的元素:\n", arr[1:3, 1:3])
    
    # 布尔索引
    bool_idx = arr > 5
    print("大于5的元素:\n", arr[bool_idx])
    
    # 整数数组索引
    row_idx = [0, 1, 2]
    col_idx = [1, 2, 3]
    print("根据索引数组获取的元素:", arr[row_idx, col_idx])
    print()


def numpy_arithmetic_operations():
    """数组的基本算术运算"""
    print("=" * 50)
    print("4. 数组的数学运算")
    print("=" * 50)
    
    # 基本运算
    arr1 = np.array([1, 2, 3, 4, 5])
    arr2 = np.array([5, 4, 3, 2, 1])
    print("数组1:", arr1)
    print("数组2:", arr2)
    print("数组加法:", arr1 + arr2)
    print("数组减法:", arr1 - arr2)
    print("数组乘法:", arr1 * arr2)
    print("数组除法:", arr1 / arr2)
    print("数组幂运算:", arr1 ** arr2)
    print("数组取模:", arr1 % arr2)
    print("数组与标量运算(乘2):", arr1 * 2)
    print()


def numpy_mathematical_functions():
    """NumPy的数学函数"""
    print("=" * 50)
    print("5. 数学函数")
    print("=" * 50)
    
    arr = np.array([1, 2, 3, 4, 5])
    print("原始数组:", arr)
    print("平方根:", np.sqrt(arr))
    print("指数运算:", np.exp(arr))
    print("自然对数:", np.log(arr))
    print("以10为底的对数:", np.log10(arr))
    print("正弦值:", np.sin(arr))
    print("余弦值:", np.cos(arr))
    print("正切值:", np.tan(arr))
    print()


def numpy_statistical_functions():
    """NumPy的统计函数"""
    print("=" * 50)
    print("6. 统计函数")
    print("=" * 50)
    
    arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
    print("原始数组:\n", arr)
    print("数组元素总和:", np.sum(arr))
    print("按行求和:", np.sum(arr, axis=1))
    print("按列求和:", np.sum(arr, axis=0))
    print("数组平均值:", np.mean(arr))
    print("按行求平均值:", np.mean(arr, axis=1))
    print("数组最大值:", np.max(arr))
    print("数组最小值:", np.min(arr))
    print("按行求最大值:", np.max(arr, axis=1))
    print("数组标准差:", np.std(arr))
    print("数组方差:", np.var(arr))
    print("数组中位数:", np.median(arr))
    print("数组第50百分位数:", np.percentile(arr, 50))
    print("数组第25百分位数:", np.percentile(arr, 25))
    
    # 唯一值
    arr = np.array([1, 2, 3, 2, 1, 4, 5, 4, 6])
    print("包含重复元素的数组:", arr)
    print("数组中的唯一值:", np.unique(arr))
    print()


def numpy_random_number_generation():
    """NumPy的随机数生成"""
    print("=" * 50)
    print("7. 随机数生成")
    print("=" * 50)
    
    # 设置随机种子，保证结果可复现
    np.random.seed(42)
    
    print("随机浮点数:", np.random.rand(3))
    print("随机浮点数数组:\n", np.random.rand(2, 3))
    print("标准正态分布随机数:", np.random.randn(3))
    print("1到10之间的随机整数:", np.random.randint(1, 11, size=5))
    
    # 从数组中随机选择元素
    arr = [1, 2, 3, 4, 5]
    print("从数组中随机选择的元素:", np.random.choice(arr, size=3))
    
    # 打乱数组的顺序
    np.random.shuffle(arr)
    print("打乱后的数组:", arr)
    print()


def numpy_broadcasting():
    """NumPy的广播机制"""
    print("=" * 50)
    print("8. 广播机制")
    print("=" * 50)
    
    # 创建一个2×3的数组
    arr = np.array([[1, 2, 3], [4, 5, 6]])
    print("原始数组:\n", arr)
    
    # 与标量运算（标量被广播到数组的每个元素）
    print("数组加2:\n", arr + 2)
    
    # 与一维数组运算（一维数组被广播到每一行）
    row_arr = np.array([10, 20, 30])
    print("数组加一维数组:\n", arr + row_arr)
    
    # 与形状兼容的二维数组运算
    col_arr = np.array([[100], [200]])
    print("数组加列数组:\n", arr + col_arr)
    print()


def numpy_exercises():
    """NumPy实战练习"""
    print("=" * 50)
    print("9. 实战练习")
    print("=" * 50)
    
    # 练习1：创建并操作数组
    print("练习1：创建并操作数组")
    # 1. 创建一个包含10个元素的一维数组，元素值为0到9
    arr = np.arange(10)
    print("1. 创建的一维数组:", arr)
    
    # 2. 将数组的形状改为2×5
    arr = arr.reshape(2, 5)
    print("2. 形状改为2×5后的数组:\n", arr)
    
    # 3. 计算数组中所有元素的平均值和标准差
    avg = np.mean(arr)
    std = np.std(arr)
    print(f"3. 数组平均值: {avg}, 标准差: {std}")
    
    # 4. 将数组中所有大于5的元素替换为5
    arr[arr > 5] = 5
    print("4. 大于5的元素替换为5后的数组:\n", arr)
    
    # 5. 将数组按行求和
    row_sum = np.sum(arr, axis=1)
    print("5. 按行求和的结果:", row_sum)
    print()
    
    # 练习2：随机数应用
    print("练习2：随机数应用")
    # 1. 生成一个形状为5×5的数组，元素为0到100之间的随机整数
    random_arr = np.random.randint(0, 101, size=(5, 5))
    print("1. 生成的随机数组:\n", random_arr)
    
    # 2. 找出数组中的最大值和最小值，并记录它们的位置
    max_val = np.max(random_arr)
    min_val = np.min(random_arr)
    max_pos = np.unravel_index(np.argmax(random_arr), random_arr.shape)
    min_pos = np.unravel_index(np.argmin(random_arr), random_arr.shape)
    print(f"2. 最大值: {max_val} (位置: {max_pos}), 最小值: {min_val} (位置: {min_pos})")
    
    # 3. 计算数组每一列的和
    col_sum = np.sum(random_arr, axis=0)
    print("3. 每一列的和:", col_sum)
    
    # 4. 将数组按列排序
    sorted_arr = np.sort(random_arr, axis=0)
    print("4. 按列排序后的数组:\n", sorted_arr)


if __name__ == "__main__":
    """主函数，依次执行所有示例"""
    print("欢迎学习NumPy模块基础！\n")
    
    # 依次执行各个示例函数
    numpy_array_creation()
    numpy_array_attributes()
    numpy_indexing_slicing()
    numpy_arithmetic_operations()
    numpy_mathematical_functions()
    numpy_statistical_functions()
    numpy_random_number_generation()
    numpy_broadcasting()
    numpy_exercises()
    
    print("\nNumPy模块基础学习完成！")