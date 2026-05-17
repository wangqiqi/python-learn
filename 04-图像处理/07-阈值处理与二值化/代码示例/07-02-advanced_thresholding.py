#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
高级阈值分割 - 图像处理项目示例
展示高级阈值分割的核心功能和应用

功能特性：
- 高级阈值分割的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
阈值分割示例 - 图像分割与形态学操作项目示例
展示多种阈值分割算法：简单阈值、自适应阈值、Otsu阈值

功能特性：
- 简单阈值分割
- 自适应阈值分割
- Otsu自动阈值分割
- 阈值分割效果比较
- 参数调优演示

作者：图像处理魔法学院

from scipy import stats
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi MicroHei", "Heiti TC"]


class ThresholdSegmenter:
 """阈值分割器"""

 def __init__(self):
 self.original_image = None
 self.gray_image = None
 self.segmented_images = {}

 def load_image(self, image_path):
 """加载图像"""
 if isinstance(image_path, str):
 self.original_image = cv2.imread(image_path)
 if self.original_image is None:
 raise ValueError(f"无法读取图像: {image_path}")
 self.original_image = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2RGB)
 else:
 self.original_image = image_path

 self.gray_image = cv2.cvtColor(self.original_image, cv2.COLOR_RGB2GRAY)
 return self.original_image

 def simple_threshold(self, threshold_value=127, max_value=255,
 threshold_type=cv2.THRESH_BINARY):
 """简单阈值分割"""
 ret, thresh = cv2.threshold(self.gray_image, threshold_value,
 max_value, threshold_type)

 self.segmented_images['simple'] = {
 'image': thresh,
 'threshold': ret,
 'parameters': {
 'threshold_value': threshold_value,
 'max_value': max_value,
 'type': threshold_type
 }
 }

 return thresh

 def adaptive_threshold(self, max_value=255, adaptive_method=cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
 threshold_type=cv2.THRESH_BINARY, block_size=11, C=2):
 """自适应阈值分割"""
 thresh = cv2.adaptiveThreshold(self.gray_image, max_value, adaptive_method,
 threshold_type, block_size, C)

 self.segmented_images['adaptive'] = {
 'image': thresh,
 'parameters': {
 'max_value': max_value,
 'method': adaptive_method,
 'type': threshold_type,
 'block_size': block_size,
 'C': C
 }
 }

 return thresh

 def otsu_threshold(self, max_value=255):
 """Otsu自动阈值分割"""
 ret, thresh = cv2.threshold(self.gray_image, 0, max_value,
 cv2.THRESH_BINARY + cv2.THRESH_OTSU)

 # 计算图像直方图
 hist = cv2.calcHist([self.gray_image], [0], None, [256], [0, 256])
 hist = hist.flatten()

 self.segmented_images['otsu'] = {
 'image': thresh,
 'threshold': ret,
 'parameters': {'max_value': max_value},
 'histogram': hist
 }

 return thresh

 def multi_threshold(self, thresholds=[85, 170]):
 """多阈值分割"""
 thresh = np.zeros_like(self.gray_image)

 # 创建多个阈值区间
 regions = [0] + thresholds + [256]
 for i in range(len(regions) - 1):
 mask = (self.gray_image >= regions[i]) & (self.gray_image < regions[i+1])
 thresh[mask] = i * (255 // (len(regions) - 2))

 self.segmented_images['multi'] = {
 'image': thresh,
 'parameters': {'thresholds': thresholds}
 }

 return thresh

 def compare_thresholds(self, figsize=(16, 10)):
 """比较不同阈值方法的效果"""
 # 应用所有阈值方法
 simple_thresh = self.simple_threshold()
 adaptive_thresh = self.adaptive_threshold()
 otsu_thresh = self.otsu_threshold()
 multi_thresh = self.multi_threshold()

 plt.figure(figsize=figsize)

 # 显示原始图像
 plt.subplot(3, 4, 1)
 plt.imshow(self.original_image)
 plt.title('原始图像')
 plt.axis('off')

 plt.subplot(3, 4, 2)
 plt.imshow(self.gray_image, cmap='gray')
 plt.title('灰度图像')
 plt.axis('off')

 # 显示直方图
 plt.subplot(3, 4, 3)
 hist = cv2.calcHist([self.gray_image], [0], None, [256], [0, 256])
 plt.plot(hist, color='black')
 plt.title('灰度直方图')
 plt.xlabel('像素值')
 plt.ylabel('频率')

 # Otsu阈值线
 if 'otsu' in self.segmented_images:
 otsu_thresh_val = self.segmented_images['otsu']['threshold']
 plt.axvline(x=otsu_thresh_val, color='red', linestyle='--',
 label=f'Otsu阈值: {otsu_thresh_val:.1f}')
 plt.legend()

 # 显示分割结果
 methods = [
 ('simple', '简单阈值'),
 ('adaptive', '自适应阈值'),
 ('otsu', 'Otsu阈值'),
 ('multi', '多阈值')
 ]

 for i, (key, title) in enumerate(methods):
 plt.subplot(3, 4, i+5)
 if key in self.segmented_images:
 plt.imshow(self.segmented_images[key]['image'], cmap='gray')
 plt.title(title)
 else:
 plt.text(0.5, 0.5, '未计算', ha='center', va='center')
 plt.title(title)
 plt.axis('off')

 # 显示分割统计
 plt.subplot(3, 4, (9, 12))
 plt.axis('off')

 stats_text = "分割效果统计:\n\n"
 for key, title in methods:
 if key in self.segmented_images:
 img = self.segmented_images[key]['image']
 foreground_pixels = np.sum(img > 0)
 total_pixels = img.size
 fg_ratio = foreground_pixels / total_pixels * 100

 stats_text += f"{title}:\n"
 stats_text += f"  前景比例: {fg_ratio:.1f}%\n"

 if key == 'otsu':
 thresh_val = self.segmented_images[key]['threshold']
 stats_text += f"  Otsu阈值: {thresh_val:.1f}\n"

 stats_text += "\n"

 plt.text(0.05, 0.95, stats_text, fontsize=10, verticalalignment='top',
 fontfamily='monospace',
 bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue"))

 plt.tight_layout()
 plt.show()

 def interactive_threshold_tuning(self):
 """交互式阈值调优"""
 from matplotlib.widgets import Slider, Button

 # 创建交互界面
 fig, axes = plt.subplots(2, 3, figsize=(15, 8))
 plt.subplots_adjust(bottom=0.25)

 # 显示区域
 img_display = axes[0, 0].imshow(self.gray_image, cmap='gray')
 axes[0, 0].set_title('灰度图像')
 axes[0, 0].axis('off')

 thresh_display = axes[0, 1].imshow(self.gray_image, cmap='gray')
 axes[0, 1].set_title('阈值结果')
 axes[0, 1].axis('off')

 hist_ax = axes[0, 2]
 hist_ax.set_title('直方图')

 # 参数控制
 ax_thresh = plt.axes([0.2, 0.15, 0.5, 0.03])
 ax_type = plt.axes([0.2, 0.10, 0.5, 0.03])

 slider_thresh = Slider(ax_thresh, '阈值', 0, 255, valinit=127)

 # 阈值类型选择
 threshold_types = {
 'BINARY': cv2.THRESH_BINARY,
 'BINARY_INV': cv2.THRESH_BINARY_INV,
 'TRUNC': cv2.THRESH_TRUNC,
 'TOZERO': cv2.THRESH_TOZERO,
 'TOZERO_INV': cv2.THRESH_TOZERO_INV
 }

 def update(val):
 thresh_val = int(slider_thresh.val)

 # 应用简单阈值
 ret, thresh_img = cv2.threshold(self.gray_image, thresh_val, 255, cv2.THRESH_BINARY)

 # 更新显示
 thresh_display.set_data(thresh_img)

 # 更新直方图
 hist_ax.clear()
 hist_ax.set_title('直方图与阈值线')
 hist = cv2.calcHist([self.gray_image], [0], None, [256], [0, 256])
 hist_ax.plot(hist, color='black')
 hist_ax.axvline(x=thresh_val, color='red', linestyle='--',
 label=f'阈值: {thresh_val}')
 hist_ax.legend()

 # 计算前景比例
 fg_pixels = np.sum(thresh_img > 0)
 fg_ratio = fg_pixels / thresh_img.size * 100

 axes[1, 0].clear()
 axes[1, 0].text(0.5, 0.5, f'前景像素: {fg_pixels}\n前景比例: {fg_ratio:.1f}%',
 ha='center', va='center', fontsize=12)
 axes[1, 0].set_title('分割统计')
 axes[1, 0].axis('off')

 fig.canvas.draw_idle()

 slider_thresh.on_changed(update)

 # 初始更新
 update(None)

 plt.show()

 def analyze_threshold_effectiveness(self):
 """分析阈值分割的有效性"""
 print("分析阈值分割有效性...")

 # 应用不同阈值方法
 methods = ['simple', 'adaptive', 'otsu']
 results = {}

 for method in methods:
 if method == 'simple':
 result = self.simple_threshold()
 elif method == 'adaptive':
 result = self.adaptive_threshold()
 elif method == 'otsu':
 result = self.otsu_threshold()

 # 计算分割质量指标
 quality = self._calculate_segmentation_quality(result)
 results[method] = quality

 # 显示分析结果
 print("\n阈值分割质量分析:")
 print("-" * 50)
 for method, quality in results.items():
 print(f"{method.upper():<10}: 连通度 {quality['connectivity']:.3f}, "
 f"复杂度 {quality['complexity']:.3f}")

 return results

 def _calculate_segmentation_quality(self, segmented_image):
 """计算分割质量指标"""
 # 连通组件分析
 num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(segmented_image)

 # 连通度（组件数量/总像素数）
 connectivity = num_labels / segmented_image.size

 # 复杂度（边界像素比例）
 edges = cv2.Canny(segmented_image, 100, 200)
 complexity = np.sum(edges > 0) / segmented_image.size

 return {
 'connectivity': connectivity,
 'complexity': complexity,
 'num_components': num_labels
 }

 def create_test_image(self):
 """创建测试图像"""
 # 创建一个包含不同灰度区域的测试图像
 img = np.ones((300, 400), dtype=np.uint8) * 128  # 中间灰度背景

 # 添加不同灰度级的区域
 # 暗区域
 cv2.rectangle(img, (50, 50), (150, 150), 50, -1)
 cv2.circle(img, (300, 100), 40, 30, -1)

 # 中等亮度区域
 cv2.rectangle(img, (200, 200), (350, 250), 180, -1)
 cv2.ellipse(img, (100, 250), (60, 30), 0, 0, 360, 200, -1)

 # 亮区域
 cv2.circle(img, (250, 80), 35, 220, -1)

 # 添加一些渐变区域
 for i in range(50):
 cv2.line(img, (0, i*2), (100, i*2), i*3, 1)

 # 添加噪声
 noise = np.random.normal(0, 10, img.shape).astype(np.uint8)
 img = cv2.add(img, noise)

 # 确保在有效范围内
 img = np.clip(img, 0, 255)

 return img

 def demo_threshold_segmentation(self):
 """演示阈值分割功能"""
 print("演示阈值分割功能...")

 # 创建测试图像
 test_img = self.create_test_image()
 cv2.imwrite('threshold_test_image.jpg', test_img)

 # 加载图像
 self.load_image('threshold_test_image.jpg')

 # 比较不同阈值方法
 self.compare_thresholds()

 # 分析分割有效性
 self.analyze_threshold_effectiveness()

 # 清理临时文件
 if os.path.exists('threshold_test_image.jpg'):
 os.remove('threshold_test_image.jpg')

 def demo_otsu_analysis(self):
 """演示Otsu阈值分析"""
 print("演示Otsu阈值分析...")

 # 创建双峰分布的测试图像
 img = np.ones((200, 300), dtype=np.uint8) * 128

 # 添加两个不同的灰度区域（模拟双峰分布）
 cv2.rectangle(img, (50, 50), (150, 150), 50, -1) # 暗区域
 cv2.rectangle(img, (200, 50), (280, 150), 200, -1) # 亮区域

 # 添加噪声
 noise = np.random.normal(0, 15, img.shape).astype(np.uint8)
 img = cv2.add(img, noise)

 self.gray_image = img

 # 应用Otsu阈值
 otsu_result = self.otsu_threshold()

 # 显示Otsu分析
 plt.figure(figsize=(15, 5))

 plt.subplot(1, 4, 1)
 plt.imshow(img, cmap='gray')
 plt.title('测试图像')
 plt.axis('off')

 plt.subplot(1, 4, 2)
 plt.imshow(otsu_result, cmap='gray')
 plt.title(f'Otsu分割\n阈值: {self.segmented_images["otsu"]["threshold"]:.1f}')
 plt.axis('off')

 plt.subplot(1, 4, 3)
 hist = self.segmented_images['otsu']['histogram']
 plt.plot(hist, color='black')
 thresh_val = self.segmented_images['otsu']['threshold']
 plt.axvline(x=thresh_val, color='red', linestyle='--',
 label=f'Otsu阈值: {thresh_val:.1f}')
 plt.title('灰度直方图')
 plt.xlabel('像素值')
 plt.ylabel('频率')
 plt.legend()

 plt.subplot(1, 4, 4)
 plt.axis('off')
 info_text = "Otsu阈值分析:\n\n"
 info_text += f"计算得阈值: {thresh_val:.1f}\n"
 info_text += f"直方图峰值: {np.argmax(hist)}\n"
 info_text += f"分割效果: 双峰分布明显\n"
 info_text += "适用于: 具有双峰分布的图像"

 plt.text(0.1, 0.8, info_text, fontsize=10, verticalalignment='top',
 bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow"))

 plt.tight_layout()
 plt.show()


def main():
 """主函数"""
 print("  阈值分割示例 - 图像分割与形态学操作项目示例")
 print("=" * 50)
 print("展示多种阈值分割算法：简单阈值、自适应阈值、Otsu阈值")
 print("=" * 50)

 import argparse
 parser = argparse.ArgumentParser(description='阈值分割示例')
 parser.add_argument('--image', help='输入图像路径')
 parser.add_argument('--demo', choices=['segmentation', 'otsu', 'interactive'],
 help='运行演示模式')

 args = parser.parse_args()

 segmenter = ThresholdSegmenter()

 try:
 if args.image:
 # 处理指定图像
 segmenter.load_image(args.image)
 segmenter.compare_thresholds()

 elif args.demo == 'otsu':
 # Otsu分析演示
 segmenter.demo_otsu_analysis()

 elif args.demo == 'interactive':
 # 交互式调优演示
 test_img = segmenter.create_test_image()
 segmenter.gray_image = test_img
 segmenter.interactive_threshold_tuning()

 else:
 # 默认演示
 print("运行阈值分割演示...")
 segmenter.demo_threshold_segmentation()

 except Exception as e:
 print(f"程序运行出错: {e}")

 print("\n使用方法:")
 print("1. 分割演示: python 08-02-threshold_segmentation.py --demo segmentation")
 print("2. Otsu分析: python 08-02-threshold_segmentation.py --demo otsu")
 print("3. 交互调优: python 08-02-threshold_segmentation.py --demo interactive")
 print("4. 处理图像: python 08-02-threshold_segmentation.py --image image.jpg")


if __name__ == "__main__":
 main()
