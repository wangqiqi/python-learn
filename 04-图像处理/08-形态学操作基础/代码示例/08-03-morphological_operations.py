#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
图像处理示例 - 图像处理项目示例
展示图像处理示例的核心功能和应用

功能特性：
- 图像处理示例的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
形态学操作示例 - 图像分割与形态学操作项目示例
展示形态学操作的基本运算和高级应用

功能特性：
- 腐蚀和膨胀操作
- 开闭运算应用
- 形态学梯度计算
- 击中击不中变换
- 形态学重建
- 骨架提取

作者：图像处理魔法学院

from skimage import morphology
from scipy import ndimage
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class MorphologicalProcessor:
 """形态学处理器"""

 def __init__(self):
 self.original_image = None
 self.processed_image = None

 # 默认结构元素
 self.kernel_size = 3
 self.kernel_shape = 'rectangle'  # rectangle, ellipse, cross

 # 形态学操作结果
 self.morph_results = {}

 def load_image(self, image_path):
 """加载图像"""
 if isinstance(image_path, str):
 self.original_image = cv2.imread(image_path)
 if self.original_image is None:
 raise ValueError(f"无法读取图像: {image_path}")
 self.original_image = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2RGB)
 else:
 self.original_image = image_path

 # 转换为灰度图用于形态学操作
 self.gray_image = cv2.cvtColor(self.original_image, cv2.COLOR_RGB2GRAY)
 return self.original_image

 def create_kernel(self, size=None, shape=None):
 """创建结构元素"""
 if size is None:
 size = self.kernel_size
 if shape is None:
 shape = self.kernel_shape

 if shape == 'rectangle':
 kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (size, size))
 elif shape == 'ellipse':
 kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (size, size))
 elif shape == 'cross':
 kernel = cv2.getStructuringElement(cv2.MORPH_CROSS, (size, size))
 else:
 kernel = np.ones((size, size), np.uint8)

 return kernel

 def erode(self, image=None, kernel_size=None, iterations=1):
 """腐蚀操作"""
 if image is None:
 image = self.gray_image

 kernel = self.create_kernel(kernel_size)
 eroded = cv2.erode(image, kernel, iterations=iterations)

 self.morph_results['erode'] = eroded
 return eroded

 def dilate(self, image=None, kernel_size=None, iterations=1):
 """膨胀操作"""
 if image is None:
 image = self.gray_image

 kernel = self.create_kernel(kernel_size)
 dilated = cv2.dilate(image, kernel, iterations=iterations)

 self.morph_results['dilate'] = dilated
 return dilated

 def opening(self, image=None, kernel_size=None, iterations=1):
 """开运算"""
 if image is None:
 image = self.gray_image

 kernel = self.create_kernel(kernel_size)
 opened = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel, iterations=iterations)

 self.morph_results['opening'] = opened
 return opened

 def closing(self, image=None, kernel_size=None, iterations=1):
 """闭运算"""
 if image is None:
 image = self.gray_image

 kernel = self.create_kernel(kernel_size)
 closed = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel, iterations=iterations)

 self.morph_results['closing'] = closed
 return closed

 def morphological_gradient(self, image=None, kernel_size=None):
 """形态学梯度"""
 if image is None:
 image = self.gray_image

 kernel = self.create_kernel(kernel_size)
 gradient = cv2.morphologyEx(image, cv2.MORPH_GRADIENT, kernel)

 self.morph_results['gradient'] = gradient
 return gradient

 def top_hat(self, image=None, kernel_size=None):
 """顶帽变换"""
 if image is None:
 image = self.gray_image

 kernel = self.create_kernel(kernel_size)
 tophat = cv2.morphologyEx(image, cv2.MORPH_TOPHAT, kernel)

 self.morph_results['tophat'] = tophat
 return tophat

 def black_hat(self, image=None, kernel_size=None):
 """黑帽变换"""
 if image is None:
 image = self.gray_image

 kernel = self.create_kernel(kernel_size)
 blackhat = cv2.morphologyEx(image, cv2.MORPH_BLACKHAT, kernel)

 self.morph_results['blackhat'] = blackhat
 return blackhat

 def hit_or_miss(self, image=None, kernel=None):
 """击中击不中变换"""
 if image is None:
 image = self.gray_image

 if kernel is None:
 # 创建一个简单的L形内核
 kernel = np.array([[0, 1, 0],
 [0, 1, 0],
 [0, 0, 1]], dtype=np.uint8)

 # 转换为二值图像
 _, binary = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)

 # 应用击中击不中变换
 hitmiss = cv2.morphologyEx(binary, cv2.MORPH_HITMISS, kernel)

 self.morph_results['hitmiss'] = hitmiss
 return hitmiss

 def skeletonize(self, image=None):
 """骨架提取"""
 if image is None:
 image = self.gray_image

 # 转换为二值图像
 _, binary = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)

 # 使用scikit-image的骨架提取
 skeleton = morphology.skeletonize(binary > 127)

 # 转换回uint8
 skeleton = (skeleton * 255).astype(np.uint8)

 self.morph_results['skeleton'] = skeleton
 return skeleton

 def morphological_reconstruction(self, marker, mask, method='dilation'):
 """形态学重建"""
 if method == 'dilation':
 reconstructed = morphology.reconstruction(marker, mask, method='dilation')
 else:
 reconstructed = morphology.reconstruction(marker, mask, method='erosion')

 reconstructed = (reconstructed * 255).astype(np.uint8)
 return reconstructed

 def apply_all_operations(self, image=None):
 """应用所有形态学操作"""
 if image is None:
 image = self.gray_image

 print("应用所有形态学操作...")

 operations = {
 '原始图像': image,
 '腐蚀': self.erode(image),
 '膨胀': self.dilate(image),
 '开运算': self.opening(image),
 '闭运算': self.closing(image),
 '形态学梯度': self.morphological_gradient(image),
 '顶帽变换': self.top_hat(image),
 '黑帽变换': self.black_hat(image),
 '骨架提取': self.skeletonize(image)
 }

 self.morph_results.update(operations)
 return operations

 def visualize_operations(self, figsize=(16, 12)):
 """可视化形态学操作结果"""
 if not self.morph_results:
 self.apply_all_operations()

 plt.figure(figsize=figsize)

 operations = list(self.morph_results.keys())
 n_ops = len(operations)

 cols = 4
 rows = (n_ops + cols - 1) // cols

 for i, (name, result) in enumerate(self.morph_results.items()):
 plt.subplot(rows, cols, i+1)
 plt.imshow(result, cmap='gray')
 plt.title(name)
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 def compare_kernel_shapes(self, operation='erode', figsize=(15, 5)):
 """比较不同内核形状的效果"""
 shapes = ['rectangle', 'ellipse', 'cross']

 plt.figure(figsize=figsize)

 for i, shape in enumerate(shapes):
 # 设置内核形状
 self.kernel_shape = shape

 # 应用操作
 if operation == 'erode':
 result = self.erode()
 elif operation == 'dilate':
 result = self.dilate()
 elif operation == 'opening':
 result = self.opening()
 elif operation == 'closing':
 result = self.closing()
 else:
 result = self.gray_image

 plt.subplot(1, 3, i+1)
 plt.imshow(result, cmap='gray')
 plt.title(f'{shape.capitalize()} Kernel\n({operation})')
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 def demonstrate_noise_removal(self):
 """演示噪声去除"""
 # 创建带噪声的图像
 clean_image = self.gray_image

 # 添加椒盐噪声
 salt_pepper = clean_image.copy()
 noise_mask = np.random.random(clean_image.shape) < 0.05
 salt_pepper[noise_mask] = 255
 noise_mask = np.random.random(clean_image.shape) < 0.05
 salt_pepper[noise_mask] = 0

 # 应用形态学操作去除噪声
 opened = self.opening(salt_pepper)
 closed = self.closing(opened)

 plt.figure(figsize=(15, 5))

 plt.subplot(1, 4, 1)
 plt.imshow(clean_image, cmap='gray')
 plt.title('原始图像')
 plt.axis('off')

 plt.subplot(1, 4, 2)
 plt.imshow(salt_pepper, cmap='gray')
 plt.title('添加噪声')
 plt.axis('off')

 plt.subplot(1, 4, 3)
 plt.imshow(opened, cmap='gray')
 plt.title('开运算去噪')
 plt.axis('off')

 plt.subplot(1, 4, 4)
 plt.imshow(closed, cmap='gray')
 plt.title('闭运算优化')
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 def demonstrate_boundary_extraction(self):
 """演示边界提取"""
 # 使用形态学梯度提取边界
 gradient = self.morphological_gradient()

 # 二值化
 _, binary = cv2.threshold(self.gray_image, 127, 255, cv2.THRESH_BINARY)

 # 腐蚀后做差获取边界
 kernel = self.create_kernel(3)
 eroded = cv2.erode(binary, kernel)
 boundary = binary - eroded

 plt.figure(figsize=(12, 4))

 plt.subplot(1, 3, 1)
 plt.imshow(self.gray_image, cmap='gray')
 plt.title('原始图像')
 plt.axis('off')

 plt.subplot(1, 3, 2)
 plt.imshow(gradient, cmap='gray')
 plt.title('形态学梯度')
 plt.axis('off')

 plt.subplot(1, 3, 3)
 plt.imshow(boundary, cmap='gray')
 plt.title('边界提取')
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 def create_test_image(self):
 """创建测试图像"""
 # 创建一个包含各种形状的测试图像
 img = np.ones((300, 400), dtype=np.uint8) * 200

 # 添加矩形
 cv2.rectangle(img, (50, 50), (150, 120), 100, -1)
 cv2.rectangle(img, (250, 60), (350, 130), 80, -1)

 # 添加圆形
 cv2.circle(img, (100, 220), 40, 120, -1)
 cv2.circle(img, (280, 240), 35, 90, -1)

 # 添加一些小的噪声点
 for _ in range(20):
 x, y = np.random.randint(0, 400, 2)
 cv2.circle(img, (x, y), 1, 50, -1)

 # 添加一些空洞
 cv2.circle(img, (120, 100), 15, 200, -1)
 cv2.rectangle(img, (270, 90), (310, 110), 220, -1)

 return img

 def demo_morphological_operations(self):
 """演示形态学操作"""
 print("演示形态学操作功能...")

 # 创建测试图像
 test_img = self.create_test_image()
 cv2.imwrite('morphology_test.jpg', test_img)

 # 加载图像
 self.load_image('morphology_test.jpg')

 # 应用所有操作
 self.apply_all_operations()

 # 可视化结果
 self.visualize_operations()

 # 清理临时文件
 if os.path.exists('morphology_test.jpg'):
 os.remove('morphology_test.jpg')

 def demo_kernel_comparison(self):
 """演示内核形状比较"""
 print("演示不同内核形状的效果...")

 test_img = self.create_test_image()
 self.gray_image = test_img

 # 比较不同操作的内核效果
 operations = ['erode', 'dilate', 'opening']

 for op in operations:
 print(f"比较 {op} 操作的不同内核形状:")
 self.compare_kernel_shapes(op)

 def demo_practical_applications(self):
 """演示实际应用"""
 print("演示形态学操作的实际应用...")

 test_img = self.create_test_image()
 self.gray_image = test_img

 # 噪声去除演示
 self.demonstrate_noise_removal()

 # 边界提取演示
 self.demonstrate_boundary_extraction()


def main():
 """主函数"""
 print("  形态学操作示例 - 图像分割与形态学操作项目示例")
 print("=" * 50)
 print("展示形态学操作的基本运算和高级应用")
 print("=" * 50)

 import argparse
 parser = argparse.ArgumentParser(description='形态学操作示例')
 parser.add_argument('--image', help='输入图像路径')
 parser.add_argument('--demo', choices=['operations', 'kernels', 'applications'],
 help='运行演示模式')

 args = parser.parse_args()

 processor = MorphologicalProcessor()

 try:
 if args.image:
 # 处理指定图像
 processor.load_image(args.image)
 processor.apply_all_operations()
 processor.visualize_operations()

 elif args.demo == 'kernels':
 # 内核比较演示
 processor.demo_kernel_comparison()

 elif args.demo == 'applications':
 # 实际应用演示
 processor.demo_practical_applications()

 else:
 # 默认演示
 print("运行形态学操作演示...")
 processor.demo_morphological_operations()

 except Exception as e:
 print(f"程序运行出错: {e}")

 print("\n使用方法:")
 print("1. 操作演示: python 08-03-morphological_operations.py --demo operations")
 print("2. 内核比较: python 08-03-morphological_operations.py --demo kernels")
 print("3. 应用演示: python 08-03-morphological_operations.py --demo applications")
 print("4. 处理图像: python 08-03-morphological_operations.py --image image.jpg")


if __name__ == "__main__":
 main()
