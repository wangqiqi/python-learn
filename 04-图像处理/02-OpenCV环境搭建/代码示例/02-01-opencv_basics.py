#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
OpenCV基础操作 - 图像处理项目示例
展示OpenCV基础操作的核心功能和应用

功能特性：
- OpenCV基础操作的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# OpenCV库基础代码示例

import os
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]

print("===== OpenCV库基础操作示例 =====")
print(f"当前使用的OpenCV版本: {cv2.__version__}")


# ------------------------------
# 1. 图像的读取、显示和保存
# ------------------------------
print("\n===== 1. 图像的读取、显示和保存 =====")


# 为了演示，我们先创建一个测试图像

def create_test_image():
 # 创建一个500x500的BGR图像，初始为黑色
 img = np.zeros((500, 500, 3), dtype=np.uint8)
 
 # 绘制一些形状用于测试
 # 绘制一个蓝色矩形
 cv2.rectangle(img, (100, 100), (400, 400), (255, 0, 0), -1)  # BGR格式，-1表示填充
 
 # 绘制一个绿色圆形
 cv2.circle(img, (250, 250), 100, (0, 255, 0), -1)
 
 # 绘制一个红色线段
 cv2.line(img, (100, 250), (400, 250), (0, 0, 255), 5)
 cv2.line(img, (250, 100), (250, 400), (0, 0, 255), 5)
 
 # 保存测试图像
 cv2.imwrite('opencv_test_image.png', img)
 print("已创建测试图像'opencv_test_image.png'")
 return img

# 创建测试图像
img = create_test_image()

# 读取图像
print("\n读取测试图像...")
img = cv2.imread('opencv_test_image.png')

# 检查图像是否成功读取
if img is None:
 print("无法读取图像")
else:
 print(f"图像形状: {img.shape}")  # (高度, 宽度, 通道数)
 print(f"图像数据类型: {img.dtype}")
 height, width = img.shape[:2]
 print(f"图像尺寸: {width}x{height} pixels")

# 显示图像（注意：OpenCV默认使用BGR格式）
print("\n显示图像（按任意键关闭窗口）...")
cv2.imshow('Original Image (BGR)', img)
cv2.waitKey(0)  # 等待用户按键
cv2.destroyAllWindows()  # 关闭所有窗口

# 使用Matplotlib显示图像（需要转换为RGB格式）
print("\n使用Matplotlib显示图像...")
# BGR转RGB
rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# 显示图像
plt.figure(figsize=(8, 6))
plt.imshow(rgb_img)
plt.title('图像 (RGB格式)')
plt.axis('off')  # 关闭坐标轴
plt.tight_layout()
plt.show()

# 保存图像
print("\n保存图像...")
save_path = 'saved_with_opencv.png'
cv2.imwrite(save_path, img)

# 检查是否保存成功
if os.path.exists(save_path):
 print(f"图像已成功保存到: {save_path}")
else:
 print("图像保存失败")


# ------------------------------
# 2. 色彩空间转换
# ------------------------------
print("\n===== 2. 色彩空间转换 =====")

# BGR转灰度
print("\nBGR转灰度...")
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
print(f"灰度图像形状: {gray_img.shape}")

# 显示灰度图像
cv2.imshow('Grayscale Image', gray_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# BGR转HSV
print("\nBGR转HSV...")
hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
print(f"HSV图像形状: {hsv_img.shape}")

# 保存灰度图像
gray_save_path = 'gray_version.png'
cv2.imwrite(gray_save_path, gray_img)
print(f"灰度图像已保存到: {gray_save_path}")


# ------------------------------
# 3. 图像的几何变换
# ------------------------------
print("\n===== 3. 图像的几何变换 =====")

# 1. 图像缩放
print("\n图像缩放...")

# 方法1：指定新的宽度和高度
print("方法1: 指定新的尺寸为300x200")
resized_img1 = cv2.resize(img, (300, 200))
print(f"缩放后尺寸: {resized_img1.shape[1]}x{resized_img1.shape[0]}")

# 方法2：按比例缩放
print("方法2: 缩小为原来的0.5倍")
scale_factor = 0.5
resized_img2 = cv2.resize(img, None, fx=scale_factor, fy=scale_factor)
print(f"缩放后尺寸: {resized_img2.shape[1]}x{resized_img2.shape[0]}")

# 方法3：放大并使用不同的插值方法
print("方法3: 放大为原来的2倍，使用INTER_CUBIC插值")
resized_img3 = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
print(f"缩放后尺寸: {resized_img3.shape[1]}x{resized_img3.shape[0]}")

# 显示缩放结果
cv2.imshow('Resized 300x200', resized_img1)
cv2.imshow('Resized 0.5x', resized_img2)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 2. 图像平移
print("\n图像平移...")

# 定义平移矩阵
# [[1, 0, tx], [0, 1, ty]]，其中tx是x方向的偏移量，ty是y方向的偏移量
tx, ty = 100, 50  # 向右移动100像素，向下移动50像素
print(f"向右移动{tx}像素，向下移动{ty}像素")
M_translate = np.float32([[1, 0, tx], [0, 1, ty]])

# 执行平移操作
translated_img = cv2.warpAffine(img, M_translate, (width, height))

# 显示平移结果
cv2.imshow('Translated Image', translated_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 3. 图像旋转
print("\n图像旋转...")

# 定义旋转中心（图像中心点）
center = (width // 2, height // 2)

# 定义旋转角度（正值表示逆时针旋转）
angle = 45
print(f"逆时针旋转{angle}度")

# 定义缩放因子
scale = 1.0

# 计算旋转矩阵
M_rotate = cv2.getRotationMatrix2D(center, angle, scale)

# 执行旋转操作
rotated_img = cv2.warpAffine(img, M_rotate, (width, height))

# 显示旋转结果
cv2.imshow('Rotated Image', rotated_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 4. 图像翻转
print("\n图像翻转...")

# 水平翻转（左右翻转）
print("水平翻转（左右翻转）")
h_flip = cv2.flip(img, 1)

# 垂直翻转（上下翻转）
print("垂直翻转（上下翻转）")
v_flip = cv2.flip(img, 0)

# 同时水平和垂直翻转
print("同时水平和垂直翻转")
b_flip = cv2.flip(img, -1)

# 显示翻转结果
cv2.imshow('Horizontal Flip', h_flip)
cv2.imshow('Vertical Flip', v_flip)
cv2.imshow('Both Flips', b_flip)
cv2.waitKey(0)
cv2.destroyAllWindows()


# ------------------------------
# 4. 图像变换器类实现
# ------------------------------
print("\n===== 4. 图像变换器类实现 =====")

class ImageTransformer:
 def __init__(self):
 self.image = None
 self.original_image = None
 self.filename = "transformed_image.png"
 
 def load_image(self, file_path):
 """加载图像"""
 self.image = cv2.imread(file_path)
 if self.image is not None:
 # 保存原始图像的副本
 self.original_image = self.image.copy()
 print(f"成功加载图像，尺寸: {self.image.shape[:2]}")
 return True
 else:
 print(f"无法加载图像: {file_path}")
 return False
 
 def display(self, title="Image"):
 """显示图像"""
 if self.image is not None:
 cv2.imshow(title, self.image)
 cv2.waitKey(0)
 cv2.destroyAllWindows()
 
 def resize(self, width=None, height=None, scale_factor=None):
 """调整图像大小"""
 if self.image is not None:
 if scale_factor is not None:
 # 按比例缩放
 self.image = cv2.resize(self.image, None, fx=scale_factor, fy=scale_factor)
 elif width is not None and height is not None:
 # 指定新的宽度和高度
 self.image = cv2.resize(self.image, (width, height))
 print(f"图像已调整大小: {self.image.shape[:2]}")
 
 def rotate(self, angle):
 """旋转图像"""
 if self.image is not None:
 height, width = self.image.shape[:2]
 center = (width // 2, height // 2)
 M = cv2.getRotationMatrix2D(center, angle, 1.0)
 self.image = cv2.warpAffine(self.image, M, (width, height))
 print(f"图像已旋转 {angle} 度")
 
 def flip(self, mode=1):
 """翻转图像：1-水平翻转，0-垂直翻转，-1-同时水平垂直翻转"""
 if self.image is not None:
 self.image = cv2.flip(self.image, mode)
 flip_type = {1: "水平", 0: "垂直", -1: "水平和垂直"}
 print(f"图像已{flip_type.get(mode, '')}翻转")
 
 def convert_to_gray(self):
 """转换为灰度图"""
 if self.image is not None:
 self.image = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
 print("图像已转换为灰度图")
 
 def color_space_convert(self, conversion_code):
 """色彩空间转换"""
 if self.image is not None:
 self.image = cv2.cvtColor(self.image, conversion_code)
 print(f"图像已进行色彩空间转换")
 
 def save(self, filename=None):
 """保存图像"""
 if self.image is not None:
 save_path = filename if filename else self.filename
 cv2.imwrite(save_path, self.image)
 print(f"图像已保存到: {save_path}")
 
 def reset(self):
 """重置为原始图像"""
 if self.original_image is not None:
 self.image = self.original_image.copy()
 print("图像已重置为原始状态")

# 使用图像变换器类的示例
print("\n使用图像变换器类进行图像处理...")
transformer = ImageTransformer()

# 加载图像
transformer.load_image('opencv_test_image.png')

# 显示原始图像
print("显示原始图像...")
transformer.display("Original Image")

# 调整大小
print("\n调整图像大小...")
transformer.resize(width=800, height=600)

# 旋转图像
print("\n旋转图像...")
transformer.rotate(30)  # 逆时针旋转30度

# 水平翻转
print("\n水平翻转图像...")
transformer.flip(1)

# 显示变换后的图像
print("\n显示变换后的图像...")
transformer.display("Transformed Image")

# 保存变换后的图像
print("\n保存变换后的图像...")
transformer.save('transformed_example.jpg')

print("\n===== OpenCV库基础示例完成 =====")
print("请查看生成的图像文件以了解各种处理效果。")
print("下节课我们将学习图像滤波和阈值处理技术！")
