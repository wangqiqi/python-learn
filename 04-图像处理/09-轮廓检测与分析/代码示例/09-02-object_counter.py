#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
智能物体计数器 - 图像处理项目示例
展示智能物体计数器的核心功能和应用

功能特性：
- 智能物体计数器的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
智能物体计数器 - 轮廓处理与图像分割项目示例
使用轮廓检测和分析技术，创建一个智能的物体计数和分析系统

功能特性：
- 自动物体检测和计数
- 轮廓特征分析（面积、周长、形状等）
- 物体大小统计和分类
- 实时图像处理
- 批量处理能力
- 可视化结果展示

作者：图像处理魔法学院

import glob
from collections import defaultdict
import argparse
import os
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class SmartObjectCounter:
 """智能物体计数器"""

 def __init__(self):
 self.original_image = None
 self.processed_image = None
 self.contours = []
 self.hierarchy = None
 self.object_stats = []

 # 计数设置
 self.min_area = 100  # 最小物体面积
 self.max_area = 100000  # 最大物体面积
 self.size_categories = {
 'tiny': (100, 1000),
 'small': (1000, 5000),
 'medium': (5000, 15000),
 'large': (15000, 50000),
 'huge': (50000, 100000)
 }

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

 def preprocess_image(self, blur_kernel=(5, 5), morph_kernel_size=3,
 use_morphology=True):
 """预处理图像以便轮廓检测"""
 if self.original_image is None:
 raise ValueError("请先加载图像")

 # 转换为灰度图
 gray = cv2.cvtColor(self.original_image, cv2.COLOR_RGB2GRAY)

 # 高斯模糊去除噪声
 blurred = cv2.GaussianBlur(gray, blur_kernel, 0)

 # 自适应阈值分割
 thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
 cv2.THRESH_BINARY_INV, 11, 2)

 # 形态学操作优化
 if use_morphology:
 kernel = np.ones((morph_kernel_size, morph_kernel_size), np.uint8)
 # 开运算去除小噪声
 thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)
 # 闭运算填补小空洞
 thresh = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel, iterations=1)

 return thresh

 def detect_objects(self, preprocessed_image=None, retrieval_mode=cv2.RETR_EXTERNAL,
 approximation=cv2.CHAIN_APPROX_SIMPLE):
 """检测图像中的物体轮廓"""
 if preprocessed_image is None:
 preprocessed_image = self.preprocess_image()

 # 查找轮廓
 self.contours, self.hierarchy = cv2.findContours(
 preprocessed_image, retrieval_mode, approximation)

 # 过滤轮廓（基于面积）
 filtered_contours = []
 for contour in self.contours:
 area = cv2.contourArea(contour)
 if self.min_area <= area <= self.max_area:
 filtered_contours.append(contour)

 self.contours = filtered_contours
 print(f"检测到 {len(self.contours)} 个有效物体")

 return self.contours

 def analyze_objects(self):
 """分析物体的各种特征"""
 if not self.contours:
 raise ValueError("请先检测轮廓")

 self.object_stats = []

 for i, contour in enumerate(self.contours):
 # 基本几何特征
 area = cv2.contourArea(contour)
 perimeter = cv2.arcLength(contour, True)

 # 边界矩形
 x, y, w, h = cv2.boundingRect(contour)
 bounding_rect = (x, y, w, h)

 # 最小外接矩形
 min_rect = cv2.minAreaRect(contour)
 min_rect_area = min_rect[1][0] * min_rect[1][1]

 # 最小外接圆
 (center_x, center_y), radius = cv2.minEnclosingCircle(contour)
 min_circle_area = np.pi * radius * radius

 # 形状特征
 circularity = 4 * np.pi * area / (perimeter * perimeter) if perimeter > 0 else 0
 aspect_ratio = float(w) / h if h > 0 else 0
 extent = float(area) / (w * h) if w * h > 0 else 0  # 边界矩形填充率
 solidity = float(area) / min_rect_area if min_rect_area > 0 else 0  # 凸包填充率

 # 质心
 M = cv2.moments(contour)
 if M['m00'] != 0:
 cx = int(M['m10'] / M['m00'])
 cy = int(M['m01'] / M['m00'])
 centroid = (cx, cy)
 else:
 centroid = (0, 0)

 # 分类物体大小
 size_category = self._classify_size(area)

 # 保存统计信息
 stats = {
 'index': i,
 'area': area,
 'perimeter': perimeter,
 'bounding_rect': bounding_rect,
 'centroid': centroid,
 'circularity': circularity,
 'aspect_ratio': aspect_ratio,
 'extent': extent,
 'solidity': solidity,
 'min_circle_radius': radius,
 'size_category': size_category
 }

 self.object_stats.append(stats)

 return self.object_stats

 def _classify_size(self, area):
 """根据面积分类物体大小"""
 for category, (min_size, max_size) in self.size_categories.items():
 if min_size <= area < max_size:
 return category
 return 'unknown'

 def count_objects_by_category(self):
 """按类别统计物体数量"""
 if not self.object_stats:
 self.analyze_objects()

 category_counts = defaultdict(int)
 for stat in self.object_stats:
 category_counts[stat['size_category']] += 1

 return dict(category_counts)

 def draw_results(self, show_labels=True, show_centroids=True,
 show_bounding_boxes=True, color_map=None):
 """绘制分析结果"""
 if self.original_image is None:
 raise ValueError("请先加载图像")

 self.processed_image = self.original_image.copy()

 # 默认颜色映射
 if color_map is None:
 color_map = {
 'tiny': (255, 0, 0), # 红色
 'small': (0, 255, 0), # 绿色
 'medium': (0, 0, 255), # 蓝色
 'large': (255, 255, 0), # 青色
 'huge': (255, 0, 255), # 品红
 'unknown': (128, 128, 128) # 灰色
 }

 # 绘制每个物体
 for i, (contour, stats) in enumerate(zip(self.contours, self.object_stats)):
 # 获取颜色
 category = stats['size_category']
 color = color_map.get(category, (255, 255, 255))

 # 绘制轮廓
 cv2.drawContours(self.processed_image, [contour], -1, color, 2)

 # 绘制边界矩形
 if show_bounding_boxes:
 x, y, w, h = stats['bounding_rect']
 cv2.rectangle(self.processed_image, (x, y), (x + w, y + h), color, 2)

 # 绘制质心
 if show_centroids:
 cx, cy = stats['centroid']
 cv2.circle(self.processed_image, (cx, cy), 3, color, -1)

 # 显示标签
 if show_labels:
 cx, cy = stats['centroid']
 label = f"{i+1}:{category}"
 cv2.putText(self.processed_image, label, (cx - 20, cy - 10),
 cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

 return self.processed_image

 def generate_report(self):
 """生成分析报告"""
 if not self.object_stats:
 self.analyze_objects()

 total_objects = len(self.object_stats)
 category_counts = self.count_objects_by_category()

 # 计算统计数据
 areas = [stat['area'] for stat in self.object_stats]
 perimeters = [stat['perimeter'] for stat in self.object_stats]
 circularities = [stat['circularity'] for stat in self.object_stats]

 report = {
 'total_objects': total_objects,
 'category_counts': category_counts,
 'area_stats': {
 'mean': np.mean(areas),
 'std': np.std(areas),
 'min': np.min(areas),
 'max': np.max(areas)
 },
 'perimeter_stats': {
 'mean': np.mean(perimeters),
 'std': np.std(perimeters),
 'min': np.min(perimeters),
 'max': np.max(perimeters)
 },
 'circularity_stats': {
 'mean': np.mean(circularities),
 'std': np.std(circularities),
 'min': np.min(circularities),
 'max': np.max(circularities)
 }
 }

 return report

 def batch_process(self, input_folder, output_folder=None,
 save_results=True, generate_report=True):
 """批量处理文件夹中的图像"""
 if not os.path.exists(input_folder):
 raise FileNotFoundError(f"输入文件夹不存在: {input_folder}")

 # 创建输出文件夹
 if output_folder and save_results:
 os.makedirs(output_folder, exist_ok=True)

 # 获取图像文件
 image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.bmp']
 image_files = []
 for ext in image_extensions:
 image_files.extend(glob.glob(os.path.join(input_folder, ext)))

 print(f"找到 {len(image_files)} 个图像文件待处理")

 batch_results = []

 for image_file in image_files:
 try:
 print(f"处理: {os.path.basename(image_file)}")

 # 加载图像
 self.load_image(image_file)

 # 检测和分析物体
 self.detect_objects()
 self.analyze_objects()

 # 生成结果图像
 self.draw_results()

 # 生成报告
 report = self.generate_report()

 # 保存结果
 if save_results and output_folder:
 # 保存处理后的图像
 base_name = os.path.splitext(os.path.basename(image_file))[0]
 result_path = os.path.join(output_folder, f"{base_name}_result.jpg")
 self.save_image(result_path)

 # 保存报告
 if generate_report:
 report_path = os.path.join(output_folder, f"{base_name}_report.txt")
 self._save_report(report, report_path)

 # 收集批量结果
 result = {
 'filename': os.path.basename(image_file),
 'object_count': report['total_objects'],
 'categories': report['category_counts'],
 'area_stats': report['area_stats']
 }
 batch_results.append(result)

 except Exception as e:
 print(f"处理失败 {os.path.basename(image_file)}: {e}")
 continue

 return batch_results

 def _save_report(self, report, filepath):
 """保存分析报告到文件"""
 with open(filepath, 'w', encoding='utf-8') as f:
 f.write("智能物体计数器分析报告\n")
 f.write("=" * 40 + "\n\n")

 f.write(f"总物体数量: {report['total_objects']}\n\n")

 f.write("按类别统计:\n")
 for category, count in report['category_counts'].items():
 f.write(f"  {category}: {count} 个\n")

 f.write(f"\n面积统计:\n")
 f.write(f"  平均值: {report['area_stats']['mean']:.2f}\n")
 f.write(f"  标准差: {report['area_stats']['std']:.2f}\n")
 f.write(f"  最小值: {report['area_stats']['min']:.2f}\n")
 f.write(f"  最大值: {report['area_stats']['max']:.2f}\n")
 f.write(f"\n周长统计:\n")
 f.write(f"  平均值: {report['perimeter_stats']['mean']:.2f}\n")
 f.write(f"  标准差: {report['perimeter_stats']['std']:.2f}\n")
 f.write(f"  最小值: {report['perimeter_stats']['min']:.2f}\n")
 f.write(f"  最大值: {report['perimeter_stats']['max']:.2f}\n")
 f.write(f"\n圆形度统计:\n")
 f.write(f"  平均值: {report['circularity_stats']['mean']:.4f}\n")
 f.write(f"  标准差: {report['circularity_stats']['std']:.4f}\n")
 f.write(f"  最小值: {report['circularity_stats']['min']:.4f}\n")
 f.write(f"  最大值: {report['circularity_stats']['max']:.4f}\n")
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
 """显示分析结果"""
 if self.original_image is None or self.processed_image is None:
 raise ValueError("请先加载图像并进行分析")

 plt.figure(figsize=figsize)

 # 原始图像
 plt.subplot(2, 3, 1)
 plt.imshow(self.original_image)
 plt.title('原始图像')
 plt.axis('off')

 # 处理结果
 plt.subplot(2, 3, 2)
 plt.imshow(self.processed_image)
 plt.title(f'检测结果 (共{len(self.contours)}个物体)')
 plt.axis('off')

 # 面积分布直方图
 if self.object_stats:
 plt.subplot(2, 3, 3)
 areas = [stat['area'] for stat in self.object_stats]
 plt.hist(areas, bins=20, alpha=0.7, color='blue', edgecolor='black')
 plt.title('物体面积分布')
 plt.xlabel('面积')
 plt.ylabel('数量')

 # 圆形度分布
 if self.object_stats:
 plt.subplot(2, 3, 4)
 circularities = [stat['circularity'] for stat in self.object_stats]
 plt.hist(circularities, bins=20, alpha=0.7, color='green', edgecolor='black')
 plt.title('物体圆形度分布')
 plt.xlabel('圆形度')
 plt.ylabel('数量')

 # 类别统计饼图
 if self.object_stats:
 plt.subplot(2, 3, 5)
 category_counts = self.count_objects_by_category()
 labels = list(category_counts.keys())
 sizes = list(category_counts.values())

 if sizes:
 plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
 plt.title('物体类别分布')
 else:
 plt.text(0.5, 0.5, '无数据', ha='center', va='center')
 plt.title('物体类别分布')

 # 统计信息文本
 plt.subplot(2, 3, 6)
 plt.axis('off')

 if self.object_stats:
 report = self.generate_report()
 info_text = f"细胞总数: {report['total_cells']:.1f}\n"
 info_text += f"面积范围: {report['area_stats']['min']:.0f} - {report['area_stats']['max']:.0f}\n"
 info_text += f"平均圆形度: {report['circularity_stats']['mean']:.4f}"

 plt.text(0.1, 0.8, info_text, fontsize=10, verticalalignment='top',
 bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue"))

 plt.tight_layout()
 plt.show()


def create_test_image():
 """创建测试图像，包含不同大小和形状的物体"""
 # 创建白色背景
 img = np.ones((600, 800, 3), dtype=np.uint8) * 255

 # 添加一些随机物体
 objects = [
 # 圆形物体
 {'type': 'circle', 'center': (150, 150), 'radius': 30, 'color': (0, 0, 0)},
 {'type': 'circle', 'center': (300, 120), 'radius': 45, 'color': (0, 0, 0)},
 {'type': 'circle', 'center': (450, 180), 'radius': 25, 'color': (0, 0, 0)},
 {'type': 'circle', 'center': (600, 150), 'radius': 60, 'color': (0, 0, 0)},

 # 矩形物体
 {'type': 'rectangle', 'rect': (100, 300, 80, 60), 'color': (0, 0, 0)},
 {'type': 'rectangle', 'rect': (250, 320, 120, 40), 'color': (0, 0, 0)},
 {'type': 'rectangle', 'rect': (450, 280, 60, 90), 'color': (0, 0, 0)},

 # 三角形物体
 {'type': 'triangle', 'points': [(150, 450), (120, 520), (180, 520)], 'color': (0, 0, 0)},
 {'type': 'triangle', 'points': [(350, 480), (320, 520), (380, 520)], 'color': (0, 0, 0)},
 {'type': 'triangle', 'points': [(550, 450), (520, 520), (580, 520)], 'color': (0, 0, 0)},

 # 小物体（用于测试最小面积过滤）
 {'type': 'circle', 'center': (100, 100), 'radius': 5, 'color': (0, 0, 0)},
 {'type': 'circle', 'center': (700, 500), 'radius': 8, 'color': (0, 0, 0)},
 ]

 # 绘制物体
 for obj in objects:
 if obj['type'] == 'circle':
 cv2.circle(img, obj['center'], obj['radius'], obj['color'], -1)
 elif obj['type'] == 'rectangle':
 x, y, w, h = obj['rect']
 cv2.rectangle(img, (x, y), (x + w, y + h), obj['color'], -1)
 elif obj['type'] == 'triangle':
 pts = np.array(obj['points'], np.int32)
 cv2.fillPoly(img, [pts], obj['color'])

 return img


def demo_single_image_analysis():
 """演示单张图像分析"""
 print("演示单张图像分析...")

 # 创建智能计数器
 counter = SmartObjectCounter()

 # 创建测试图像
 test_img = create_test_image()
 cv2.imwrite('test_objects.jpg', cv2.cvtColor(test_img, cv2.COLOR_RGB2BGR))

 # 加载图像
 counter.load_image('test_objects.jpg')

 # 检测物体
 counter.detect_objects()

 # 分析物体特征
 counter.analyze_objects()

 # 绘制结果
 counter.draw_results()

 # 显示结果
 counter.show_results()

 # 生成报告
 report = counter.generate_report()
 print("\n分析报告:")
 print(f"总物体数量: {report['total_objects']}")
 print("类别统计:", report['category_counts'])
 print(f"{some_value:.2f}")
 # 保存结果
 counter.save_image('analysis_result.jpg')

 # 清理临时文件
 if os.path.exists('test_objects.jpg'):
 os.remove('test_objects.jpg')


def demo_parameter_tuning():
 """演示参数调节效果"""
 print("演示参数调节效果...")

 counter = SmartObjectCounter()

 # 创建测试图像
 test_img = create_test_image()
 counter.original_image = test_img

 # 测试不同最小面积阈值
 min_areas = [50, 100, 200, 500]

 plt.figure(figsize=(15, 10))

 for i, min_area in enumerate(min_areas):
 counter.min_area = min_area

 # 检测物体
 preprocessed = counter.preprocess_image()
 counter.detect_objects(preprocessed)
 counter.analyze_objects()
 counter.draw_results()

 plt.subplot(2, 2, i+1)
 plt.imshow(counter.processed_image)
 plt.title(f'最小面积阈值: {min_area}\n检测到 {len(counter.contours)} 个物体')
 plt.axis('off')

 plt.tight_layout()
 plt.savefig('parameter_tuning_demo.png', dpi=300, bbox_inches='tight')
 plt.show()


def demo_batch_processing():
 """演示批量处理"""
 print("演示批量处理...")

 # 创建测试图像文件夹
 test_folder = 'test_images_batch'
 os.makedirs(test_folder, exist_ok=True)

 # 生成多张测试图像
 for i in range(3):
 # 创建不同密度的物体图像
 img = np.ones((400, 600, 3), dtype=np.uint8) * 255

 # 根据索引生成不同数量的物体
 num_objects = (i + 1) * 5

 for j in range(num_objects):
 # 随机位置和大小
 x = np.random.randint(50, 550)
 y = np.random.randint(50, 350)
 radius = np.random.randint(15, 40)

 cv2.circle(img, (x, y), radius, (0, 0, 0), -1)

 # 保存测试图像
 cv2.imwrite(f'{test_folder}/test_batch_{i+1}.jpg', cv2.cvtColor(img, cv2.COLOR_RGB2BGR))

 # 批量处理
 output_folder = 'batch_results'
 counter = SmartObjectCounter()

 batch_results = counter.batch_process(test_folder, output_folder)

 # 显示批量处理结果
 print("\n批量处理结果:")
 for result in batch_results:
 print(f"{result['filename']}: {result['object_count']} 个物体")

 # 清理测试文件
 import shutil
 if os.path.exists(test_folder):
 shutil.rmtree(test_folder)


def interactive_analysis():
 """交互式分析"""
 print("智能物体计数器 - 交互式分析")
 print("=" * 40)

 counter = SmartObjectCounter()

 while True:
 print("\n请选择操作:")
 print("1. 分析图像文件")
 print("2. 批量分析文件夹")
 print("3. 设置参数")
 print("4. 查看当前设置")
 print("5. 退出")

 choice = input("请输入选择 (1-5): ").strip()

 if choice == '1':
 # 分析单张图像
 image_path = input("请输入图像文件路径: ").strip()
 if os.path.exists(image_path):
 try:
 counter.load_image(image_path)
 counter.detect_objects()
 counter.analyze_objects()
 counter.draw_results()

 counter.show_results()

 # 询问是否保存
 save_choice = input("是否保存结果? (y/n): ").strip().lower()
 if save_choice == 'y':
 output_path = input("请输入保存路径: ").strip()
 counter.save_image(output_path)

 except Exception as e:
 print(f"分析失败: {e}")
 else:
 print("文件不存在")

 elif choice == '2':
 # 批量分析
 input_folder = input("请输入输入文件夹路径: ").strip()
 output_folder = input("请输入输出文件夹路径: ").strip()

 if os.path.exists(input_folder):
 try:
 batch_results = counter.batch_process(input_folder, output_folder)
 print(f"\n批量处理完成，共处理 {len(batch_results)} 个文件")
 except Exception as e:
 print(f"批量处理失败: {e}")
 else:
 print("输入文件夹不存在")

 elif choice == '3':
 # 设置参数
 print("当前参数:")
 print(f"最小面积: {counter.min_area}")
 print(f"最大面积: {counter.max_area}")

 try:
 min_area = input(f"设置最小面积 (当前: {counter.min_area}): ").strip()
 if min_area:
 counter.min_area = int(min_area)

 max_area = input(f"设置最大面积 (当前: {counter.max_area}): ").strip()
 if max_area:
 counter.max_area = int(max_area)

 print("参数设置成功")

 except ValueError:
 print("输入无效，请输入数字")

 elif choice == '4':
 # 查看设置
 print("当前设置:")
 print(f"最小物体面积: {counter.min_area}")
 print(f"最大物体面积: {counter.max_area}")
 print("大小类别:")
 for category, (min_size, max_size) in counter.size_categories.items():
 print(f"  {category}: {min_size}-{max_size}")

 elif choice == '5':
 print("感谢使用智能物体计数器！")
 break

 else:
 print("无效选择，请重新输入")


def main():
 """主函数"""
 print(" 智能物体计数器 - 轮廓处理与图像分割项目示例")
 print("=" * 50)
 print("使用轮廓检测和分析技术，创建一个智能的物体计数和分析系统")
 print("=" * 50)

 # 解析命令行参数
 parser = argparse.ArgumentParser(description='智能物体计数器')
 parser.add_argument('--image', help='分析指定的图像文件')
 parser.add_argument('--batch', help='批量分析指定的文件夹')
 parser.add_argument('--output', help='输出文件夹路径')
 parser.add_argument('--demo', choices=['single', 'params', 'batch'],
 help='运行指定的演示模式')
 parser.add_argument('--interactive', action='store_true', help='启动交互式模式')

 args = parser.parse_args()

 try:
 if args.interactive:
 # 启动交互式模式
 interactive_analysis()
 elif args.demo:
 if args.demo == 'single':
 demo_single_image_analysis()
 elif args.demo == 'params':
 demo_parameter_tuning()
 elif args.demo == 'batch':
 demo_batch_processing()
 elif args.image:
 # 分析指定图像
 counter = SmartObjectCounter()
 counter.load_image(args.image)
 counter.detect_objects()
 counter.analyze_objects()
 counter.draw_results()

 if args.output:
 os.makedirs(args.output, exist_ok=True)
 base_name = os.path.splitext(os.path.basename(args.image))[0]
 output_path = os.path.join(args.output, f"{base_name}_result.jpg")
 counter.save_image(output_path)
 else:
 counter.show_results()

 elif args.batch:
 # 批量分析
 counter = SmartObjectCounter()
 output_folder = args.output or 'batch_analysis_results'
 batch_results = counter.batch_process(args.batch, output_folder)

 print(f"\n批量分析完成，共处理 {len(batch_results)} 个文件:")
 for result in batch_results:
 print(f"  {result['filename']}: {result['object_count']} 个物体")

 else:
 # 默认运行演示
 print("运行完整演示...")

 demo_single_image_analysis()
 demo_parameter_tuning()
 demo_batch_processing()

 print("\n" + "=" * 50)
 print("所有演示完成！")
 print("生成的图像文件:")
 print("- analysis_result.jpg: 单张图像分析结果")
 print("- parameter_tuning_demo.png: 参数调节演示")
 print("- batch_results/: 批量处理结果目录")

 except KeyboardInterrupt:
 print("\n用户中断")
 except Exception as e:
 print(f"程序运行出错: {e}")

 print("\n如需交互式体验，请运行: python 05-project-smart_object_counter.py --interactive")


if __name__ == "__main__":
 main()
