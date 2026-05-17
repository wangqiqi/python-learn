#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
基础滤波算法 - 图像处理项目示例
展示基础滤波算法的核心功能和应用

功能特性：
- 基础滤波算法的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""

import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


# ------------------------------
# 1. 准备测试图像
# ------------------------------

# 创建带噪声的测试图像
def create_test_image():
 # 创建一个600x400的白色背景图像
 img = np.ones((400, 600, 3), dtype=np.uint8) * 255
 
 # 绘制一些形状
 # 矩形
 cv2.rectangle(img, (100, 100), (500, 300), (0, 0, 0), 3)
 # 圆形
 cv2.circle(img, (300, 200), 80, (0, 0, 0), 3)
 # 三角形
 pts = np.array([[300, 100], [250, 200], [350, 200]], np.int32)
 cv2.polylines(img, [pts], True, (0, 0, 0), 3)
 # 添加文本
 cv2.putText(img, "OpenCV滤波测试", (180, 350), 
 cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
 
 # 添加高斯噪声
 mean = 0
 stddev = 15
 noise = np.zeros(img.shape, np.uint8)
 cv2.randn(noise, mean, stddev)
 noisy_img = cv2.add(img, noise)
 
 # 添加椒盐噪声
 salt_pepper_ratio = 0.02
 salt_pepper_img = noisy_img.copy()
 total_pixels = salt_pepper_img.size // 3
 num_salt = int(total_pixels * salt_pepper_ratio * 0.5)
 num_pepper = int(total_pixels * salt_pepper_ratio * 0.5)
 
 # 添加盐噪声（白色像素）
 coords = [np.random.randint(0, i-1, num_salt) for i in salt_pepper_img.shape[:2]]
 salt_pepper_img[coords[0], coords[1]] = [255, 255, 255]
 
 # 添加椒噪声（黑色像素）
 coords = [np.random.randint(0, i-1, num_pepper) for i in salt_pepper_img.shape[:2]]
 salt_pepper_img[coords[0], coords[1]] = [0, 0, 0]
 
 # 保存测试图像
 cv2.imwrite('noisy_test_image.png', salt_pepper_img)
 print("已创建带噪声的测试图像: 'noisy_test_image.png'")
 
 return salt_pepper_img

# 创建测试图像
img = create_test_image()

# 转换为灰度图用于后续处理
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 显示原始图像
print("\n显示原始图像...")
cv2.imshow('Original Image', img)
cv2.imshow('Grayscale Image', gray)
cv2.waitKey(0)
cv2.destroyAllWindows()


# ------------------------------
# 2. 图像滤波
# ------------------------------
 print("\n===== 2. 图像滤波 =====")
