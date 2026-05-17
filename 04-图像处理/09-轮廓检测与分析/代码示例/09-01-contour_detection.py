#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
轮廓检测与分析 - 图像处理项目示例
展示轮廓检测与分析的核心功能和应用

功能特性：
- 轮廓检测与分析的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-

import os
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


def create_test_image():
 """创建测试图像"""
 # 创建空白图像
 img = np.zeros((500, 500, 3), dtype=np.uint8)
 
 # 绘制一些基本形状用于测试
 cv2.rectangle(img, (100, 100), (200, 200), (255, 0, 0), -1)  # 蓝色矩形
 cv2.circle(img, (350, 150), 50, (0, 255, 0), -1)  # 绿色圆形
 cv2.ellipse(img, (250, 350), (100, 50), 0, 0, 360, (0, 0, 255), -1)  # 红色椭圆
 
 # 绘制一些重叠的形状
 cv2.rectangle(img, (350, 300), (450, 400), (255, 255, 0), -1)  # 青色矩形
 cv2.circle(img, (400, 350), 30, (255, 0, 255), -1)  # 洋红色圆形
 
 return img


def create_watershed_test_image():
 """创建用于分水岭算法测试的图像"""
 # 创建空白图像
 img = np.zeros((500, 500, 3), dtype=np.uint8)
 
 # 创建一些圆形区域，模拟硬币
 coins = [
 (100, 100, 30),
 (200, 120, 40),
 (150, 200, 35),
 (300, 150, 50),
 (250, 250, 45),
 (350, 220, 30),
 (400, 300, 40),
 (100, 350, 35),
 (200, 400, 45),
 (300, 380, 30),
 ]
 
 # 绘制硬币
 for x, y, r in coins:
 cv2.circle(img, (x, y), r, (255, 255, 255), -1)
 
 # 添加一些噪声
 noise = np.random.randint(0, 255, (500, 500, 3), dtype=np.uint8)
 noise = cv2.GaussianBlur(noise, (5, 5), 0)
 img = cv2.addWeighted(img, 0.9, noise, 0.1, 0)
 
 return img


def create_grabcut_test_image():
 """创建用于GrabCut算法测试的图像"""
 # 创建一个简单的风景图像
 img = np.ones((500, 500, 3), dtype=np.uint8) * 240  # 浅蓝色背景
 
 # 绘制天空
 cv2.rectangle(img, (0, 0), (500, 200), (135, 206, 235), -1)  # 天空蓝
 
 # 绘制太阳
 cv2.circle(img, (400, 100), 50, (255, 255, 0), -1)  # 黄色太阳
 
 # 绘制草地
 cv2.rectangle(img, (0, 200), (500, 500), (0, 128, 0), -1)  # 绿色草地
 
 # 绘制一棵树
 cv2.rectangle(img, (150, 250), (180, 400), (139, 69, 19), -1)  # 树干
 cv2.ellipse(img, (165, 250), (100, 120), 0, 0, 360, (0, 100, 0), -1)  # 树叶
 
 # 绘制一朵花
 cv2.circle(img, (280, 380), 10, (139, 0, 0), -1)  # 花茎
 cv2.circle(img, (280, 370), 20, (255, 0, 0), -1)  # 红花
 
 # 绘制一个房子
 cv2.rectangle(img, (350, 320), (450, 400), (255, 165, 0), -1)  # 房子主体
 cv2.polylines(img, [np.array([[350, 320], [400, 280], [450, 320]], np.int32)], True, (255, 0, 0), -1)  # 屋顶
 cv2.rectangle(img, (380, 360), (420, 400), (0, 0, 0), -1)  # 门
 cv2.rectangle(img, (370, 340), (390, 360), (0, 0, 0), -1)  # 窗户
 
 return img


def demo_contour_detection():
 """演示轮廓检测"""
 print("演示轮廓检测...")
 
 # 创建测试图像
 img = create_test_image()
 
 # 转换为灰度图
 gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
 
 # 二值化图像
 ret, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
 
 # 查找轮廓 - 不同的检索模式
 modes = [
 (cv2.RETR_EXTERNAL, "只检索最外层轮廓"),
 (cv2.RETR_LIST, "检索所有轮廓，不建立层次关系"),
 (cv2.RETR_CCOMP, "检索所有轮廓，建立两个层次"),
 (cv2.RETR_TREE, "检索所有轮廓，建立完整的层次结构")
 ]
 
 plt.figure(figsize=(15, 10))
 plt.subplot(231), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), plt.title('原始图像'), plt.axis('off')
 plt.subplot(232), plt.imshow(thresh, cmap='gray'), plt.title('二值化图像'), plt.axis('off')
 
 for i, (mode, title) in enumerate(modes):
 # 查找轮廓
 contours, hierarchy = cv2.findContours(thresh, mode, cv2.CHAIN_APPROX_SIMPLE)
 
 # 绘制轮廓
 contour_img = img.copy()
 cv2.drawContours(contour_img, contours, -1, (0, 255, 0), 3)
 
 # 显示结果
 plt.subplot(233 + i), plt.imshow(cv2.cvtColor(contour_img, cv2.COLOR_BGR2RGB))
 plt.title(f'{title}\n(共{len(contours)}个轮廓)'), plt.axis('off')
 
 plt.tight_layout()
 plt.savefig('contour_detection_demo.png')
 plt.show()


def demo_contour_features():
 """演示轮廓的各种特征"""
 print("演示轮廓的各种特征...")
 
 # 创建测试图像
 img = create_test_image()
 
 # 转换为灰度图
 gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
 
 # 二值化图像
 ret, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
 
 # 查找轮廓
 contours, hierarchy = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
 
 # 创建显示结果的图像
 features_img = img.copy()
 
 # 遍历所有轮廓
 for i, contour in enumerate(contours):
 # 计算轮廓的面积
 area = cv2.contourArea(contour)
 
 # 计算轮廓的周长
 perimeter = cv2.arcLength(contour, True)
 
 # 计算边界矩形
 x, y, w, h = cv2.boundingRect(contour)
 cv2.rectangle(features_img, (x, y), (x + w, y + h), (255, 0, 0), 2)
 
 # 计算最小外接矩形
 min_rect = cv2.minAreaRect(contour)
 box = cv2.boxPoints(min_rect)
 box = np.int0(box)
 cv2.drawContours(features_img, [box], 0, (0, 0, 255), 2)
 
 # 计算最小外接圆
 (x_circle, y_circle), radius = cv2.minEnclosingCircle(contour)
 center = (int(x_circle), int(y_circle))
 radius = int(radius)
 cv2.circle(features_img, center, radius, (255, 255, 0), 2)
 
 # 在轮廓中心显示面积和周长
 M = cv2.moments(contour)
 if M['m00'] != 0:
 cx = int(M['m10'] / M['m00'])
 cy = int(M['m01'] / M['m00'])
 cv2.putText(features_img, f'面积:{int(area)}', (cx - 50, cy - 10), 
 cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
 cv2.putText(features_img, f'周长:{int(perimeter)}', (cx - 50, cy + 15), 
 cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
 
 # 计算轮廓的近似
 epsilon = 0.03 * cv2.arcLength(contour, True)
 approx = cv2.approxPolyDP(contour, epsilon, True)
 
 # 绘制近似后的轮廓
 cv2.drawContours(features_img, [approx], -1, (0, 255, 255), 2)
 
 # 显示结果
 plt.figure(figsize=(10, 5))
 plt.subplot(121), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), plt.title('原始图像'), plt.axis('off')
 plt.subplot(122), plt.imshow(cv2.cvtColor(features_img, cv2.COLOR_BGR2RGB)), plt.title('轮廓特征'), plt.axis('off')
 plt.tight_layout()
 plt.savefig('contour_features_demo.png')
 plt.show()


def demo_watershed_segmentation():
 """演示分水岭算法分割"""
 print("演示分水岭算法分割...")
 
 # 创建测试图像
 img = create_watershed_test_image()
 
 # 转换为灰度图
 gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
 
 # 阈值分割，获取二值图像
 ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
 
 # 去除噪声
 kernel = np.ones((3, 3), np.uint8)
 opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
 
 # 确定背景区域
sure_bg = cv2.dilate(opening, kernel, iterations=3)
 
 # 寻找前景区域
dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
 ret, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)
 
 # 找到未知区域
sure_fg = np.uint8(sure_fg)
 unknown = cv2.subtract(sure_bg, sure_fg)
 
 # 标记标签
 ret, markers = cv2.connectedComponents(sure_fg)
 
 # 为所有标记加1，使得背景不是0而是1
 markers = markers + 1
 
 # 让未知区域为0
 markers[unknown == 255] = 0
 
 # 应用分水岭算法
 watershed_img = img.copy()
 markers = cv2.watershed(watershed_img, markers)
 watershed_img[markers == -1] = [255, 0, 0]  # 将边界标记为红色
 
 # 显示结果
 plt.figure(figsize=(15, 10))
 plt.subplot(231), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), plt.title('原始图像'), plt.axis('off')
 plt.subplot(232), plt.imshow(thresh, cmap='gray'), plt.title('二值化图像'), plt.axis('off')
 plt.subplot(233), plt.imshow(opening, cmap='gray'), plt.title('开运算去除噪声'), plt.axis('off')
 plt.subplot(234), plt.imshow(sure_bg, cmap='gray'), plt.title('确定的背景'), plt.axis('off')
 plt.subplot(235), plt.imshow(sure_fg, cmap='gray'), plt.title('确定的前景'), plt.axis('off')
 plt.subplot(236), plt.imshow(cv2.cvtColor(watershed_img, cv2.COLOR_BGR2RGB)), plt.title('分水岭分割结果'), plt.axis('off')
 plt.tight_layout()
 plt.savefig('watershed_segmentation_demo.png')
 plt.show()


def demo_grabcut_segmentation():
 """演示GrabCut算法分割"""
 print("演示GrabCut算法分割...")
 
 # 创建测试图像
 img = create_grabcut_test_image()
 
 # 定义一个矩形区域（包含树）
 rect = (100, 200, 150, 200)  # (x, y, width, height)
 
 # 创建一个与图像同大小的mask
 mask = np.zeros(img.shape[:2], np.uint8)
 
 # 定义背景和前景的模型
bgdModel = np.zeros((1, 65), np.float64)
 fgdModel = np.zeros((1, 65), np.float64)
 
 # 应用GrabCut算法
 cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)
 
 # 创建一个新的mask，将确定的前景和可能的前景设为1，其他设为0
 new_mask = np.where((mask == 2) | (mask == 0), 0, 1).astype('uint8')
 
 # 应用mask到原图
 grabcut_img = img * new_mask[:, :, np.newaxis]
 
 # 绘制矩形框
 rect_img = img.copy()
 cv2.rectangle(rect_img, (rect[0], rect[1]), (rect[0] + rect[2], rect[1] + rect[3]), (0, 255, 0), 2)
 
 # 显示结果
 plt.figure(figsize=(15, 5))
 plt.subplot(131), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), plt.title('原始图像'), plt.axis('off')
 plt.subplot(132), plt.imshow(cv2.cvtColor(rect_img, cv2.COLOR_BGR2RGB)), plt.title('标记矩形区域'), plt.axis('off')
 plt.subplot(133), plt.imshow(cv2.cvtColor(grabcut_img, cv2.COLOR_BGR2RGB)), plt.title('GrabCut分割结果'), plt.axis('off')
 plt.tight_layout()
 plt.savefig('grabcut_segmentation_demo.png')
 plt.show()


def demo_meanshift_segmentation():
 """演示均值漂移算法分割"""
 print("演示均值漂移算法分割...")
 
 # 创建测试图像
 img = create_grabcut_test_image()
 
 # 应用不同参数的均值漂移滤波
 sp_values = [10, 20, 30]
 sr_values = [40, 60, 80]
 
 plt.figure(figsize=(15, 10))
 plt.subplot(221), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), plt.title('原始图像'), plt.axis('off')
 
 for i, (sp, sr) in enumerate(zip(sp_values, sr_values)):
 # 应用均值漂移滤波
 meanshift_img = cv2.pyrMeanShiftFiltering(img, sp, sr)
 
 # 显示结果
 plt.subplot(222 + i), plt.imshow(cv2.cvtColor(meanshift_img, cv2.COLOR_BGR2RGB))
 plt.title(f'均值漂移分割 (sp={sp}, sr={sr})'), plt.axis('off')
 
 plt.tight_layout()
 plt.savefig('meanshift_segmentation_demo.png')
 plt.show()


class ContourSegmentationSystem:
 """轮廓处理与图像分割系统"""
 def __init__(self):
 self.original_image = None
 self.processed_image = None
 self.contours = []
 self.hierarchy = None
 self.mask = None
 
 def load_image(self, image_path):
 """加载图像"""
 if not os.path.exists(image_path):
 raise FileNotFoundError(f"图像文件不存在: {image_path}")
 
 self.original_image = cv2.imread(image_path)
 if self.original_image is None:
 raise ValueError(f"无法读取图像: {image_path}")
 
 self.processed_image = self.original_image.copy()
 return self.original_image
 
 def preprocess_image(self, blur_kernel=(5, 5), threshold_value=127):
 """预处理图像：高斯模糊和阈值分割"""
 if self.original_image is None:
 raise ValueError("请先加载图像")
 
 # 转换为灰度图
 gray = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2GRAY)
 
 # 高斯模糊去除噪声
 blurred = cv2.GaussianBlur(gray, blur_kernel, 0)
 
 # 阈值分割
 ret, thresh = cv2.threshold(blurred, threshold_value, 255, cv2.THRESH_BINARY)
 
 return thresh
 
 def find_contours(self, retrieval_mode=cv2.RETR_EXTERNAL, 
 approximation_method=cv2.CHAIN_APPROX_SIMPLE, 
 preprocess=True, blur_kernel=(5, 5), threshold_value=127):
 """检测图像中的轮廓"""
 if preprocess:
 thresh = self.preprocess_image(blur_kernel, threshold_value)
 else:
 if len(self.original_image.shape) == 3:
 gray = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2GRAY)
 ret, thresh = cv2.threshold(gray, threshold_value, 255, cv2.THRESH_BINARY)
 else:
 thresh = self.original_image.copy()
 
 # 查找轮廓
 self.contours, self.hierarchy = cv2.findContours(thresh, retrieval_mode, approximation_method)
 
 return self.contours, self.hierarchy
 
 def draw_contours(self, contour_index=-1, color=(0, 255, 0), thickness=2):
 """绘制轮廓"""
 if self.original_image is None:
 raise ValueError("请先加载图像")
 
 if not self.contours:
 raise ValueError("请先检测轮廓")
 
 self.processed_image = self.original_image.copy()
 cv2.drawContours(self.processed_image, self.contours, contour_index, color, thickness)
 
 return self.processed_image
 
 def analyze_contours(self):
 """分析轮廓的属性"""
 if not self.contours:
 raise ValueError("请先检测轮廓")
 
 contour_info = []
 
 for i, contour in enumerate(self.contours):
 # 计算轮廓属性
 area = cv2.contourArea(contour)
 perimeter = cv2.arcLength(contour, True)
 
 # 计算边界矩形
 x, y, w, h = cv2.boundingRect(contour)
 
 # 计算圆形度（圆形的圆形度接近1）
 circularity = 4 * np.pi * area / (perimeter * perimeter) if perimeter > 0 else 0
 
 # 计算宽高比
 aspect_ratio = float(w) / h if h > 0 else 0
 
 # 计算轮廓的凸包
 hull = cv2.convexHull(contour)
 hull_area = cv2.contourArea(hull)
 
 # 计算凸度（凸包面积与轮廓面积的比值）
 solidity = float(area) / hull_area if hull_area > 0 else 0
 
 # 保存轮廓信息
 contour_info.append({
 'index': i,
 'area': area,
 'perimeter': perimeter,
 'bounding_rect': (x, y, w, h),
 'circularity': circularity,
 'aspect_ratio': aspect_ratio,
 'solidity': solidity
 })
 
 return contour_info
 
 def segment_by_contour(self, contour_index=None):
 """根据轮廓分割图像"""
 if self.original_image is None:
 raise ValueError("请先加载图像")
 
 if not self.contours:
 raise ValueError("请先检测轮廓")
 
 # 创建一个空白的mask
 self.mask = np.zeros_like(self.original_image)
 
 if contour_index is None:
 # 分割所有轮廓
 cv2.drawContours(self.mask, self.contours, -1, (255, 255, 255), -1)
 else:
 # 分割指定的轮廓
 cv2.drawContours(self.mask, self.contours, contour_index, (255, 255, 255), -1)
 
 # 应用mask到原图
 self.processed_image = cv2.bitwise_and(self.original_image, self.mask)
 
 return self.processed_image
 
 def watershed_segmentation(self):
 """使用分水岭算法分割图像"""
 if self.original_image is None:
 raise ValueError("请先加载图像")
 
 # 转换为灰度图
 gray = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2GRAY)
 
 # 阈值分割，获取二值图像
 ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
 
 # 去除噪声
 kernel = np.ones((3, 3), np.uint8)
 opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
 
 # 确定背景区域
sure_bg = cv2.dilate(opening, kernel, iterations=3)
 
 # 寻找前景区域
dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
 ret, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)
 
 # 找到未知区域
sure_fg = np.uint8(sure_fg)
 unknown = cv2.subtract(sure_bg, sure_fg)
 
 # 标记标签
 ret, markers = cv2.connectedComponents(sure_fg)
 
 # 为所有标记加1，使得背景不是0而是1
 markers = markers + 1
 
 # 让未知区域为0
 markers[unknown == 255] = 0
 
 # 应用分水岭算法
 self.processed_image = self.original_image.copy()
 markers = cv2.watershed(self.processed_image, markers)
 self.processed_image[markers == -1] = [255, 0, 0]  # 将边界标记为红色
 
 return self.processed_image
 
 def grabcut_segmentation(self, rect):
 """使用GrabCut算法分割图像"""
 if self.original_image is None:
 raise ValueError("请先加载图像")
 
 self.processed_image = self.original_image.copy()
 
 # 创建一个与图像同大小的mask
 mask = np.zeros(self.processed_image.shape[:2], np.uint8)
 
 # 定义背景和前景的模型
 bgdModel = np.zeros((1, 65), np.float64)
 fgdModel = np.zeros((1, 65), np.float64)
 
 # 应用GrabCut算法
 cv2.grabCut(self.processed_image, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)
 
 # 创建一个新的mask，将确定的前景和可能的前景设为1，其他设为0
 new_mask = np.where((mask == 2) | (mask == 0), 0, 1).astype('uint8')
 
 # 应用mask到原图
 self.processed_image = self.processed_image * new_mask[:, :, np.newaxis]
 
 return self.processed_image
 
 def meanshift_segmentation(self, sp=10, sr=40):
 """使用均值漂移算法分割图像"""
 if self.original_image is None:
 raise ValueError("请先加载图像")
 
 # 应用均值漂移滤波
 self.processed_image = cv2.pyrMeanShiftFiltering(self.original_image, sp, sr)
 
 return self.processed_image
 
 def get_segmented_objects(self):
 """获取分割后的各个对象"""
 if self.mask is None:
 raise ValueError("请先进行图像分割")
 
 # 将mask转换为灰度图
 gray_mask = cv2.cvtColor(self.mask, cv2.COLOR_BGR2GRAY)
 
 # 查找mask中的轮廓
 object_contours, _ = cv2.findContours(gray_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
 
 objects = []
 
 for contour in object_contours:
 # 计算轮廓的边界矩形
 x, y, w, h = cv2.boundingRect(contour)
 
 # 提取对象
 object_roi = self.original_image[y:y+h, x:x+w]
 objects.append(object_roi)
 
 return objects
 
 def show_images(self, original=True, processed=True, titles=None):
 """显示原始图像和处理后的图像"""
 images_to_show = []
 show_titles = []
 
 if original and self.original_image is not None:
 images_to_show.append(cv2.cvtColor(self.original_image, cv2.COLOR_BGR2RGB))
 show_titles.append('原始图像')
 
 if processed and self.processed_image is not None:
 images_to_show.append(cv2.cvtColor(self.processed_image, cv2.COLOR_BGR2RGB))
 show_titles.append('处理后图像')
 
 if titles:
 show_titles = titles[:len(images_to_show)] + show_titles[len(titles):]
 
 plt.figure(figsize=(10, 5 * len(images_to_show)))
 
 for i, (img, title) in enumerate(zip(images_to_show, show_titles)):
 plt.subplot(len(images_to_show), 1, i+1)
 plt.imshow(img)
 plt.title(title)
 plt.axis('off')
 
 plt.tight_layout()
 plt.show()
 
 def save_result(self, output_path):
 """保存处理结果"""
 if self.processed_image is None:
 raise ValueError("没有可保存的处理结果")
 
 # 确保输出目录存在
 output_dir = os.path.dirname(output_path)
 if output_dir and not os.path.exists(output_dir):
 os.makedirs(output_dir)
 
 # 保存图像
 cv2.imwrite(output_path, self.processed_image)
 print(f"处理结果已保存至: {output_path}")


def demo_contour_segmentation_system():
 """演示ContourSegmentationSystem类的使用"""
 print("演示ContourSegmentationSystem类...")
 
 # 创建测试图像
 test_image = create_test_image()
 cv2.imwrite('test_image_temp.jpg', test_image)
 
 try:
 # 创建轮廓分割系统实例
 cs_system = ContourSegmentationSystem()
 
 # 加载图像
 cs_system.load_image('test_image_temp.jpg')
 print("图像加载成功")
 
 # 检测轮廓
 cs_system.find_contours()
 print(f"轮廓检测完成，共找到{len(cs_system.contours)}个轮廓")
 
 # 分析轮廓
 contour_info = cs_system.analyze_contours()
 print(f"轮廓分析完成")
 for i, info in enumerate(contour_info[:3]):  # 只打印前3个轮廓的信息
 print(f"轮廓 {i+1}: 面积={info['area']:.2f}, 周长={info['perimeter']:.2f}, 圆形度={info['circularity']:.2f}")
 
 # 绘制轮廓
 cs_system.draw_contours()
 print("轮廓绘制完成")
 
 # 显示结果
 cs_system.show_images(titles=['原始图像', '轮廓绘制结果'])
 
 # 基于轮廓进行分割
 cs_system.segment_by_contour()
 print("基于轮廓的分割完成")
 cs_system.show_images(original=False, titles=['基于轮廓的分割结果'])
 
 # 使用分水岭算法分割
 cs_system.watershed_segmentation()
 print("分水岭算法分割完成")
 cs_system.show_images(original=False, titles=['分水岭算法分割结果'])
 
 # 保存结果
 cs_system.save_result('segmentation_result.jpg')
 print("处理结果保存完成")
 
 except Exception as e:
 print(f"发生错误: {e}")
 finally:
 # 清理临时文件
 if os.path.exists('test_image_temp.jpg'):
 os.remove('test_image_temp.jpg')


def main():
 """主函数"""
 print("OpenCV轮廓处理与图像分割示例")
 print("=" * 50)
 
 # 演示轮廓检测
 demo_contour_detection()
 
 # 演示轮廓的各种特征
 demo_contour_features()
 
 # 演示分水岭算法分割
 demo_watershed_segmentation()
 
 # 演示GrabCut算法分割
 demo_grabcut_segmentation()
 
 # 演示均值漂移算法分割
 demo_meanshift_segmentation()
 
 # 演示ContourSegmentationSystem类的使用
 demo_contour_segmentation_system()
 
 print("=" * 50)
 print("所有示例演示完成！")


if __name__ == "__main__":
 main()
