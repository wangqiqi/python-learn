#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
角点检测算法 - 图像处理项目示例
展示角点检测算法的核心功能和应用

功能特性：
- 角点检测算法的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
角点检测示例 - 图像特征提取与描述符项目示例
展示Harris角点检测和Shi-Tomasi角点检测算法

功能特性：
- Harris角点检测算法实现
- Shi-Tomasi角点检测算法实现
- 角点检测参数调优
- 角点质量评估
- 可视化展示

作者：图像处理魔法学院

from scipy import ndimage
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class CornerDetector:
 """角点检测器"""

 def __init__(self):
 self.image = None
 self.gray = None
 self.corners = {}

 def load_image(self, image_path):
 """加载图像"""
 if isinstance(image_path, str):
 self.image = cv2.imread(image_path)
 if self.image is None:
 raise ValueError(f"无法读取图像: {image_path}")
 self.image = cv2.cvtColor(self.image, cv2.COLOR_BGR2RGB)
 else:
 self.image = image_path

 self.gray = cv2.cvtColor(self.image, cv2.COLOR_RGB2GRAY)
 return self.image

 def harris_corner_detection(self, block_size=2, ksize=3, k=0.04, threshold=0.01):
 """Harris角点检测"""
 print("执行Harris角点检测...")

 # 计算Harris响应
 dst = cv2.cornerHarris(self.gray, block_size, ksize, k)

 # 结果后处理
 dst = cv2.dilate(dst, None)

 # 阈值化获取角点
 corner_mask = dst > threshold * dst.max()

 # 获取角点坐标
 corners = np.column_stack(np.where(corner_mask))

 # 计算角点响应值
 responses = dst[corner_mask]

 # 按响应值排序
 sorted_indices = np.argsort(responses)[::-1]
 corners = corners[sorted_indices]
 responses = responses[sorted_indices]

 self.corners['harris'] = {
 'corners': corners,
 'responses': responses,
 'mask': corner_mask
 }

 print(f"Harris检测到 {len(corners)} 个角点")
 return corners, responses

 def shi_tomasi_corner_detection(self, max_corners=100, quality_level=0.01,
 min_distance=10, block_size=3):
 """Shi-Tomasi角点检测"""
 print("执行Shi-Tomasi角点检测...")

 # 检测角点
 corners = cv2.goodFeaturesToTrack(
 self.gray,
 maxCorners=max_corners,
 qualityLevel=quality_level,
 minDistance=min_distance,
 blockSize=block_size
 )

 if corners is not None:
 corners = np.int0(corners)
 corners = corners.reshape(-1, 2)

 # 计算角点质量（最小特征值）
 responses = []
 for corner in corners:
 x, y = corner
 # 提取局部区域
 patch = self.gray[max(0, y-5):min(self.gray.shape[0], y+6),
 max(0, x-5):min(self.gray.shape[1], x+6)]
 if patch.size > 0:
 # 计算最小特征值作为质量度量
 responses.append(np.min(np.linalg.eigvals(cv2.Sobel(patch, cv2.CV_64F, 1, 1, ksize=3))))

 responses = np.array(responses)

 self.corners['shi_tomasi'] = {
 'corners': corners,
 'responses': responses
 }

 print(f"Shi-Tomasi检测到 {len(corners)} 个角点")
 return corners, responses

 return np.array([]), np.array([])

 def custom_corner_detection(self, window_size=5, threshold=1000):
 """自定义角点检测（基于梯度）"""
 print("执行自定义角点检测...")

 # 计算梯度
 sobelx = cv2.Sobel(self.gray, cv2.CV_64F, 1, 0, ksize=3)
 sobely = cv2.Sobel(self.gray, cv2.CV_64F, 0, 1, ksize=3)

 # 计算二阶矩矩阵元素
 Ixx = sobelx ** 2
 Iyy = sobely ** 2
 Ixy = sobelx * sobely

 # 高斯平滑
 Ixx = cv2.GaussianBlur(Ixx, (window_size, window_size), 0)
 Iyy = cv2.GaussianBlur(Iyy, (window_size, window_size), 0)
 Ixy = cv2.GaussianBlur(Ixy, (window_size, window_size), 0)

 # 计算Harris响应
 det = Ixx * Iyy - Ixy ** 2
 trace = Ixx + Iyy
 k = 0.04
 R = det - k * (trace ** 2)

 # 阈值化
 corner_mask = R > threshold

 # 非极大值抑制
 local_max = ndimage.maximum_filter(R, size=window_size)
 corner_mask = (R == local_max) & (R > threshold)

 # 获取角点坐标
 corners = np.column_stack(np.where(corner_mask))
 responses = R[corner_mask]

 # 按响应值排序
 sorted_indices = np.argsort(responses)[::-1]
 corners = corners[sorted_indices]
 responses = responses[sorted_indices]

 self.corners['custom'] = {
 'corners': corners,
 'responses': responses,
 'mask': corner_mask,
 'R': R
 }

 print(f"自定义方法检测到 {len(corners)} 个角点")
 return corners, responses

 def evaluate_corner_quality(self, method='harris'):
 """评估角点质量"""
 if method not in self.corners:
 print(f"方法 '{method}' 的角点数据不存在")
 return {}

 corners = self.corners[method]['corners']
 responses = self.corners[method]['responses']

 quality_metrics = {
 'total_corners': len(corners),
 'avg_response': np.mean(responses) if len(responses) > 0 else 0,
 'max_response': np.max(responses) if len(responses) > 0 else 0,
 'min_response': np.min(responses) if len(responses) > 0 else 0,
 'response_std': np.std(responses) if len(responses) > 0 else 0
 }

 # 计算角点分布均匀性
 if len(corners) > 1:
 distances = []
 for i in range(len(corners)):
 for j in range(i+1, len(corners)):
 dist = np.linalg.norm(corners[i] - corners[j])
 distances.append(dist)

 quality_metrics['avg_distance'] = np.mean(distances)
 quality_metrics['min_distance'] = np.min(distances)

 return quality_metrics

 def visualize_corners(self, methods=None, figsize=(15, 10)):
 """可视化角点检测结果"""
 if methods is None:
 methods = list(self.corners.keys())

 n_methods = len(methods)
 cols = min(3, n_methods)
 rows = (n_methods + cols - 1) // cols

 plt.figure(figsize=figsize)

 for i, method in enumerate(methods):
 if method not in self.corners:
 continue

 plt.subplot(rows, cols, i+1)

 # 显示原始图像
 plt.imshow(self.image, cmap='gray' if len(self.image.shape) == 2 else None)

 corners = self.corners[method]['corners']

 if len(corners) > 0:
 # 绘制角点
 plt.scatter(corners[:, 1], corners[:, 0], c='red', s=50, marker='x',
 linewidth=2, label=f'{method.upper()}角点')

 # 显示角点数量
 plt.title(f'{method.upper()}角点检测\n({len(corners)} 个角点)')
 else:
 plt.title(f'{method.upper()}角点检测\n(未检测到角点)')

 plt.legend()
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 def compare_methods(self, figsize=(16, 8)):
 """比较不同方法的性能"""
 if not self.corners:
 print("没有角点检测结果可比较")
 return

 methods = list(self.corners.keys())
 metrics = {}

 # 收集所有方法的指标
 for method in methods:
 metrics[method] = self.evaluate_corner_quality(method)

 # 可视化比较
 plt.figure(figsize=figsize)

 # 角点数量比较
 plt.subplot(2, 3, 1)
 counts = [metrics[m]['total_corners'] for m in methods]
 bars = plt.bar(methods, counts, color=['blue', 'green', 'red', 'orange'][:len(methods)])
 plt.title('角点数量比较')
 plt.ylabel('角点数量')
 plt.xticks(rotation=45)

 # 添加数值标签
 for bar, count in zip(bars, counts):
 plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
 str(count), ha='center', va='bottom')

 # 平均响应值比较
 plt.subplot(2, 3, 2)
 avg_responses = [metrics[m]['avg_response'] for m in methods]
 bars = plt.bar(methods, avg_responses, color=['blue', 'green', 'red', 'orange'][:len(methods)])
 plt.title('平均响应值比较')
 plt.ylabel('平均响应值')
 plt.xticks(rotation=45)

 # 角点分布分析
 plt.subplot(2, 3, 3)
 if len(methods) >= 2:
 corners1 = self.corners[methods[0]]['corners']
 corners2 = self.corners[methods[1]]['corners']

 plt.scatter(corners1[:, 1], corners1[:, 0], c='red', label=methods[0].upper(), alpha=0.7)
 plt.scatter(corners2[:, 1], corners2[:, 0], c='blue', label=methods[1].upper(), alpha=0.7)
 plt.imshow(self.image, cmap='gray' if len(self.image.shape) == 2 else None, alpha=0.3)
 plt.title('角点分布对比')
 plt.legend()
 else:
 plt.text(0.5, 0.5, '需要至少两种方法进行对比', ha='center', va='center')
 plt.title('角点分布对比')

 # 详细指标表格
 plt.subplot(2, 3, (4, 6))
 plt.axis('off')

 # 创建指标表格
 cell_text = []
 row_labels = methods
 col_labels = ['角点数', '平均响应', '最大响应', '响应方差']

 for method in methods:
 m = metrics[method]
 cell_text.append([
 str(m['total_corners']),
 f"{m['avg_response']:.2f}",
 f"{m['max_response']:.2f}",
 f"{m['response_std']:.2f}"
 ])

 table = plt.table(cellText=cell_text,
 rowLabels=row_labels,
 colLabels=col_labels,
 loc='center',
 cellLoc='center')
 table.auto_set_font_size(False)
 table.set_fontsize(10)
 table.scale(1, 1.5)

 plt.title('角点检测性能对比表', y=1.1, fontsize=14)

 plt.tight_layout()
 plt.show()

 # 打印详细比较结果
 print("\n角点检测方法比较:")
 print("-" * 50)
 for method in methods:
 m = metrics[method]
 print(f"{method.upper():<12}: {m['total_corners']:>3} 个角点, "
 f"响应值: {m['avg_response']:>6.2f} ± {m['response_std']:>6.2f}")

 def create_test_image(self):
 """创建测试图像"""
 # 创建一个包含各种几何形状的测试图像
 img = np.ones((300, 400), dtype=np.uint8) * 200

 # 添加矩形
 cv2.rectangle(img, (50, 50), (150, 120), 100, -1)
 cv2.rectangle(img, (200, 80), (350, 150), 150, -1)

 # 添加圆形
 cv2.circle(img, (100, 200), 40, 80, -1)
 cv2.circle(img, (280, 220), 35, 120, -1)

 # 添加三角形
 pts = np.array([[50, 250], [120, 200], [150, 280]], np.int32)
 cv2.fillPoly(img, [pts], 60)

 # 添加一些随机噪声和纹理
 noise = np.random.normal(0, 5, img.shape).astype(np.uint8)
 img = cv2.add(img, noise)

 # 添加一些线条
 cv2.line(img, (0, 150), (400, 150), 50, 2)
 cv2.line(img, (200, 0), (200, 300), 50, 2)

 return img

 def demo_corner_detection(self):
 """演示角点检测功能"""
 print("演示角点检测功能...")

 # 创建测试图像
 test_img = self.create_test_image()
 cv2.imwrite('corner_test_image.jpg', test_img)

 # 加载图像
 self.load_image('corner_test_image.jpg')

 # 执行不同方法的角点检测
 self.harris_corner_detection(threshold=0.05)
 self.shi_tomasi_corner_detection(max_corners=50)
 self.custom_corner_detection(threshold=500)

 # 可视化结果
 self.visualize_corners()

 # 比较方法性能
 self.compare_methods()

 # 清理临时文件
 if os.path.exists('corner_test_image.jpg'):
 os.remove('corner_test_image.jpg')

 def interactive_parameter_tuning(self):
 """交互式参数调优"""
 if self.gray is None:
 print("请先加载图像")
 return

 print("交互式Harris角点检测参数调优...")

 # 创建交互式界面
 fig, axes = plt.subplots(1, 3, figsize=(15, 5))
 plt.subplots_adjust(bottom=0.25)

 # 参数滑块
 ax_block = plt.axes([0.2, 0.1, 0.3, 0.03])
 ax_ksize = plt.axes([0.2, 0.07, 0.3, 0.03])
 ax_k = plt.axes([0.2, 0.04, 0.3, 0.03])
 ax_thresh = plt.axes([0.2, 0.01, 0.3, 0.03])

 slider_block = Slider(ax_block, 'Block Size', 2, 10, valinit=2, valstep=1)
 slider_ksize = Slider(ax_ksize, 'K Size', 3, 7, valinit=3, valstep=2)
 slider_k = Slider(ax_k, 'K', 0.01, 0.1, valinit=0.04)
 slider_thresh = Slider(ax_thresh, 'Threshold', 0.001, 0.1, valinit=0.01)

 def update(val):
 block_size = int(slider_block.val)
 ksize = int(slider_ksize.val)
 k = slider_k.val
 threshold = slider_thresh.val

 # 重新检测角点
 corners, responses = self.harris_corner_detection(
 block_size=block_size, ksize=ksize, k=k, threshold=threshold
 )

 # 清除之前的绘制
 for ax in axes:
 ax.clear()

 # 显示原始图像
 axes[0].imshow(self.image, cmap='gray' if len(self.image.shape) == 2 else None)
 axes[0].set_title('原始图像')
 axes[0].axis('off')

 # 显示Harris响应
 if 'harris' in self.corners:
 harris_data = self.corners['harris']
 if 'R' in harris_data:
 axes[1].imshow(harris_data['R'], cmap='hot')
 axes[1].set_title('Harris响应')
 axes[1].axis('off')

 # 显示角点
 axes[2].imshow(self.image, cmap='gray' if len(self.image.shape) == 2 else None)
 if len(corners) > 0:
 axes[2].scatter(corners[:, 1], corners[:, 0], c='red', s=30, marker='x')
 axes[2].set_title(f'检测到的角点 ({len(corners)}个)')
 axes[2].axis('off')

 plt.draw()

 # 连接更新函数
 slider_block.on_changed(update)
 slider_ksize.on_changed(update)
 slider_k.on_changed(update)
 slider_thresh.on_changed(update)

 # 初始绘制
 update(None)

 plt.show()


def main():
 """主函数"""
 print("📐 角点检测示例 - 图像特征提取与描述符项目示例")
 print("=" * 50)
 print("展示Harris角点检测和Shi-Tomasi角点检测算法")
 print("=" * 50)

 # 解析命令行参数
 parser = argparse.ArgumentParser(description='角点检测示例')
 parser.add_argument('--image', help='输入图像路径')
 parser.add_argument('--demo', choices=['detection', 'comparison', 'interactive'],
 help='运行演示模式')

 args = parser.parse_args()

 detector = CornerDetector()

 try:
 if args.image:
 # 处理指定图像
 detector.load_image(args.image)

 # 执行所有角点检测方法
 detector.harris_corner_detection()
 detector.shi_tomasi_corner_detection()
 detector.custom_corner_detection()

 # 显示结果
 detector.visualize_corners()
 detector.compare_methods()

 elif args.demo == 'interactive':
 # 交互式参数调优
 test_img = detector.create_test_image()
 detector.load_image(test_img)
 detector.interactive_parameter_tuning()

 elif args.demo == 'comparison':
 # 方法比较演示
 test_img = detector.create_test_image()
 detector.load_image(test_img)

 detector.harris_corner_detection()
 detector.shi_tomasi_corner_detection()
 detector.custom_corner_detection()

 detector.compare_methods()

 else:
 # 默认演示
 print("运行角点检测演示...")
 detector.demo_corner_detection()

 except Exception as e:
 print(f"程序运行出错: {e}")

 print("\n使用方法:")
 print("1. 检测演示: python 06-02-corner_detection.py --demo detection")
 print("2. 方法比较: python 06-02-corner_detection.py --demo comparison")
 print("3. 交互调优: python 06-02-corner_detection.py --demo interactive")
 print("4. 处理图像: python 06-02-corner_detection.py --image image.jpg")


if __name__ == "__main__":
 import argparse
 main()
