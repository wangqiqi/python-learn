#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
形状识别系统 - 图像处理项目示例
展示形状识别系统的核心功能和应用

功能特性：
- 形状识别系统的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
形状识别魔法系统 - 轮廓处理与图像分割项目示例
使用轮廓分析和形状特征识别技术，创建一个智能的形状识别和分类系统

功能特性：
- 多种形状识别（圆形、三角形、矩形、多边形等）
- 形状特征提取和分析
- 相似度匹配和分类
- 实时形状检测
- 形状数据库管理
- 可视化识别结果

作者：图像处理魔法学院

from collections import defaultdict
import argparse
import json
import os
from sklearn.metrics.pairwise import cosine_similarity
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class ShapeRecognitionMagic:
 """形状识别魔法系统"""

 def __init__(self):
 self.original_image = None
 self.processed_image = None
 self.contours = []
 self.shapes = []

 # 形状识别参数
 self.min_area = 500
 self.approx_accuracy = 0.04
 self.shape_templates = self._load_shape_templates()

 # 形状颜色映射
 self.shape_colors = {
 'circle': (255, 0, 0), # 红色
 'triangle': (0, 255, 0), # 绿色
 'rectangle': (0, 0, 255),  # 蓝色
 'square': (255, 255, 0), # 青色
 'pentagon': (255, 0, 255), # 品红
 'hexagon': (0, 255, 255),  # 黄绿色
 'star': (128, 0, 128), # 紫色
 'unknown': (128, 128, 128) # 灰色
 }

 def _load_shape_templates(self):
 """加载形状模板"""
 templates = {
 'circle': {
 'vertices': 0,  # 圆形特殊处理
 'circularity_range': (0.7, 1.0),
 'aspect_ratio_range': (0.9, 1.1)
 },
 'triangle': {
 'vertices': 3,
 'circularity_range': (0.1, 0.6),
 'aspect_ratio_range': (0.5, 2.0)
 },
 'rectangle': {
 'vertices': 4,
 'circularity_range': (0.3, 0.8),
 'aspect_ratio_range': (1.5, 4.0)
 },
 'square': {
 'vertices': 4,
 'circularity_range': (0.7, 1.0),
 'aspect_ratio_range': (0.9, 1.1)
 },
 'pentagon': {
 'vertices': 5,
 'circularity_range': (0.4, 0.8),
 'aspect_ratio_range': (0.8, 1.5)
 },
 'hexagon': {
 'vertices': 6,
 'circularity_range': (0.5, 0.9),
 'aspect_ratio_range': (0.9, 1.2)
 },
 'star': {
 'vertices': 10,  # 星形有10个顶点
 'circularity_range': (0.1, 0.4),
 'aspect_ratio_range': (0.8, 1.2)
 }
 }
 return templates

 def load_image(self, image_path):
 """加载图像"""
 if not os.path.exists(image_path):
 raise FileNotFoundError(f"图像文件不存在: {image_path}")

 self.original_image = cv2.imread(image_path)
 if self.original_image is None:
 raise ValueError(f"无法读取图像: {image_path}")

 # 转换为RGB格式
 self.original_image = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2RGB)
 self.processed_image = self.original_image.copy()

 print(f"图像加载成功: {os.path.basename(image_path)}, 尺寸: {self.original_image.shape}")
 return self.original_image

 def preprocess_image(self):
 """预处理图像以便形状检测"""
 if self.original_image is None:
 raise ValueError("请先加载图像")

 # 转换为灰度图
 gray = cv2.cvtColor(self.original_image, cv2.COLOR_RGB2GRAY)

 # 高斯模糊去除噪声
 blurred = cv2.GaussianBlur(gray, (5, 5), 0)

 # 边缘检测
 edges = cv2.Canny(blurred, 50, 150)

 # 形态学操作优化
 kernel = np.ones((3, 3), np.uint8)
 dilated = cv2.dilate(edges, kernel, iterations=1)

 return dilated

 def detect_contours(self, preprocessed_image=None):
 """检测轮廓"""
 if preprocessed_image is None:
 preprocessed_image = self.preprocess_image()

 # 查找轮廓
 contours, _ = cv2.findContours(preprocessed_image, cv2.RETR_EXTERNAL,
 cv2.CHAIN_APPROX_SIMPLE)

 # 过滤小轮廓
 self.contours = [cnt for cnt in contours if cv2.contourArea(cnt) > self.min_area]

 print(f"检测到 {len(self.contours)} 个有效轮廓")
 return self.contours

 def recognize_shapes(self):
 """识别形状"""
 if not self.contours:
 self.detect_contours()

 self.shapes = []

 for i, contour in enumerate(self.contours):
 # 计算形状特征
 shape_info = self._analyze_shape(contour)
 shape_info['index'] = i
 shape_info['contour'] = contour

 # 识别形状类型
 shape_type = self._classify_shape(shape_info)
 shape_info['shape_type'] = shape_type

 self.shapes.append(shape_info)

 return self.shapes

 def _analyze_shape(self, contour):
 """分析单个形状的特征"""
 # 基本几何特征
 area = cv2.contourArea(contour)
 perimeter = cv2.arcLength(contour, True)

 # 边界矩形
 x, y, w, h = cv2.boundingRect(contour)
 aspect_ratio = float(w) / h if h > 0 else 0

 # 圆形度
 circularity = 4 * np.pi * area / (perimeter * perimeter) if perimeter > 0 else 0

 # 最小外接圆
 (center_x, center_y), radius = cv2.minEnclosingCircle(contour)
 min_circle_area = np.pi * radius * radius
 circle_fit = area / min_circle_area if min_circle_area > 0 else 0

 # 多边形近似
 epsilon = self.approx_accuracy * perimeter
 approx = cv2.approxPolyDP(contour, epsilon, True)
 vertices = len(approx)

 # 凸包
 hull = cv2.convexHull(contour)
 hull_area = cv2.contourArea(hull)
 solidity = float(area) / hull_area if hull_area > 0 else 0

 # 质心
 M = cv2.moments(contour)
 if M['m00'] != 0:
 cx = int(M['m10'] / M['m00'])
 cy = int(M['m01'] / M['m00'])
 else:
 cx, cy = 0, 0

 # Hu矩（形状描述符）
 hu_moments = cv2.HuMoments(M).flatten()

 return {
 'area': area,
 'perimeter': perimeter,
 'bounding_rect': (x, y, w, h),
 'aspect_ratio': aspect_ratio,
 'circularity': circularity,
 'circle_fit': circle_fit,
 'vertices': vertices,
 'solidity': solidity,
 'centroid': (cx, cy),
 'hu_moments': hu_moments,
 'approx_contour': approx
 }

 def _classify_shape(self, shape_info):
 """根据特征分类形状"""
 vertices = shape_info['vertices']
 circularity = shape_info['circularity']
 aspect_ratio = shape_info['aspect_ratio']
 circle_fit = shape_info['circle_fit']

 # 圆形检测（基于圆形度和最小外接圆拟合度）
 if circle_fit > 0.8 and circularity > 0.7:
 return 'circle'

 # 基于顶点数的多边形分类
 if 3 <= vertices <= 12:
 if vertices == 3:
 # 三角形：顶点数为3，且圆形度适中
 if 0.1 <= circularity <= 0.6:
 return 'triangle'
 elif vertices == 4:
 # 四边形：检查是正方形还是矩形
 if 0.9 <= aspect_ratio <= 1.1 and circularity > 0.7:
 return 'square'
 elif 1.2 <= aspect_ratio <= 4.0:
 return 'rectangle'
 elif vertices == 5:
 return 'pentagon'
 elif vertices == 6:
 return 'hexagon'
 elif vertices >= 8:
 # 可能是星形或其他复杂形状
 if circularity < 0.4:
 return 'star'

 # 如果无法精确分类，返回未知
 return 'unknown'

 def draw_recognition_results(self, show_details=True):
 """绘制识别结果"""
 if self.original_image is None:
 raise ValueError("请先加载图像")

 self.processed_image = self.original_image.copy()

 # 统计各形状数量
 shape_counts = defaultdict(int)

 for shape in self.shapes:
 shape_type = shape['shape_type']
 contour = shape['contour']
 centroid = shape['centroid']

 # 获取颜色
 color = self.shape_colors.get(shape_type, (128, 128, 128))

 # 绘制轮廓
 cv2.drawContours(self.processed_image, [contour], -1, color, 3)

 # 绘制质心
 cv2.circle(self.processed_image, centroid, 5, color, -1)

 # 显示形状标签
 label = f"{shape_type}"
 cv2.putText(self.processed_image, label, (centroid[0] - 30, centroid[1] - 15),
 cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

 # 显示详细信息
 if show_details:
 details = ".1f"
 cv2.putText(self.processed_image, details, (centroid[0] - 30, centroid[1] + 20),
 cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)

 shape_counts[shape_type] += 1

 # 显示统计信息
 y_offset = 30
 for shape_type, count in shape_counts.items():
 color = self.shape_colors.get(shape_type, (128, 128, 128))
 text = f"{shape_type}: {count}"
 cv2.putText(self.processed_image, text, (20, y_offset),
 cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
 y_offset += 35

 return self.processed_image

 def create_shape_database(self, output_file='shape_database.json'):
 """创建形状数据库"""
 if not self.shapes:
 self.recognize_shapes()

 database = {
 'shapes': [],
 'statistics': self.get_statistics()
 }

 for shape in self.shapes:
 shape_entry = {
 'shape_type': shape['shape_type'],
 'features': {
 'area': shape['area'],
 'perimeter': shape['perimeter'],
 'vertices': shape['vertices'],
 'circularity': shape['circularity'],
 'aspect_ratio': shape['aspect_ratio'],
 'hu_moments': shape['hu_moments'].tolist()
 }
 }
 database['shapes'].append(shape_entry)

 # 保存到文件
 with open(output_file, 'w', encoding='utf-8') as f:
 json.dump(database, f, indent=2, ensure_ascii=False)

 print(f"形状数据库已保存到: {output_file}")
 return database

 def load_shape_database(self, database_file):
 """加载形状数据库"""
 if not os.path.exists(database_file):
 raise FileNotFoundError(f"数据库文件不存在: {database_file}")

 with open(database_file, 'r', encoding='utf-8') as f:
 database = json.load(f)

 print(f"已加载形状数据库: {len(database['shapes'])} 个形状")
 return database

 def compare_with_database(self, database, similarity_threshold=0.8):
 """与数据库中的形状进行比较"""
 if not self.shapes:
 self.recognize_shapes()

 matches = []

 for i, shape in enumerate(self.shapes):
 shape_features = shape['hu_moments'].reshape(1, -1)

 best_match = None
 best_similarity = 0

 for db_shape in database['shapes']:
 db_features = np.array(db_shape['features']['hu_moments']).reshape(1, -1)

 # 计算余弦相似度
 similarity = cosine_similarity(shape_features, db_features)[0][0]

 if similarity > best_similarity:
 best_similarity = similarity
 best_match = db_shape

 if best_similarity >= similarity_threshold:
 match_info = {
 'shape_index': i,
 'detected_type': shape['shape_type'],
 'database_type': best_match['shape_type'],
 'similarity': best_similarity,
 'match': best_match['shape_type'] == shape['shape_type']
 }
 matches.append(match_info)

 return matches

 def get_statistics(self):
 """获取统计信息"""
 if not self.shapes:
 self.recognize_shapes()

 shape_counts = defaultdict(int)
 total_area = 0
 total_perimeter = 0

 for shape in self.shapes:
 shape_counts[shape['shape_type']] += 1
 total_area += shape['area']
 total_perimeter += shape['perimeter']

 return {
 'total_shapes': len(self.shapes),
 'shape_distribution': dict(shape_counts),
 'average_area': total_area / len(self.shapes) if self.shapes else 0,
 'average_perimeter': total_perimeter / len(self.shapes) if self.shapes else 0
 }

 def save_image(self, output_path):
 """保存处理后的图像"""
 if self.processed_image is None:
 raise ValueError("没有可保存的图像")

 # 确保输出目录存在
 output_dir = os.path.dirname(output_path)
 if output_dir and not os.path.exists(output_dir):
 os.makedirs(output_dir)

 # 转换为BGR格式保存
 save_image = cv2.cvtColor(self.processed_image, cv2.COLOR_RGB2BGR)
 cv2.imwrite(output_path, save_image)
 print(f"图像已保存: {output_path}")

 def show_results(self, figsize=(15, 10)):
 """显示识别结果"""
 if self.original_image is None or self.processed_image is None:
 raise ValueError("请先加载图像并进行识别")

 plt.figure(figsize=figsize)

 # 原始图像
 plt.subplot(2, 3, 1)
 plt.imshow(self.original_image)
 plt.title('原始图像')
 plt.axis('off')

 # 识别结果
 plt.subplot(2, 3, 2)
 plt.imshow(self.processed_image)
 plt.title(f'形状识别结果\n(共{len(self.shapes)}个形状)')
 plt.axis('off')

 # 形状分布饼图
 plt.subplot(2, 3, 3)
 stats = self.get_statistics()
 labels = list(stats['shape_distribution'].keys())
 sizes = list(stats['shape_distribution'].values())

 if sizes:
 plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
 plt.title('形状分布')
 else:
 plt.text(0.5, 0.5, '无数据', ha='center', va='center')
 plt.title('形状分布')

 # 面积分布
 plt.subplot(2, 3, 4)
 if self.shapes:
 areas = [shape['area'] for shape in self.shapes]
 plt.hist(areas, bins=10, alpha=0.7, color='blue', edgecolor='black')
 plt.title('形状面积分布')
 plt.xlabel('面积')
 plt.ylabel('数量')

 # 圆形度分布
 plt.subplot(2, 3, 5)
 if self.shapes:
 circularities = [shape['circularity'] for shape in self.shapes]
 plt.hist(circularities, bins=10, alpha=0.7, color='green', edgecolor='black')
 plt.title('形状圆形度分布')
 plt.xlabel('圆形度')
 plt.ylabel('数量')

 # 统计信息
 plt.subplot(2, 3, 6)
 plt.axis('off')

 if self.shapes:
 stats = self.get_statistics()
 info_text = f"形状总数: {stats['total_shapes']:.1f}\n"
 info_text += ".1f"
 info_text += f"\n形状类型: {len(stats['shape_distribution'])} 种"

 plt.text(0.1, 0.8, info_text, fontsize=10, verticalalignment='top',
 bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue"))

 plt.tight_layout()
 plt.show()


def create_test_shapes_image():
 """创建包含多种形状的测试图像"""
 # 创建白色背景
 img = np.ones((600, 800, 3), dtype=np.uint8) * 255

 # 定义各种形状
 shapes = [
 # 圆形
 {'type': 'circle', 'center': (150, 150), 'radius': 50, 'color': (0, 0, 0)},
 {'type': 'circle', 'center': (400, 120), 'radius': 40, 'color': (0, 0, 0)},

 # 三角形
 {'type': 'triangle', 'points': [(100, 300), (70, 380), (130, 380)], 'color': (0, 0, 0)},
 {'type': 'triangle', 'points': [(250, 320), (220, 380), (280, 380)], 'color': (0, 0, 0)},

 # 矩形
 {'type': 'rectangle', 'rect': (400, 280, 100, 60), 'color': (0, 0, 0)},
 {'type': 'rectangle', 'rect': (550, 300, 80, 40), 'color': (0, 0, 0)},

 # 正方形
 {'type': 'square', 'rect': (100, 450, 60, 60), 'color': (0, 0, 0)},
 {'type': 'square', 'rect': (200, 470, 40, 40), 'color': (0, 0, 0)},

 # 五边形
 {'type': 'pentagon', 'center': (400, 480), 'radius': 45, 'color': (0, 0, 0)},

 # 六边形
 {'type': 'hexagon', 'center': (600, 460), 'radius': 40, 'color': (0, 0, 0)},

 # 星形
 {'type': 'star', 'center': (700, 150), 'size': 50, 'color': (0, 0, 0)},
 ]

 # 绘制形状
 for shape in shapes:
 if shape['type'] == 'circle':
 cv2.circle(img, shape['center'], shape['radius'], shape['color'], -1)
 elif shape['type'] == 'triangle':
 pts = np.array(shape['points'], np.int32)
 cv2.fillPoly(img, [pts], shape['color'])
 elif shape['type'] in ['rectangle', 'square']:
 x, y, w, h = shape['rect']
 cv2.rectangle(img, (x, y), (x + w, y + h), shape['color'], -1)
 elif shape['type'] in ['pentagon', 'hexagon']:
 center = shape['center']
 radius = shape['radius']
 sides = 5 if shape['type'] == 'pentagon' else 6

 # 计算多边形顶点
 points = []
 for i in range(sides):
 angle = 2 * np.pi * i / sides - np.pi / 2  # 从顶部开始
 x = int(center[0] + radius * np.cos(angle))
 y = int(center[1] + radius * np.sin(angle))
 points.append([x, y])

 pts = np.array(points, np.int32)
 cv2.fillPoly(img, [pts], shape['color'])
 elif shape['type'] == 'star':
 center = shape['center']
 size = shape['size']

 # 创建星形点
 outer_points = []
 inner_points = []

 for i in range(5):
 # 外点
 angle = 2 * np.pi * i / 5 - np.pi / 2
 x = int(center[0] + size * np.cos(angle))
 y = int(center[1] + size * np.sin(angle))
 outer_points.append([x, y])

 # 内点
 angle = 2 * np.pi * (i + 0.5) / 5 - np.pi / 2
 x = int(center[0] + size * 0.4 * np.cos(angle))
 y = int(center[1] + size * 0.4 * np.sin(angle))
 inner_points.append([x, y])

 # 组合星形点
 star_points = []
 for i in range(5):
 star_points.append(outer_points[i])
 star_points.append(inner_points[i])

 pts = np.array(star_points, np.int32)
 cv2.fillPoly(img, [pts], shape['color'])

 return img


def demo_shape_recognition():
 """演示形状识别"""
 print("演示形状识别功能...")

 # 创建形状识别器
 recognizer = ShapeRecognitionMagic()

 # 创建测试图像
 test_img = create_test_shapes_image()
 cv2.imwrite('test_shapes.jpg', cv2.cvtColor(test_img, cv2.COLOR_RGB2BGR))

 # 加载图像
 recognizer.load_image('test_shapes.jpg')

 # 识别形状
 recognizer.recognize_shapes()

 # 绘制结果
 recognizer.draw_recognition_results()

 # 显示结果
 recognizer.show_results()

 # 创建形状数据库
 recognizer.create_shape_database('shapes_database.json')

 # 保存结果
 recognizer.save_image('shape_recognition_result.jpg')

 # 清理临时文件
 if os.path.exists('test_shapes.jpg'):
 os.remove('test_shapes.jpg')


def demo_database_comparison():
 """演示数据库比较功能"""
 print("演示数据库比较功能...")

 # 创建两个形状识别器
 recognizer1 = ShapeRecognitionMagic()
 recognizer2 = ShapeRecognitionMagic()

 # 第一张图像（用于创建数据库）
 img1 = create_test_shapes_image()
 recognizer1.original_image = img1
 recognizer1.recognize_shapes()
 database = recognizer1.create_shape_database('temp_database.json')

 # 第二张图像（用于比较）
 img2 = create_test_shapes_image()
 # 添加一些噪声和变形
 img2 = cv2.GaussianBlur(img2, (3, 3), 0)
 recognizer2.original_image = img2
 recognizer2.recognize_shapes()

 # 与数据库比较
 matches = recognizer2.compare_with_database(database, similarity_threshold=0.5)

 print(f"数据库比较结果: {len(matches)} 个匹配")
 for match in matches[:5]:  # 只显示前5个
 print(f"形状 {match['shape_index']}: 检测={match['detected_type']}, "
 f"数据库={match['database_type']}, 相似度={match['similarity']:.3f}")

 # 清理临时文件
 if os.path.exists('temp_database.json'):
 os.remove('temp_database.json')


def demo_parameter_effects():
 """演示参数对识别效果的影响"""
 print("演示参数对识别效果的影响...")

 recognizer = ShapeRecognitionMagic()

 # 创建测试图像
 test_img = create_test_shapes_image()
 recognizer.original_image = test_img

 # 测试不同的近似精度
 accuracies = [0.01, 0.04, 0.08, 0.12]

 plt.figure(figsize=(15, 10))

 for i, accuracy in enumerate(accuracies):
 recognizer.approx_accuracy = accuracy
 recognizer.recognize_shapes()
 recognizer.draw_recognition_results(show_details=False)

 # 统计识别结果
 shape_counts = defaultdict(int)
 for shape in recognizer.shapes:
 shape_counts[shape['shape_type']] += 1

 plt.subplot(2, 2, i+1)
 plt.imshow(recognizer.processed_image)
 plt.title(f'近似精度: {accuracy}\n识别结果: {dict(shape_counts)}')
 plt.axis('off')

 plt.tight_layout()
 plt.savefig('parameter_effects_demo.png', dpi=300, bbox_inches='tight')
 plt.show()


def interactive_recognition():
 """交互式形状识别"""
 print("形状识别魔法系统 - 交互式识别")
 print("=" * 40)

 recognizer = ShapeRecognitionMagic()

 while True:
 print("\n请选择操作:")
 print("1. 识别图像文件")
 print("2. 创建形状数据库")
 print("3. 加载数据库并比较")
 print("4. 设置识别参数")
 print("5. 查看当前设置")
 print("6. 退出")

 choice = input("请输入选择 (1-6): ").strip()

 if choice == '1':
 # 识别图像
 image_path = input("请输入图像文件路径: ").strip()
 if os.path.exists(image_path):
 try:
 recognizer.load_image(image_path)
 recognizer.recognize_shapes()
 recognizer.draw_recognition_results()

 recognizer.show_results()

 # 询问是否保存
 save_choice = input("是否保存结果? (y/n): ").strip().lower()
 if save_choice == 'y':
 output_path = input("请输入保存路径: ").strip()
 recognizer.save_image(output_path)

 except Exception as e:
 print(f"识别失败: {e}")
 else:
 print("文件不存在")

 elif choice == '2':
 # 创建数据库
 if not recognizer.shapes:
 print("请先进行形状识别")
 continue

 db_path = input("请输入数据库保存路径 (默认: shapes_db.json): ").strip()
 if not db_path:
 db_path = 'shapes_db.json'

 try:
 recognizer.create_shape_database(db_path)
 print("数据库创建成功")
 except Exception as e:
 print(f"数据库创建失败: {e}")

 elif choice == '3':
 # 加载数据库并比较
 db_path = input("请输入数据库文件路径: ").strip()
 if os.path.exists(db_path):
 try:
 database = recognizer.load_shape_database(db_path)
 matches = recognizer.compare_with_database(database)

 print(f"\n比较结果: {len(matches)} 个匹配")
 for match in matches:
 status = "匹配" if match['match'] else "不匹配"
 print(f"形状 {match['shape_index']}: {status} "
 f"(检测:{match['detected_type']}, 数据库:{match['database_type']}, "
 f"相似度:{match['similarity']:.3f})")

 except Exception as e:
 print(f"比较失败: {e}")
 else:
 print("数据库文件不存在")

 elif choice == '4':
 # 设置参数
 print("当前参数:")
 print(f"最小面积: {recognizer.min_area}")
 print(f"近似精度: {recognizer.approx_accuracy}")

 try:
 min_area = input(f"设置最小面积 (当前: {recognizer.min_area}): ").strip()
 if min_area:
 recognizer.min_area = int(min_area)

 accuracy = input(f"设置近似精度 (当前: {recognizer.approx_accuracy}): ").strip()
 if accuracy:
 recognizer.approx_accuracy = float(accuracy)

 print("参数设置成功")

 except ValueError:
 print("输入无效，请输入数字")

 elif choice == '5':
 # 查看设置
 print("当前设置:")
 print(f"最小形状面积: {recognizer.min_area}")
 print(f"轮廓近似精度: {recognizer.approx_accuracy}")
 print("可识别的形状类型:")
 for shape_type in recognizer.shape_templates.keys():
 print(f"  - {shape_type}")

 elif choice == '6':
 print("感谢使用形状识别魔法系统！")
 break

 else:
 print("无效选择，请重新输入")


def main():
 """主函数"""
 print("  形状识别魔法系统 - 轮廓处理与图像分割项目示例")
 print("=" * 50)
 print("使用轮廓分析和形状特征识别技术，创建一个智能的形状识别和分类系统")
 print("=" * 50)

 # 解析命令行参数
 parser = argparse.ArgumentParser(description='形状识别魔法系统')
 parser.add_argument('--image', help='识别指定的图像文件')
 parser.add_argument('--database', help='创建或使用形状数据库')
 parser.add_argument('--output', help='输出文件路径')
 parser.add_argument('--demo', choices=['recognition', 'comparison', 'params'],
 help='运行指定的演示模式')
 parser.add_argument('--interactive', action='store_true', help='启动交互式模式')

 args = parser.parse_args()

 try:
 if args.interactive:
 # 启动交互式模式
 interactive_recognition()
 elif args.demo:
 if args.demo == 'recognition':
 demo_shape_recognition()
 elif args.demo == 'comparison':
 demo_database_comparison()
 elif args.demo == 'params':
 demo_parameter_effects()
 elif args.image:
 # 识别指定图像
 recognizer = ShapeRecognitionMagic()
 recognizer.load_image(args.image)
 recognizer.recognize_shapes()
 recognizer.draw_recognition_results()

 if args.output:
 recognizer.save_image(args.output)
 else:
 recognizer.show_results()

 # 如果指定了数据库，保存数据库
 if args.database:
 recognizer.create_shape_database(args.database)

 else:
 # 默认运行演示
 print("运行完整演示...")

 demo_shape_recognition()
 demo_database_comparison()
 demo_parameter_effects()

 print("\n" + "=" * 50)
 print("所有演示完成！")
 print("生成的图像文件:")
 print("- shape_recognition_result.jpg: 形状识别结果")
 print("- parameter_effects_demo.png: 参数效果演示")
 print("- shapes_database.json: 形状数据库")

 except KeyboardInterrupt:
 print("\n用户中断")
 except Exception as e:
 print(f"程序运行出错: {e}")

 print("\n如需交互式体验，请运行: python 05-project-shape_recognition_magic.py --interactive")


if __name__ == "__main__":
 main()
