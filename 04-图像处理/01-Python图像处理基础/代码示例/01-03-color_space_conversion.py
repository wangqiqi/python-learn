#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
色彩空间转换 - 图像处理项目示例
展示色彩空间转换的核心功能和应用

功能特性：
- 色彩空间转换的基础实现
- 实际应用场景演示
- 参数调优和效果对比

学习目标：
- 掌握RGB、HSV、灰度等色彩空间的概念
- 学会在不同色彩空间间转换
- 理解色彩空间在图像处理中的应用

魔法学徒注意事项：
- OpenCV的色彩空间顺序：BGR（非RGB）
- HSV空间：H(0-179), S(0-255), V(0-255)
- 灰度转换是最常用的色彩空间变换

作者：图像处理魔法学院
"""

from PIL import Image
import cv2
import matplotlib.pyplot as plt
import numpy as np


def basic_color_space_conversion():
    """基础色彩空间转换魔法"""
    print("🌈 基础色彩空间转换魔法")
    print("=" * 40)

    # 创建一个彩色测试图像
    test_img = np.zeros((300, 300, 3), dtype=np.uint8)

    # 绘制彩色区域
    test_img[0:100, :] = [255, 0, 0]      # 蓝色区域 (BGR)
    test_img[100:200, :] = [0, 255, 0]    # 绿色区域
    test_img[200:300, :] = [0, 0, 255]    # 红色区域

    # 1. RGB转灰度魔法
    gray_img = cv2.cvtColor(test_img, cv2.COLOR_BGR2GRAY)
    print(f"原图形状: {test_img.shape}")
    print(f"灰度图形状: {gray_img.shape}")

    # 2. RGB转HSV魔法
    hsv_img = cv2.cvtColor(test_img, cv2.COLOR_BGR2HSV)
    print(f"HSV图形状: {hsv_img.shape}")

    # 保存转换结果
    cv2.imwrite('color_test_original.jpg', test_img)
    cv2.imwrite('color_test_gray.jpg', gray_img)
    cv2.imwrite('color_test_hsv.jpg', hsv_img)

    print("色彩转换结果已保存!")

def hsv_color_detection_magic():
    """HSV色彩检测魔法"""
    print("\n🎨 HSV色彩检测魔法")
    print("=" * 40)

    # 创建一个多彩的测试图像
    colorful_img = np.random.randint(0, 256, (400, 400, 3), dtype=np.uint8)

    # 添加一些特定颜色的区域
    colorful_img[50:150, 50:150] = [0, 0, 255]      # 红色的BGR
    colorful_img[50:150, 250:350] = [255, 0, 0]     # 蓝色的BGR
    colorful_img[250:350, 50:150] = [0, 255, 0]     # 绿色的BGR
    colorful_img[250:350, 250:350] = [0, 255, 255]  # 黄色的BGR

    # 转换为HSV空间
    hsv_img = cv2.cvtColor(colorful_img, cv2.COLOR_BGR2HSV)

    # 定义不同颜色的HSV范围
    color_ranges = {
        "红色": ([0, 50, 50], [10, 255, 255]),
        "蓝色": ([90, 50, 50], [130, 255, 255]),
        "绿色": ([40, 50, 50], [80, 255, 255]),
        "黄色": ([20, 50, 50], [40, 255, 255])
    }

    # 为每个颜色创建掩码
    masks = {}
    for color_name, (lower, upper) in color_ranges.items():
        lower = np.array(lower, dtype=np.uint8)
        upper = np.array(upper, dtype=np.uint8)
        mask = cv2.inRange(hsv_img, lower, upper)
        masks[color_name] = mask
        print(f"{color_name}区域像素数量: {cv2.countNonZero(mask)}")

    # 保存结果
    cv2.imwrite('colorful_original.jpg', colorful_img)
    for color_name, mask in masks.items():
        cv2.imwrite(f'mask_{color_name.lower()}.jpg', mask)

def rgb_channel_separation_magic():
    """RGB通道分离魔法"""
    print("\n🔍 RGB通道分离魔法")
    print("=" * 40)

    # 读取或创建测试图像
    try:
        img = cv2.imread('test_image.jpg')
        if img is None:
            raise FileNotFoundError
    except:
        # 创建一个渐变测试图像
        img = np.zeros((300, 300, 3), dtype=np.uint8)
        for i in range(300):
            img[i, :, 0] = i * 255 // 300  # B通道渐变
            img[:, i, 1] = i * 255 // 300  # G通道渐变
            img[i, :, 2] = 255 - (i * 255 // 300)  # R通道渐变

    # 分离RGB通道
    b_channel, g_channel, r_channel = cv2.split(img)

    print("RGB通道信息:")
    print(f"  蓝色通道 - 形状: {b_channel.shape}, 值域: {b_channel.min()}-{b_channel.max()}")
    print(f"  绿色通道 - 形状: {g_channel.shape}, 值域: {g_channel.min()}-{g_channel.max()}")
    print(f"  红色通道 - 形状: {r_channel.shape}, 值域: {r_channel.min()}-{r_channel.max()}")

    # 创建单独的通道图像
    b_img = cv2.merge([b_channel, np.zeros_like(b_channel), np.zeros_like(b_channel)])
    g_img = cv2.merge([np.zeros_like(g_channel), g_channel, np.zeros_like(g_channel)])
    r_img = cv2.merge([np.zeros_like(r_channel), np.zeros_like(r_channel), r_channel])

    # 保存分离结果
    cv2.imwrite('channel_blue.jpg', b_img)
    cv2.imwrite('channel_green.jpg', g_img)
    cv2.imwrite('channel_red.jpg', r_img)
    cv2.imwrite('channels_separated.jpg', np.hstack([b_img, g_img, r_img]))

def color_space_analysis_magic():
    """色彩空间分析魔法"""
    print("\n📊 色彩空间分析魔法")
    print("=" * 40)

    # 创建分析用的测试图像
    analysis_img = np.zeros((200, 200, 3), dtype=np.uint8)

    # 添加不同饱和度的红色
    for i in range(200):
        saturation = i * 255 // 200
        analysis_img[i, :, :] = [0, saturation, 255]  # HSV中的红色，不同饱和度

    # 转换为HSV进行分析
    hsv_analysis = cv2.cvtColor(analysis_img, cv2.COLOR_BGR2HSV)

    # 分析H通道（色相）
    h_channel = hsv_analysis[:, :, 0]
    print("色相通道统计:")
    print(f"  范围: {h_channel.min()} - {h_channel.max()}")
    print(f"{some_value:.2f}")

    # 分析S通道（饱和度）
    s_channel = hsv_analysis[:, :, 1]
    print("饱和度通道统计:")
    print(f"  范围: {s_channel.min()} - {s_channel.max()}")
    print(f"{some_value:.2f}")

    # 分析V通道（明度）
    v_channel = hsv_analysis[:, :, 2]
    print("明度通道统计:")
    print(f"  范围: {v_channel.min()} - {v_channel.max()}")
    print(f"{some_value:.2f}")

    # 保存分析结果
    cv2.imwrite('color_analysis_test.jpg', analysis_img)

def advanced_color_conversion_magic():
    """高级色彩转换魔法"""
    print("\n🔮 高级色彩转换魔法")
    print("=" * 40)

    # 读取真实图像进行高级转换
    try:
        original = cv2.imread('test_image.jpg')
        if original is None:
            raise FileNotFoundError
    except:
        # 创建一个复杂的测试图像
        original = np.random.randint(50, 200, (400, 400, 3), dtype=np.uint8)

    # 1. RGB转LAB色彩空间（感知均匀色彩空间）
    lab_img = cv2.cvtColor(original, cv2.COLOR_BGR2LAB)
    print(f"LAB色彩空间转换完成，形状: {lab_img.shape}")

    # 2. RGB转YUV色彩空间（视频处理常用）
    yuv_img = cv2.cvtColor(original, cv2.COLOR_BGR2YUV)
    print(f"YUV色彩空间转换完成，形状: {yuv_img.shape}")

    # 3. 分析不同色彩空间的特性
    print("色彩空间对比分析:")
    print(f"  RGB - 值域: {original.min()}-{original.max()}")
    print(f"  LAB - 值域: {lab_img.min()}-{lab_img.max()}")
    print(f"  YUV - 值域: {yuv_img.min()}-{yuv_img.max()}")

    # 保存高级转换结果
    cv2.imwrite('color_lab_conversion.jpg', lab_img)
    cv2.imwrite('color_yuv_conversion.jpg', yuv_img)

if __name__ == "__main__":
    print("🌈 欢迎来到色彩空间转换魔法世界！")
    print("让我们探索各种色彩魔法的奥秘...\n")

    basic_color_space_conversion()
    hsv_color_detection_magic()
    rgb_channel_separation_magic()
    color_space_analysis_magic()
    advanced_color_conversion_magic()

    print("\n🎊 色彩空间转换魔法学习完成！")
    print("你现在已经掌握了在不同色彩空间间自由转换的魔法技巧。")
