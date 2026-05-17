#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
图像处理基础概念 - 图像处理项目示例
展示图像处理基础概念的核心功能和应用

功能特性：
- 图像处理基础概念的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


from PIL import Image, ImageEnhance
import numpy as np


# 设置中文显示（如果需要在matplotlib中显示中文）
# import matplotlib.pyplot as plt
# plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


# ------------------------------
# 1. NumPy图像操作示例
# ------------------------------
print("===== NumPy图像操作示例 =====")

# 创建一个黑色图像（300x300的RGB图像）
print("创建一个300x300的黑色RGB图像...")
black_image = np.zeros((300, 300, 3), dtype=np.uint8)

# 设置单个像素为红色
black_image[100, 100] = [255, 0, 0]
print("将(100,100)位置的像素设为红色")

# 设置一个区域为蓝色
black_image[200:250, 200:250] = [0, 0, 255]
print("将(200:250, 200:250)区域设为蓝色")

# 保存并显示这个图像
np_image = Image.fromarray(black_image)
np_image.save('numpy_image_example.png')
print("已保存NumPy创建的图像为'numpy_image_example.png'")

# 查看图像的数组表示信息
print(f"\n图像数组形状: {black_image.shape}")  # (高度, 宽度, 通道数)
print(f"图像数据类型: {black_image.dtype}")
print(f"图像数组大小: {black_image.size} 个元素")

# 尝试图像的数学运算
print("\n创建一个渐变图像...")
# 创建一个从左到右的灰度渐变
gradient = np.linspace(0, 255, 300, dtype=np.uint8)
gradient_image = np.tile(gradient, (300, 1))

# 转换为RGB图像
gradient_rgb = np.stack([gradient_image, gradient_image, gradient_image], axis=2)

# 增加亮度（乘以1.5）
bright_gradient = np.clip(gradient_rgb * 1.5, 0, 255).astype(np.uint8)

# 保存渐变图像
gradient_pil = Image.fromarray(bright_gradient)
gradient_pil.save('gradient_example.png')
print("已保存渐变图像为'gradient_example.png'")


# ------------------------------
# 2. PIL/Pillow库操作示例
# ------------------------------
print("\n===== PIL/Pillow库操作示例 =====")

# 首先，让我们创建一个简单的示例图像用于测试
print("创建一个测试图像...")
test_image = Image.new('RGB', (400, 300), color='white')
pixels = test_image.load()

# 在测试图像上绘制一些内容
for i in range(100, 300):
 for j in range(100, 200):
 pixels[i, j] = (255, 0, 0)  # 红色方块

for i in range(150, 250):
 for j in range(50, 150):
 pixels[i, j] = (0, 255, 0)  # 绿色方块

test_image.save('test_image.png')
print("已保存测试图像为'test_image.png'")

# 读取图像
print("\n读取测试图像...")
img = Image.open('test_image.png')

# 查看图像信息
print(f"图像格式: {img.format}")
print(f"图像尺寸: {img.size}")  # (宽度, 高度)
print(f"图像模式: {img.mode}")  # 'RGB'

# 1. 图像缩放示例
print("\n进行图像缩放操作...")
# 调整图像大小为200x200
resized_img = img.resize((200, 200))
resized_img.save('resized_image.png')
print("已保存缩放后的图像为'resized_image.png'")

# 按比例缩放（保持宽高比）
width, height = img.size
new_width = 300
new_height = int(height * (new_width / width))
proportional_resized = img.resize((new_width, new_height))
proportional_resized.save('proportional_resized.png')
print("已保存按比例缩放的图像为'proportional_resized.png'")

# 2. 图像裁剪示例
print("\n进行图像裁剪操作...")
# 裁剪图像，参数为(left, upper, right, lower)
cropped_img = img.crop((100, 50, 300, 250))
cropped_img.save('cropped_image.png')
print("已保存裁剪后的图像为'cropped_image.png'")

# 3. 图像旋转示例
print("\n进行图像旋转操作...")
# 旋转图像，参数为旋转角度
rotated_img = img.rotate(45)  # 顺时针旋转45度
rotated_img.save('rotated_image.png')
print("已保存旋转45度的图像为'rotated_image.png'")

# 旋转并扩展画布以包含整个图像
rotated_expanded = img.rotate(45, expand=True)
rotated_expanded.save('rotated_expanded.png')
print("已保存旋转并扩展的图像为'rotated_expanded.png'")

# 4. 图像增强示例
print("\n进行图像增强操作...")
# 调整亮度
enhancer = ImageEnhance.Brightness(img)
brightened_img = enhancer.enhance(1.5)  # 亮度增加50%
brightened_img.save('brightened_image.png')
print("已保存亮度增强的图像为'brightened_image.png'")

darkened_img = enhancer.enhance(0.5) # 亮度减少50%
darkened_img.save('darkened_image.png')
print("已保存亮度降低的图像为'darkened_image.png'")

# 调整对比度
enhancer = ImageEnhance.Contrast(img)
high_contrast = enhancer.enhance(2.0)  # 对比度增加100%
high_contrast.save('high_contrast.png')
print("已保存高对比度图像为'high_contrast.png'")

low_contrast = enhancer.enhance(0.5)  # 对比度降低50%
low_contrast.save('low_contrast.png')
print("已保存低对比度图像为'low_contrast.png'")

# 5. 转换为灰度图
print("\n将图像转换为灰度图...")
gray_img = img.convert('L')
gray_img.save('gray_image.png')
print("已保存灰度图像为'gray_image.png'")


# ------------------------------
# 3. 实现一个简单的棕褐色调滤镜
# ------------------------------
print("\n===== 实现棕褐色调滤镜 =====")

def sepia_filter(image):
 """将图像转换为棕褐色调"""
 width, height = image.size
 result = Image.new('RGB', (width, height))
 pixels = image.load()
 result_pixels = result.load()
 
 for i in range(width):
 for j in range(height):
 r, g, b = pixels[i, j]
 # Sepia公式
 tr = int(0.393 * r + 0.769 * g + 0.189 * b)
 tg = int(0.349 * r + 0.686 * g + 0.168 * b)
 tb = int(0.272 * r + 0.534 * g + 0.131 * b)
 
 # 确保值在0-255范围内
 result_pixels[i, j] = (
 min(255, tr), 
 min(255, tg), 
 min(255, tb)
 )
 
 return result

# 应用棕褐色调滤镜
sepia_img = sepia_filter(img)
sepia_img.save('sepia_image.png')
print("已保存棕褐色调图像为'sepia_image.png'")


# ------------------------------
# 4. 简单图像编辑器类
# ------------------------------
print("\n===== 简单图像编辑器类 =====")

class SimpleImageEditor:
 def __init__(self):
 self.image = None
 
 def open_image(self, file_path):
 """打开一张图片"""
 self.image = Image.open(file_path)
 print(f'已打开图像: {file_path}, 尺寸: {self.image.size}')
 
 def resize_image(self, width, height):
 """调整图像大小"""
 if self.image:
 self.image = self.image.resize((width, height))
 print(f'已调整图像大小为: {width}x{height}')
 
 def crop_image(self, left, upper, right, lower):
 """裁剪图像"""
 if self.image:
 self.image = self.image.crop((left, upper, right, lower))
 print(f'已裁剪图像，新尺寸: {self.image.size}')
 
 def rotate_image(self, angle, expand=True):
 """旋转图像"""
 if self.image:
 self.image = self.image.rotate(angle, expand=expand)
 print(f'已旋转图像 {angle} 度')
 
 def adjust_brightness(self, factor):
 """调整亮度"""
 if self.image:
 enhancer = ImageEnhance.Brightness(self.image)
 self.image = enhancer.enhance(factor)
 print(f'已调整亮度: {factor}倍')
 
 def adjust_contrast(self, factor):
 """调整对比度"""
 if self.image:
 enhancer = ImageEnhance.Contrast(self.image)
 self.image = enhancer.enhance(factor)
 print(f'已调整对比度: {factor}倍')
 
 def convert_to_gray(self):
 """转换为灰度图"""
 if self.image:
 self.image = self.image.convert('L')
 print('已转换为灰度图')
 
 def save_image(self, file_path):
 """保存图像"""
 if self.image:
 self.image.save(file_path)
 print(f'已保存图像到: {file_path}')
 
 def show_image(self):
 """显示图像"""
 if self.image:
 self.image.show()
 print('已显示图像')

# 使用图像编辑器类的示例
print("\n使用简单图像编辑器类进行图像处理...")
editor = SimpleImageEditor()

# 打开图像
editor.open_image('test_image.png')

# 调整大小
editor.resize_image(500, 375)

# 调整亮度和对比度
editor.adjust_brightness(1.2)
editor.adjust_contrast(1.1)

# 保存处理后的图像
editor.save_image('edited_with_editor.png')

print("\n===== 图像处理基础示例完成 =====")
print("请查看生成的图像文件以了解各种处理效果。")
print("下节课我们将学习功能更强大的OpenCV库！")
