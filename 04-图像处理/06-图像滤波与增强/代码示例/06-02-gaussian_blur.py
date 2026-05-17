#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
高斯模糊处理 - 图像处理项目示例
展示高斯模糊处理的核心功能和应用

功能特性：
- 高斯模糊处理的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


学习目标：
- 掌握高斯模糊的基本原理和应用场景
- 理解高斯核的生成和参数含义
- 学会在不同场景下选择合适的高斯模糊参数

魔法学徒注意事项：
- 高斯模糊是一种加权平均的平滑滤波
- 标准差σ越大，模糊程度越强
- 核大小通常选择(6*σ+1)或更大的奇数
- 高斯模糊对去除高斯噪声非常有效

import cv2
import numpy as np


def gaussian_kernel_demo():
 """高斯核可视化演示"""
 print("  高斯核可视化魔法")
 print("=" * 40)

 # 创建不同大小的高斯核
 kernel_sizes = [(3, 3), (5, 5), (7, 7), (9, 9)]
 sigma = 1.0

 for size in kernel_sizes:
 # 生成高斯核
 kernel = cv2.getGaussianKernel(size[0], sigma)
 kernel_2d = kernel * kernel.T  # 二维高斯核

 print(f"\n高斯核大小: {size}, σ={sigma}")
 print("二维高斯核:")
 print(kernel_2d)
 print(f"核元素和: {kernel_2d.sum():.6f}")

def gaussian_blur_comparison():
 """高斯模糊效果对比"""
 print("\n  高斯模糊效果对比")
 print("=" * 40)

 # 创建测试图像
 test_img = np.zeros((300, 600, 3), dtype=np.uint8)

 # 绘制一些图案
 cv2.rectangle(test_img, (50, 50), (250, 250), (255, 255, 255), -1)
 cv2.circle(test_img, (450, 150), 80, (255, 255, 255), -1)

 # 添加一些噪声
 noise = np.random.randint(0, 50, test_img.shape, dtype=np.uint8)
 noisy_img = cv2.add(test_img, noise)

 # 应用不同参数的高斯模糊
 blur_params = [
 (3, 0.5), # 小核，大σ
 (5, 1.0), # 中等参数
 (7, 1.5), # 大核
 (9, 2.0) # 最大模糊
 ]

 results = [noisy_img]
 labels = ["原图(噪声)"]

 for kernel_size, sigma in blur_params:
 blurred = cv2.GaussianBlur(noisy_img, (kernel_size, kernel_size), sigma)
 results.append(blurred)
 labels.append(f"核{kernel_size}x{kernel_size}, σ={sigma}")

 # 水平拼接显示对比
 comparison = np.hstack(results)

 # 保存对比结果
 cv2.imwrite('gaussian_blur_comparison.jpg', comparison)
 print("高斯模糊对比结果已保存为: gaussian_blur_comparison.jpg")

 # 显示参数对比
 print("\n参数对比分析:")
 for i, (label, img) in enumerate(zip(labels, results)):
 if i == 0:  # 跳过原图
 continue
 # 计算图像方差（衡量模糊程度）
 gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
 variance = np.var(gray.astype(np.float32))
 print(f"{label}: 图像方差 = {variance:.2f}")

def adaptive_gaussian_blur():
 """自适应高斯模糊"""
 print("\n  自适应高斯模糊魔法")
 print("=" * 40)

 # 读取图像或创建测试图像
 try:
 img = cv2.imread('test_image.jpg')
 if img is None:
 raise FileNotFoundError
 except:
 # 创建一个复杂的测试图像
 img = np.random.randint(100, 200, (400, 400, 3), dtype=np.uint8)
 # 添加一些结构
 cv2.rectangle(img, (100, 100), (300, 300), (255, 255, 255), 2)
 cv2.circle(img, (200, 200), 50, (255, 255, 255), 2)

 # 根据图像复杂度自适应选择模糊参数
 gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
 complexity = np.var(gray.astype(np.float32))

 print(f"图像复杂度(方差): {complexity:.2f}")

 if complexity > 5000:  # 高复杂度图像
 kernel_size, sigma = 9, 2.0
 print("检测到高复杂度图像，使用强模糊参数")
 elif complexity > 2000:  # 中等复杂度
 kernel_size, sigma = 5, 1.0
 print("检测到中等复杂度图像，使用中等模糊参数")
 else:  # 低复杂度
 kernel_size, sigma = 3, 0.5
 print("检测到低复杂度图像，使用轻微模糊参数")

 # 应用自适应模糊
 adaptive_blurred = cv2.GaussianBlur(img, (kernel_size, kernel_size), sigma)

 # 保存结果
 cv2.imwrite('original_image.jpg', img)
 cv2.imwrite('adaptive_gaussian_blur.jpg', adaptive_blurred)

 print("自适应高斯模糊结果已保存!")

def gaussian_blur_real_world():
 """高斯模糊实际应用"""
 print("\n  高斯模糊实际应用")
 print("=" * 40)

 # 创建一个模拟的实际应用场景
 # 模拟人脸图像
 face_img = np.random.randint(150, 200, (300, 300, 3), dtype=np.uint8)

 # 添加人脸特征
 cv2.ellipse(face_img, (150, 150), (60, 80), 0, 0, 360, (100, 100, 100), -1)  # 脸部
 cv2.ellipse(face_img, (135, 130), (15, 20), 0, 0, 360, (255, 255, 255), -1)  # 左眼
 cv2.ellipse(face_img, (165, 130), (15, 20), 0, 0, 360, (255, 255, 255), -1)  # 右眼
 cv2.ellipse(face_img, (150, 180), (8, 12), 0, 0, 360, (50, 50, 50), -1) # 鼻子
 cv2.ellipse(face_img, (150, 210), (20, 10), 0, 0, 360, (100, 100, 100), -1)  # 嘴巴

 # 添加背景文字（模拟隐私保护场景）
 cv2.putText(face_img, "PRIVACY", (50, 50), cv2.FONT_HERSHEY_SIMPLEX,
 1, (255, 255, 255), 2)

 # 1. 人脸隐私保护 - 局部高斯模糊
 privacy_mask = np.zeros_like(face_img[:, :, 0])
 cv2.ellipse(privacy_mask, (150, 150), (40, 50), 0, 0, 360, 255, -1)

 # 应用局部模糊
 blurred_face = face_img.copy()
 eye_region = blurred_face[110:190, 110:190]  # 眼睛区域
 eye_blurred = cv2.GaussianBlur(eye_region, (15, 15), 3)
 blurred_face[110:190, 110:190] = eye_blurred

 # 2. 背景虚化效果
 background_blur = cv2.GaussianBlur(face_img, (21, 21), 5)

 # 保存各种应用效果
 cv2.imwrite('original_face.jpg', face_img)
 cv2.imwrite('privacy_protected_face.jpg', blurred_face)
 cv2.imwrite('background_blur_effect.jpg', background_blur)

 print("高斯模糊实际应用结果已保存:")
 print("  - original_face.jpg: 原图")
 print("  - privacy_protected_face.jpg: 隐私保护版本")
 print("  - background_blur_effect.jpg: 背景虚化效果")

def performance_comparison():
 """性能对比测试"""
 print("\n  高斯模糊性能测试")
 print("=" * 40)

 # 创建大尺寸测试图像
 large_img = np.random.randint(0, 256, (1000, 1000, 3), dtype=np.uint8)

 import time

 # 测试不同参数的处理时间
 test_params = [
 (3, 0.5, "小核轻模糊"),
 (5, 1.0, "标准参数"),
 (9, 2.0, "大核强模糊"),
 (15, 3.0, "超强模糊")
 ]

 print("性能测试结果:")
 for kernel_size, sigma, desc in test_params:
 start_time = time.time()
 result = cv2.GaussianBlur(large_img, (kernel_size, kernel_size), sigma)
 end_time = time.time()

 processing_time = end_time - start_time
 print(f"处理时间: {processing_time:.4f} 秒")
if __name__ == "__main__":
 print("  欢迎来到高斯模糊魔法世界！")
 print("让我们探索图像平滑的奥秘...\n")

 gaussian_kernel_demo()
 gaussian_blur_comparison()
 adaptive_gaussian_blur()
 gaussian_blur_real_world()
 performance_comparison()

 print("\n  高斯模糊魔法学习完成！")
 print("你现在已经掌握了高斯模糊的核心魔法技巧。")
