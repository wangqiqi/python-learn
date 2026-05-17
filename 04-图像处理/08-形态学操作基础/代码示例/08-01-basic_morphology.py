#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
基础形态学操作 - 图像处理项目示例
展示基础形态学操作的核心功能和应用

功能特性：
- 基础形态学操作的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


学习目标：
- 掌握腐蚀和膨胀的基本原理
- 理解开运算和闭运算的应用
- 学会选择合适的结构元素

魔法学徒注意事项：
- 腐蚀：缩小亮区域，消除小噪声
- 膨胀：扩大亮区域，填补小空洞
- 开运算：先腐蚀后膨胀，去除噪声
- 闭运算：先膨胀后腐蚀，填补空洞

import cv2
import numpy as np


def basic_morphological_operations():
 """基础形态学操作演示"""
 print("  基础形态学操作魔法")
 print("=" * 40)

 # 创建测试图像
 img = np.zeros((300, 300), dtype=np.uint8)

 # 绘制一些形状
 cv2.rectangle(img, (50, 50), (250, 250), 255, -1)  # 大矩形
 cv2.rectangle(img, (100, 100), (200, 200), 0, -1)  # 内部黑色矩形
 cv2.circle(img, (150, 75), 20, 255, -1) # 小圆点（噪声）
 cv2.circle(img, (75, 150), 15, 0, -1) # 小黑洞

 # 定义结构元素
 kernel = np.ones((5, 5), np.uint8)

 # 腐蚀操作
 eroded = cv2.erode(img, kernel, iterations=1)

 # 膨胀操作
 dilated = cv2.dilate(img, kernel, iterations=1)

 # 开运算
 opened = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)

 # 闭运算
 closed = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel)

 # 保存结果
 cv2.imwrite('morph_original.jpg', img)
 cv2.imwrite('morph_eroded.jpg', eroded)
 cv2.imwrite('morph_dilated.jpg', dilated)
 cv2.imwrite('morph_opened.jpg', opened)
 cv2.imwrite('morph_closed.jpg', closed)

 print("形态学操作结果已保存!")

def different_kernel_shapes():
 """不同结构元素形状的效果"""
 print("\n🔷 不同结构元素形状效果")
 print("=" * 40)

 # 创建测试图像
 img = np.zeros((200, 200), dtype=np.uint8)
 cv2.circle(img, (100, 100), 60, 255, -1)
 cv2.rectangle(img, (80, 80), (120, 120), 0, -1)

 # 不同形状的结构元素
 kernels = {
 '矩形3x3': np.ones((3, 3), np.uint8),
 '矩形5x5': np.ones((5, 5), np.uint8),
 '十字架': cv2.getStructuringElement(cv2.MORPH_CROSS, (5, 5)),
 '椭圆': cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
 }

 for name, kernel in kernels.items():
 eroded = cv2.erode(img, kernel, iterations=1)
 cv2.imwrite(f'kernel_{name.lower().replace("x", "_")}.jpg', eroded)

 print("不同结构元素效果已保存!")

def morphological_gradient():
 """形态学梯度"""
 print("\n  形态学梯度魔法")
 print("=" * 40)

 # 读取图像
 img = cv2.imread('test_image.jpg', cv2.IMREAD_GRAYSCALE)
 if img is None:
 img = np.random.randint(100, 200, (300, 300), dtype=np.uint8)

 kernel = np.ones((3, 3), np.uint8)

 # 形态学梯度 = 膨胀 - 腐蚀
 dilated = cv2.dilate(img, kernel)
 eroded = cv2.erode(img, kernel)
 gradient = dilated - eroded

 # 保存结果
 cv2.imwrite('morph_gradient.jpg', gradient)
 print("形态学梯度结果已保存!")

if __name__ == "__main__":
 print("  欢迎来到形态学操作魔法世界！")
 print("让我们探索图像形态的奥秘...\n")

 basic_morphological_operations()
 different_kernel_shapes()
 morphological_gradient()

 print("\n  形态学操作魔法学习完成！")
 print("你现在已经掌握了图像形态学的基础魔法技巧。")
