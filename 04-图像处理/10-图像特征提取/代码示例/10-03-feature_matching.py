#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
特征匹配技术 - 图像处理项目示例
展示特征匹配技术的核心功能和应用

功能特性：
- 特征匹配技术的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
特征匹配示例 - 图像特征提取与描述符项目示例
展示SIFT/SURF特征提取和暴力匹配/FLANN匹配算法

功能特性：
- SIFT特征提取和描述
- SURF特征提取和描述
- ORB特征提取和描述
- 暴力匹配算法
- FLANN匹配算法
- 比率测试和鲁棒匹配

作者：图像处理魔法学院

from time import time
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class FeatureMatcher:
 """特征匹配器"""

 def __init__(self):
 self.images = []
 self.keypoints = []
 self.descriptors = []
 self.matches = {}

 # 初始化特征检测器
 try:
 self.sift = cv2.SIFT_create()
 except:
 self.sift = None

 try:
 self.surf = cv2.xfeatures2d.SURF_create() if hasattr(cv2, 'xfeatures2d') else None
 except:
 self.surf = None

 self.orb = cv2.ORB_create()

 # 匹配器
 self.bf_matcher = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)
 self.flann_matcher = None

 def load_images(self, image_paths):
 """加载图像"""
 self.images = []
 for path in image_paths:
 if isinstance(path, str):
 img = cv2.imread(path)
 if img is None:
 raise ValueError(f"无法读取图像: {path}")
 img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
 else:
 img = path
 self.images.append(img)

 print(f"成功加载 {len(self.images)} 张图像")
 return self.images

 def extract_features(self, method='sift'):
 """提取特征"""
 if not self.images:
 raise ValueError("请先加载图像")

 self.keypoints = []
 self.descriptors = []

 detector = self._get_detector(method)

 if detector is None:
 raise ValueError(f"不支持的特征检测器: {method}")

 print(f"使用 {method.upper()} 提取特征...")

 for i, img in enumerate(self.images):
 gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

 # 检测关键点和描述符
 kp, des = detector.detectAndCompute(gray, None)

 self.keypoints.append(kp)
 self.descriptors.append(des)

 print(f"图像 {i+1}: 检测到 {len(kp)} 个关键点")

 return self.keypoints, self.descriptors

 def _get_detector(self, method):
 """获取特征检测器"""
 if method == 'sift':
 return self.sift
 elif method == 'surf':
 return self.surf
 elif method == 'orb':
 return self.orb
 else:
 return None

 def match_features_brute_force(self, idx1=0, idx2=1, ratio_test=True, ratio_thresh=0.75):
 """暴力匹配"""
 if len(self.descriptors) < 2:
 raise ValueError("需要至少两张图像的特征")

 des1, des2 = self.descriptors[idx1], self.descriptors[idx2]

 if des1 is None or des2 is None:
 raise ValueError("特征描述符为空")

 print("执行暴力匹配...")

 # KNN匹配
 matches = self.bf_matcher.knnMatch(des1, des2, k=2)

 # 应用比率测试
 good_matches = []
 if ratio_test:
 for m, n in matches:
 if m.distance < ratio_thresh * n.distance:
 good_matches.append(m)
 else:
 good_matches = [m[0] for m in matches]

 self.matches['bf'] = {
 'matches': good_matches,
 'method': 'brute_force',
 'images': (idx1, idx2),
 'total_matches': len(good_matches)
 }

 print(f"暴力匹配找到 {len(good_matches)} 个优质匹配")
 return good_matches

 def match_features_flann(self, idx1=0, idx2=1, ratio_test=True, ratio_thresh=0.75):
 """FLANN匹配"""
 if len(self.descriptors) < 2:
 raise ValueError("需要至少两张图像的特征")

 des1, des2 = self.descriptors[idx1], self.descriptors[idx2]

 if des1 is None or des2 is None:
 raise ValueError("特征描述符为空")

 print("执行FLANN匹配...")

 # FLANN参数
 if des1.dtype == np.float32:
 # SIFT/SURF
 index_params = dict(algorithm=1, trees=5)
 else:
 # ORB
 index_params = dict(algorithm=6, table_number=6, key_size=12, multi_probe_level=1)

 search_params = dict(checks=50)

 flann = cv2.FlannBasedMatcher(index_params, search_params)

 # KNN匹配
 matches = flann.knnMatch(des1, des2, k=2)

 # 应用比率测试
 good_matches = []
 if ratio_test:
 for m, n in matches:
 if m.distance < ratio_thresh * n.distance:
 good_matches.append(m)
 else:
 good_matches = [m[0] for m in matches]

 self.matches['flann'] = {
 'matches': good_matches,
 'method': 'flann',
 'images': (idx1, idx2),
 'total_matches': len(good_matches)
 }

 print(f"FLANN匹配找到 {len(good_matches)} 个优质匹配")
 return good_matches

 def compare_matching_methods(self, idx1=0, idx2=1):
 """比较匹配方法"""
 print("比较不同匹配方法...")

 # 提取特征（使用SIFT）
 self.extract_features('sift')

 # 执行不同匹配方法
 bf_matches = self.match_features_brute_force(idx1, idx2)
 flann_matches = self.match_features_flann(idx1, idx2)

 # 性能比较
 bf_time = self._time_matching(self.match_features_brute_force, idx1, idx2)
 flann_time = self._time_matching(self.match_features_flann, idx1, idx2)

 print(f"\n匹配性能比较:")
 print(f"暴力匹配: {len(bf_matches)} 个匹配, {bf_time:.4f} 秒")
 print(f"FLANN匹配: {len(flann_matches)} 个匹配, {flann_time:.4f} 秒")

 return {
 'bf_matches': len(bf_matches),
 'flann_matches': len(flann_matches),
 'bf_time': bf_time,
 'flann_time': flann_time
 }

 def _time_matching(self, match_func, idx1, idx2):
 """计时匹配函数"""
 start_time = time()
 match_func(idx1, idx2)
 return time() - start_time

 def visualize_matches(self, method='bf', max_matches=50):
 """可视化匹配结果"""
 if method not in self.matches:
 raise ValueError(f"匹配结果 '{method}' 不存在")

 match_data = self.matches[method]
 matches = match_data['matches'][:max_matches]
 idx1, idx2 = match_data['images']

 img1, img2 = self.images[idx1], self.images[idx2]
 kp1, kp2 = self.keypoints[idx1], self.keypoints[idx2]

 # 绘制匹配
 result = cv2.drawMatches(img1, kp1, img2, kp2, matches, None,
 flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)

 # 显示结果
 plt.figure(figsize=(15, 8))
 plt.imshow(result)
 plt.title(f'{method.upper()} 特征匹配结果\n显示前 {len(matches)} 个匹配')
 plt.axis('off')
 plt.show()

 return result

 def visualize_feature_comparison(self):
 """可视化不同特征检测器的比较"""
 if not self.images:
 raise ValueError("请先加载图像")

 methods = []
 if self.sift:
 methods.append('sift')
 if self.surf:
 methods.append('surf')
 methods.append('orb')

 plt.figure(figsize=(15, 5))

 for i, method in enumerate(methods):
 # 提取特征
 detector = self._get_detector(method)
 gray = cv2.cvtColor(self.images[0], cv2.COLOR_RGB2GRAY)
 kp, des = detector.detectAndCompute(gray, None)

 # 绘制关键点
 img_with_kp = cv2.drawKeypoints(self.images[0], kp, None,
 color=(255, 0, 0),
 flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

 plt.subplot(1, len(methods), i+1)
 plt.imshow(img_with_kp)
 plt.title(f'{method.upper()} 特征\n({len(kp)} 个关键点)')
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 def create_test_images(self):
 """创建测试图像对"""
 # 创建基础图像
 img1 = np.ones((300, 400, 3), dtype=np.uint8) * 200
 img2 = img1.copy()

 # 在第一张图像上添加特征
 # 矩形
 cv2.rectangle(img1, (50, 50), (150, 120), (100, 100, 100), -1)
 cv2.rectangle(img1, (250, 80), (350, 150), (120, 120, 120), -1)

 # 圆形
 cv2.circle(img1, (100, 220), 40, (80, 80, 80), -1)
 cv2.circle(img1, (280, 240), 35, (110, 110, 110), -1)

 # 在第二张图像上添加相似的特征（轻微变换）
 # 矩形（轻微移动和缩放）
 cv2.rectangle(img2, (60, 55), (155, 125), (100, 100, 100), -1)
 cv2.rectangle(img2, (255, 85), (355, 155), (120, 120, 120), -1)

 # 圆形（轻微移动）
 cv2.circle(img2, (105, 225), 38, (80, 80, 80), -1)
 cv2.circle(img2, (285, 245), 33, (110, 110, 110), -1)

 # 添加噪声
 noise1 = np.random.normal(0, 3, img1.shape).astype(np.uint8)
 noise2 = np.random.normal(0, 3, img2.shape).astype(np.uint8)
 img1 = cv2.add(img1, noise1)
 img2 = cv2.add(img2, noise2)

 return [img1, img2]

 def demo_feature_matching(self):
 """演示特征匹配功能"""
 print("演示特征匹配功能...")

 # 创建测试图像
 test_images = self.create_test_images()
 cv2.imwrite('match_img1.jpg', cv2.cvtColor(test_images[0], cv2.COLOR_RGB2BGR))
 cv2.imwrite('match_img2.jpg', cv2.cvtColor(test_images[1], cv2.COLOR_RGB2BGR))

 # 加载图像
 self.load_images(['match_img1.jpg', 'match_img2.jpg'])

 # 特征检测器比较
 self.visualize_feature_comparison()

 # 匹配方法比较
 self.extract_features('sift')
 self.match_features_brute_force()
 self.match_features_flann()

 # 可视化匹配结果
 self.visualize_matches('bf')
 self.visualize_matches('flann')

 # 比较性能
 self.compare_matching_methods()

 # 清理临时文件
 for f in ['match_img1.jpg', 'match_img2.jpg']:
 if os.path.exists(f):
 os.remove(f)

 def demo_different_descriptors(self):
 """演示不同描述符的匹配效果"""
 print("演示不同描述符的匹配效果...")

 # 创建测试图像
 test_images = self.create_test_images()
 self.images = test_images

 descriptors = ['sift']
 if self.surf:
 descriptors.append('surf')
 descriptors.append('orb')

 results = {}

 plt.figure(figsize=(15, 5))

 for i, desc in enumerate(descriptors):
 print(f"\n测试 {desc.upper()} 描述符:")

 # 提取特征
 self.extract_features(desc)

 # 暴力匹配
 matches = self.match_features_brute_force()

 # 记录结果
 results[desc] = len(matches)

 # 可视化
 plt.subplot(1, len(descriptors), i+1)
 match_data = self.matches['bf']
 matches_vis = match_data['matches'][:30]  # 只显示前30个
 img1, img2 = self.images[0], self.images[1]
 kp1, kp2 = self.keypoints[0], self.keypoints[1]

 result = cv2.drawMatches(img1, kp1, img2, kp2, matches_vis, None,
 flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
 plt.imshow(result)
 plt.title(f'{desc.upper()} 匹配\n({len(matches)} 个匹配)')
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 # 打印比较结果
 print("\n描述符性能比较:")
 for desc, count in results.items():
 print(f"{desc.upper():<6}: {count} 个匹配")

 def batch_feature_matching(self, image_dir, output_dir, descriptor='sift'):
 """批量特征匹配处理"""
 import glob
 import os

 if not os.path.exists(image_dir):
 raise ValueError(f"输入目录不存在: {image_dir}")

 os.makedirs(output_dir, exist_ok=True)

 # 获取图像文件
 image_files = []
 for ext in ['*.jpg', '*.jpeg', '*.png', '*.bmp']:
 image_files.extend(glob.glob(os.path.join(image_dir, ext)))

 if len(image_files) < 2:
 print("需要至少2张图像进行匹配")
 return

 print(f"找到 {len(image_files)} 张图像，开始批量匹配...")

 # 加载所有图像
 self.load_images(image_files[:10])  # 限制为前10张图像

 # 提取特征
 self.extract_features(descriptor)

 results = []

 # 对每对图像进行匹配
 for i in range(len(self.images)):
 for j in range(i+1, len(self.images)):
 try:
 # 暴力匹配
 matches = self.match_features_brute_force(i, j)

 if len(matches) > 10:  # 只保存有意义的匹配结果
 # 保存匹配可视化
 match_data = self.matches['bf']
 matches_vis = match_data['matches'][:50]
 img1, img2 = self.images[i], self.images[j]
 kp1, kp2 = self.keypoints[i], self.keypoints[j]

 result = cv2.drawMatches(img1, kp1, img2, kp2, matches_vis, None,
 flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)

 output_file = os.path.join(output_dir,
 f'match_{os.path.basename(image_files[i])}_{os.path.basename(image_files[j])}')
 cv2.imwrite(output_file, cv2.cvtColor(result, cv2.COLOR_RGB2BGR))

 results.append({
 'image1': os.path.basename(image_files[i]),
 'image2': os.path.basename(image_files[j]),
 'matches': len(matches),
 'output': output_file
 })

 except Exception as e:
 print(f"匹配 {os.path.basename(image_files[i])} vs {os.path.basename(image_files[j])} 失败: {e}")

 print(f"批量匹配完成，生成 {len(results)} 个匹配结果")
 return results


def main():
 """主函数"""
 print("🔗 特征匹配示例 - 图像特征提取与描述符项目示例")
 print("=" * 50)
 print("展示SIFT/SURF特征提取和暴力匹配/FLANN匹配算法")
 print("=" * 50)

 import argparse
 parser = argparse.ArgumentParser(description='特征匹配示例')
 parser.add_argument('--images', nargs='+', help='输入图像路径（至少2张）')
 parser.add_argument('--demo', choices=['matching', 'descriptors', 'comparison'],
 help='运行演示模式')
 parser.add_argument('--batch', help='批量处理目录')
 parser.add_argument('--output', help='输出目录')
 parser.add_argument('--descriptor', choices=['sift', 'surf', 'orb'],
 default='sift', help='特征描述符')

 args = parser.parse_args()

 matcher = FeatureMatcher()

 try:
 if args.images and len(args.images) >= 2:
 # 处理指定的图像
 matcher.load_images(args.images)
 matcher.extract_features(args.descriptor)
 matcher.match_features_brute_force()
 matcher.match_features_flann()
 matcher.visualize_matches('bf')
 matcher.visualize_matches('flann')

 elif args.demo == 'descriptors':
 # 描述符比较演示
 matcher.demo_different_descriptors()

 elif args.demo == 'comparison':
 # 匹配方法比较演示
 test_images = matcher.create_test_images()
 matcher.load_images(test_images)
 matcher.compare_matching_methods()

 elif args.batch:
 # 批量处理
 output_dir = args.output or 'batch_matching_results'
 results = matcher.batch_feature_matching(args.batch, output_dir, args.descriptor)

 print(f"\n批量处理结果:")
 for result in results[:5]:  # 显示前5个
 print(f"{result['image1']} vs {result['image2']}: {result['matches']} 个匹配")

 else:
 # 默认演示
 print("运行特征匹配演示...")
 matcher.demo_feature_matching()

 except Exception as e:
 print(f"程序运行出错: {e}")

 print("\n使用方法:")
 print("1. 匹配演示: python 06-03-feature_matching.py --demo matching")
 print("2. 描述符比较: python 06-03-feature_matching.py --demo descriptors")
 print("3. 方法比较: python 06-03-feature_matching.py --demo comparison")
 print("4. 处理图像: python 06-03-feature_matching.py --images img1.jpg img2.jpg")
 print("5. 批量匹配: python 06-03-feature_matching.py --batch image_dir --output results_dir")


if __name__ == "__main__":
 main()
