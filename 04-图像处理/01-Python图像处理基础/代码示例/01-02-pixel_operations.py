#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
像素操作与数组访问 - 图像处理项目示例
展示像素操作与数组访问的核心功能和应用

功能特性：
- 像素操作与数组访问的基础实现
- 实际应用场景演示
- 参数调优和效果对比

学习目标：
- 掌握NumPy数组的索引和切片操作
- 理解图像像素的访问方式
- 学会读取和修改像素值

魔法学徒注意事项：
- 图像数组的坐标系：[行, 列] 或 [y, x]
- RGB图像的通道顺序：BGR（OpenCV）或 RGB（PIL）
- 像素值范围：0-255（8位图像）

作者：图像处理魔法学院
"""

from PIL import Image
import cv2
import numpy as np


def pixel_magic_basics():
    """基础像素读取魔法"""
    print("🎯 像素魔法阵读取魔法")
    print("=" * 40)

    # 创建一个简单的魔法阵列（模拟图像）
    magic_array = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)

    # 1. 读取单个像素的魔法
    y, x = 50, 50  # 魔法坐标
    pixel_value = magic_array[y, x]
    print(f"坐标({x},{y})的魔法值为: {pixel_value}")

    # 2. 读取特定通道的魔法
    blue_channel = magic_array[y, x, 0]   # B通道
    green_channel = magic_array[y, x, 1] # G通道
    red_channel = magic_array[y, x, 2]   # R通道
    print(f"蓝色魔法值: {blue_channel}")
    print(f"绿色魔法值: {green_channel}")
    print(f"红色魔法值: {red_channel}")

    # 3. 修改像素值的魔法
    magic_array[y, x] = [255, 0, 0]  # 设置为红色
    print(f"修改后像素值: {magic_array[y, x]}")

def pixel_region_magic():
    """区域像素读取魔法"""
    print("\n🌟 区域像素读取魔法")
    print("=" * 40)

    # 创建渐变魔法阵列
    gradient = np.zeros((200, 200, 3), dtype=np.uint8)

    # 创建红色渐变
    for i in range(200):
        gradient[i, :, 2] = i  # 红色通道渐变

    # 1. 切片读取区域魔法
    top_left = gradient[0:50, 0:50]  # 左上角50x50区域
    print(f"左上角区域形状: {top_left.shape}")
    print(f"左上角区域像素范围: {top_left.min()} - {top_left.max()}")

    # 2. 跨步采样魔法
    sampled = gradient[::10, ::10]  # 每10个像素采样一次
    print(f"采样后形状: {sampled.shape}")

def real_image_pixel_magic():
    """真实图像像素魔法"""
    print("\n🎨 真实图像像素魔法")
    print("=" * 40)

    try:
        # 读取真实图像
        img = cv2.imread('test_image.jpg')
        if img is None:
            print("⚠️  未找到测试图像，使用生成的图像")
            img = np.random.randint(0, 256, (300, 300, 3), dtype=np.uint8)

        height, width = img.shape[:2]
        print(f"图像尺寸: {width}x{height}")

        # 1. 读取中心像素
        center_y, center_x = height // 2, width // 2
        center_pixel = img[center_y, center_x]
        print(f"中心像素值: {center_pixel}")

        # 2. 读取四个角的像素
        corners = {
            "左上角": img[0, 0],
            "右上角": img[0, -1],
            "左下角": img[-1, 0],
            "右下角": img[-1, -1]
        }

        print("四个角像素值:")
        for position, pixel in corners.items():
            print(f"  {position}: {pixel}")

        # 3. 统计图像色彩分布
        b_mean = np.mean(img[:, :, 0])
        g_mean = np.mean(img[:, :, 1])
        r_mean = np.mean(img[:, :, 2])

        print("平均色彩值:")
        print(f"{some_value:.2f}")
        print(f"{some_value:.2f}")
        print(f"{some_value:.2f}")

    except Exception as e:
        print(f"魔法出现异常: {e}")

def pixel_modification_magic():
    """像素修改魔法"""
    print("\n✨ 像素修改魔法")
    print("=" * 40)

    # 创建一个全黑的画布
    canvas = np.zeros((200, 200, 3), dtype=np.uint8)

    # 1. 绘制十字架魔法
    center_y, center_x = 100, 100
    canvas[center_y-20:center_y+21, center_x-2:center_x+3] = [0, 255, 255]  # 水平线
    canvas[center_y-2:center_y+3, center_x-20:center_x+21] = [0, 255, 255]  # 垂直线

    # 2. 绘制彩色方块魔法
    colors = [
        [255, 0, 0],    # 红
        [0, 255, 0],    # 绿
        [0, 0, 255],    # 蓝
        [255, 255, 0],  # 黄
    ]

    for i, color in enumerate(colors):
        y_start = 20 + i * 40
        canvas[y_start:y_start+30, 20:50] = color

    # 3. 保存修改后的图像
    cv2.imwrite('pixel_magic_result.jpg', canvas)
    print("魔法图像已保存为: pixel_magic_result.jpg")

if __name__ == "__main__":
    print("🪄 欢迎来到像素魔法阵的世界！")
    print("让我们一起探索图像像素的奥秘...\n")

    pixel_magic_basics()
    pixel_region_magic()
    real_image_pixel_magic()
    pixel_modification_magic()

    print("\n🎊 像素魔法学习完成！")
    print("你现在已经掌握了图像像素的基本操作魔法。")
