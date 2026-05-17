#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
基础阈值处理 - 图像处理项目示例
展示基础阈值处理的核心功能和应用

功能特性：
- 基础阈值处理的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


学习目标：
- 掌握全局阈值和自适应阈值的基本原理
- 理解 Otsu 自动阈值算法的数学基础
- 学会选择合适的阈值处理方法

魔法学徒注意事项：
- 全局阈值适合光照均匀的图像
- 自适应阈值适合光照不均匀的场景
- Otsu算法能自动找到最佳阈值分割点
- 二值化是图像分割的基础操作

from matplotlib import pyplot as plt
import cv2
import numpy as np


def global_thresholding_demo():
 """全局阈值处理演示"""
 print("🌍 全局阈值处理魔法")
 print("=" * 40)

 # 创建一个渐变测试图像
 gradient = np.zeros((300, 400), dtype=np.uint8)
 for i in range(400):
 gradient[:, i] = int(255 * i / 400)  # 创建水平渐变

 # 添加一些随机噪声
 noise = np.random.randint(0, 50, gradient.shape, dtype=np.uint8)
 test_img = cv2.add(gradient, noise)

 # 应用不同全局阈值
 thresholds = [50, 100, 150, 200]
 results = []
 labels = []

 for thresh in thresholds:
 _, binary = cv2.threshold(test_img, thresh, 255, cv2.THRESH_BINARY)
 _, binary_inv = cv2.threshold(test_img, thresh, 255, cv2.THRESH_BINARY_INV)
 _, trunc = cv2.threshold(test_img, thresh, 255, cv2.THRESH_TRUNC)
 _, tozero = cv2.threshold(test_img, thresh, 255, cv2.THRESH_TOZERO)

 # 组合显示
 combined = np.hstack([binary, binary_inv, trunc, tozero])
 results.append(combined)
 labels.append(f"阈值={thresh}")

 # 显示原图
 cv2.imwrite('original_gradient.jpg', test_img)

 # 保存阈值处理结果
 for i, (result, label) in enumerate(zip(results, labels)):
 cv2.imwrite(f'global_threshold_{i+1}_{label.replace("=", "_")}.jpg', result)

 print("全局阈值处理结果已保存!")

def otsu_thresholding_magic():
 """Otsu自动阈值魔法"""
 print("\n  Otsu自动阈值魔法")
 print("=" * 40)

 # 创建双峰分布的测试图像（适合Otsu算法）
 img = np.zeros((300, 400), dtype=np.uint8)

 # 创建两个不同的灰度区域
 img[:, :200] = np.random.normal(100, 15, (300, 200)).astype(np.uint8)  # 暗区域
 img[:, 200:] = np.random.normal(180, 15, (300, 200)).astype(np.uint8)  # 亮区域

 # 确保像素值在0-255范围内
 img = np.clip(img, 0, 255)

 # 计算直方图
 hist = cv2.calcHist([img], [0], None, [256], [0, 256])
 hist = hist.flatten()

 # 手动实现Otsu算法
 def manual_otsu_threshold(hist):
 total_pixels = np.sum(hist)
 sum_total = np.sum(np.arange(256) * hist)

 max_variance = 0
 best_threshold = 0

 for t in range(1, 256):
 # 背景像素
 w_b = np.sum(hist[:t])
 if w_b == 0:
 continue

 # 前景像素
 w_f = total_pixels - w_b
 if w_f == 0:
 break

 # 背景和前景的平均灰度
 sum_b = np.sum(np.arange(t) * hist[:t])
 mean_b = sum_b / w_b
 mean_f = (sum_total - sum_b) / w_f

 # 类间方差
 variance = w_b * w_f * (mean_b - mean_f) ** 2

 if variance > max_variance:
 max_variance = variance
 best_threshold = t

 return best_threshold

 # 使用手动Otsu和OpenCV的Otsu对比
 manual_thresh = manual_otsu_threshold(hist)
 opencv_thresh, otsu_result = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

 print(f"手动计算Otsu阈值: {manual_thresh}")
 print(f"OpenCV Otsu阈值: {opencv_thresh}")

 # 保存结果
 cv2.imwrite('otsu_test_image.jpg', img)
 cv2.imwrite('otsu_manual_result.jpg', cv2.threshold(img, manual_thresh, 255, cv2.THRESH_BINARY)[1])
 cv2.imwrite('otsu_opencv_result.jpg', otsu_result)

 print("Otsu算法对比结果已保存!")

def adaptive_thresholding_demo():
 """自适应阈值处理演示"""
 print("\n🎭 自适应阈值处理魔法")
 print("=" * 40)

 # 创建光照不均匀的测试图像
 img = np.zeros((300, 400), dtype=np.uint8)

 # 创建光照渐变（从左到右变暗）
 for i in range(400):
 brightness = 255 * (1 - i / 400 * 0.7)  # 光照从左到右递减
 img[:, i] = np.random.normal(brightness, 20, 300).astype(np.uint8)

 # 确保像素值在合理范围内
 img = np.clip(img, 30, 255)

 # 全局阈值处理（效果不佳）
 _, global_thresh = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

 # 自适应阈值处理
 # 方法1: 均值自适应
 adaptive_mean = cv2.adaptiveThreshold(
 img, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2
 )

 # 方法2: 高斯自适应
 adaptive_gaussian = cv2.adaptiveThreshold(
 img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
 )

 # 保存对比结果
 cv2.imwrite('uneven_lighting.jpg', img)
 cv2.imwrite('global_threshold_result.jpg', global_thresh)
 cv2.imwrite('adaptive_mean_result.jpg', adaptive_mean)
 cv2.imwrite('adaptive_gaussian_result.jpg', adaptive_gaussian)

 print("自适应阈值处理对比结果已保存!")
 print("可以看到全局阈值在光照不均匀时效果不佳，而自适应阈值能更好地处理这种情况。")

def multi_thresholding_techniques():
 """多阈值处理技术"""
 print("\n  多阈值处理技术")
 print("=" * 40)

 # 创建复杂场景的测试图像
 img = np.zeros((300, 300), dtype=np.uint8)

 # 创建三个不同灰度区域
 cv2.circle(img, (75, 75), 60, 80, -1) # 暗区域
 cv2.circle(img, (150, 150), 60, 160, -1) # 中等区域
 cv2.circle(img, (225, 225), 60, 240, -1) # 亮区域

 # 添加一些重叠区域
 cv2.circle(img, (112, 112), 40, 120, -1)
 cv2.circle(img, (187, 187), 40, 200, -1)

 # 多级阈值处理
 thresholds = [100, 160, 220]

 # 创建多级二值图像
 multi_level = np.zeros_like(img)
 colors = [64, 128, 192, 255]  # 四个灰度级别

 for i, thresh in enumerate(thresholds + [255]):
 mask = cv2.threshold(img, thresh, 255, cv2.THRESH_BINARY)[1]
 if i == 0:
 multi_level = np.where(mask > 0, colors[i], 0)
 else:
 prev_thresh = thresholds[i-1] if i < len(thresholds) else 0
 prev_mask = cv2.threshold(img, prev_thresh, 255, cv2.THRESH_BINARY)[1]
 region = cv2.bitwise_and(mask, cv2.bitwise_not(prev_mask))
 multi_level = np.where(region > 0, colors[i], multi_level)

 # 保存结果
 cv2.imwrite('multi_region_image.jpg', img)
 cv2.imwrite('multi_level_threshold.jpg', multi_level)

 print("多级阈值处理结果已保存!")

def thresholding_performance_analysis():
 """阈值处理性能分析"""
 print("\n  阈值处理性能分析")
 print("=" * 40)

 # 创建测试图像
 test_sizes = [(200, 200), (500, 500), (1000, 1000)]

 methods = [
 ("全局阈值", lambda img: cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)[1]),
 ("Otsu阈值", lambda img: cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]),
 ("均值自适应", lambda img: cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)),
 ("高斯自适应", lambda img: cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2))
 ]

 import time

 print("阈值处理方法性能对比:")
 print("图像尺寸 方法 处理时间(ms)")
 print("-" * 50)

 for size in test_sizes:
 # 创建随机测试图像
 test_img = np.random.randint(0, 256, size, dtype=np.uint8)

 for method_name, method_func in methods:
 start_time = time.time()
 result = method_func(test_img)
 end_time = time.time()

 processing_time = (end_time - start_time) * 1000  # 转换为毫秒
 print("<12")

def real_world_application():
 """阈值处理实际应用"""
 print("\n  阈值处理实际应用")
 print("=" * 40)

 # 创建模拟文档图像
 document = np.ones((400, 600), dtype=np.uint8) * 240  # 浅灰色背景

 # 添加文字（深色）
 cv2.putText(document, "DOCUMENT SCANNING", (50, 100),
 cv2.FONT_HERSHEY_SIMPLEX, 1.5, 50, 3)
 cv2.putText(document, "Thresholding Demo", (50, 150),
 cv2.FONT_HERSHEY_SIMPLEX, 1, 80, 2)
 cv2.putText(document, "OpenCV Image Processing", (50, 200),
 cv2.FONT_HERSHEY_SIMPLEX, 0.8, 60, 2)

 # 添加一些污渍和噪声
 for _ in range(50):
 x, y = np.random.randint(0, 600), np.random.randint(0, 400)
 cv2.circle(document, (x, y), np.random.randint(1, 5), np.random.randint(0, 100), -1)

 # 1. 全局阈值（适合干净文档）
 _, global_binary = cv2.threshold(document, 120, 255, cv2.THRESH_BINARY)

 # 2. Otsu自动阈值（自动找到最佳分割点）
 _, otsu_binary = cv2.threshold(document, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

 # 3. 自适应阈值（处理光照不均）
 adaptive_binary = cv2.adaptiveThreshold(
 document, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
 )

 # 保存各种处理结果
 cv2.imwrite('document_original.jpg', document)
 cv2.imwrite('document_global_threshold.jpg', global_binary)
 cv2.imwrite('document_otsu_threshold.jpg', otsu_binary)
 cv2.imwrite('document_adaptive_threshold.jpg', adaptive_binary)

 print("文档图像阈值处理结果已保存!")
 print("对比不同阈值方法在文档处理中的效果差异。")

if __name__ == "__main__":
 print("🔮 欢迎来到阈值处理魔法世界！")
 print("让我们探索图像二值化的奥秘...\n")

 global_thresholding_demo()
 otsu_thresholding_magic()
 adaptive_thresholding_demo()
 multi_thresholding_techniques()
 thresholding_performance_analysis()
 real_world_application()

 print("\n  阈值处理魔法学习完成！")
 print("你现在已经掌握了图像二值化的核心魔法技巧。")
