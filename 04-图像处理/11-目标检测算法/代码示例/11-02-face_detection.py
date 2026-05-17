#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
人脸检测与识别 - 图像处理项目示例
展示人脸检测与识别的核心功能和应用

功能特性：
- 人脸检测与识别的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
人脸检测示例 - 目标检测与跟踪项目示例
展示Haar级联分类器的人脸检测和识别功能

功能特性：
- Haar级联分类器人脸检测
- 眼睛和微笑检测
- 多尺度人脸检测
- 实时人脸检测
- 检测参数调优

作者：图像处理魔法学院

import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class FaceDetector:
 """人脸检测器"""

 def __init__(self):
 # 加载预训练的Haar级联分类器
 try:
 self.face_cascade = cv2.CascadeClassifier(
 cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
 self.eye_cascade = cv2.CascadeClassifier(
 cv2.data.haarcascades + 'haarcascade_eye.xml')
 self.smile_cascade = cv2.CascadeClassifier(
 cv2.data.haarcascades + 'haarcascade_smile.xml')

 print("Haar级联分类器加载成功")
 except:
 print("警告: 无法加载Haar级联分类器")
 self.face_cascade = None
 self.eye_cascade = None
 self.smile_cascade = None

 # 检测参数
 self.scale_factor = 1.1
 self.min_neighbors = 5
 self.min_size = (30, 30)

 # 检测结果
 self.detection_results = []

 def load_image(self, image_path):
 """加载图像"""
 if isinstance(image_path, str):
 self.image = cv2.imread(image_path)
 if self.image is None:
 raise ValueError(f"无法读取图像: {image_path}")
 self.image = cv2.cvtColor(self.image, cv2.COLOR_BGR2RGB)
 else:
 self.image = image_path

 return self.image

 def detect_faces(self, image=None, draw_results=True):
 """检测人脸"""
 if image is None:
 image = self.image

 if self.face_cascade is None:
 print("人脸级联分类器未加载")
 return []

 # 转换为灰度图
 gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

 # 检测人脸
 faces = self.face_cascade.detectMultiScale(
 gray,
 scaleFactor=self.scale_factor,
 minNeighbors=self.min_neighbors,
 minSize=self.min_size
 )

 self.detection_results = []

 for (x, y, w, h) in faces:
 face_info = {
 'bbox': (x, y, w, h),
 'center': (x + w//2, y + h//2),
 'size': (w, h),
 'confidence': 1.0  # Haar分类器没有置信度
 }

 # 检测眼睛
 face_roi_gray = gray[y:y+h, x:x+w]
 eyes = self.detect_eyes(face_roi_gray, (x, y))
 face_info['eyes'] = eyes

 # 检测微笑
 smile = self.detect_smile(face_roi_gray, (x, y))
 face_info['smile'] = smile

 self.detection_results.append(face_info)

 # 绘制结果
 if draw_results:
 self.draw_face_detection(image, face_info)

 return self.detection_results

 def detect_eyes(self, face_roi, offset):
 """检测人脸区域中的眼睛"""
 if self.eye_cascade is None:
 return []

 eyes = self.eye_cascade.detectMultiScale(
 face_roi,
 scaleFactor=1.1,
 minNeighbors=3,
 minSize=(20, 20)
 )

 # 转换为全局坐标
 eye_positions = []
 for (ex, ey, ew, eh) in eyes:
 global_eye = (offset[0] + ex, offset[1] + ey, ew, eh)
 eye_positions.append(global_eye)

 return eye_positions

 def detect_smile(self, face_roi, offset):
 """检测人脸区域中的微笑"""
 if self.smile_cascade is None:
 return []

 smiles = self.smile_cascade.detectMultiScale(
 face_roi,
 scaleFactor=1.8,
 minNeighbors=20,
 minSize=(25, 25)
 )

 # 转换为全局坐标
 smile_positions = []
 for (sx, sy, sw, sh) in smiles:
 global_smile = (offset[0] + sx, offset[1] + sy, sw, sh)
 smile_positions.append(global_smile)

 return smile_positions

 def draw_face_detection(self, image, face_info):
 """绘制人脸检测结果"""
 x, y, w, h = face_info['bbox']

 # 绘制人脸框
 cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)

 # 绘制眼睛
 for (ex, ey, ew, eh) in face_info['eyes']:
 cv2.rectangle(image, (ex, ey), (ex+ew, ey+eh), (255, 0, 0), 2)

 # 绘制微笑
 for (sx, sy, sw, sh) in face_info['smile']:
 cv2.rectangle(image, (sx, sy), (sx+sw, sy+sh), (0, 0, 255), 2)

 # 添加标签
 label = f"Face ({w}x{h})"
 cv2.putText(image, label, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX,
 0.7, (0, 255, 0), 2)

 def analyze_detection_results(self):
 """分析检测结果"""
 if not self.detection_results:
 return {}

 total_faces = len(self.detection_results)

 # 统计眼睛和微笑检测
 total_eyes = sum(len(face['eyes']) for face in self.detection_results)
 total_smiles = sum(len(face['smile']) for face in self.detection_results)

 # 统计人脸尺寸分布
 face_sizes = [face['size'][0] * face['size'][1] for face in self.detection_results]
 avg_face_size = np.mean(face_sizes)
 face_size_std = np.std(face_sizes)

 analysis = {
 'total_faces': total_faces,
 'total_eyes': total_eyes,
 'total_smiles': total_smiles,
 'avg_face_size': avg_face_size,
 'face_size_std': face_size_std,
 'eyes_per_face': total_eyes / total_faces if total_faces > 0 else 0,
 'smiles_per_face': total_smiles / total_faces if total_faces > 0 else 0
 }

 return analysis

 def visualize_detection(self, figsize=(15, 8)):
 """可视化检测结果"""
 if not hasattr(self, 'image') or self.image is None:
 print("没有图像可显示")
 return

 plt.figure(figsize=figsize)

 # 显示检测结果
 plt.subplot(2, 3, 1)
 display_image = self.image.copy()
 plt.imshow(display_image)
 plt.title(f'人脸检测结果\n({len(self.detection_results)} 个人脸)')
 plt.axis('off')

 # 人脸尺寸分布
 if self.detection_results:
 plt.subplot(2, 3, 2)
 face_sizes = [face['size'][0] * face['size'][1] for face in self.detection_results]
 plt.hist(face_sizes, bins=10, alpha=0.7, color='blue', edgecolor='black')
 plt.title('人脸尺寸分布')
 plt.xlabel('面积 (像素)')
 plt.ylabel('数量')

 # 眼睛检测统计
 plt.subplot(2, 3, 3)
 eye_counts = [len(face['eyes']) for face in self.detection_results]
 unique_counts, counts = np.unique(eye_counts, return_counts=True)
 plt.bar(unique_counts, counts, alpha=0.7, color='green', edgecolor='black')
 plt.title('每人脸眼睛数量分布')
 plt.xlabel('眼睛数量')
 plt.ylabel('人脸数量')

 # 微笑检测统计
 plt.subplot(2, 3, 4)
 smile_counts = [len(face['smile']) for face in self.detection_results]
 unique_counts, counts = np.unique(smile_counts, return_counts=True)
 plt.bar(unique_counts, counts, alpha=0.7, color='orange', edgecolor='black')
 plt.title('每人脸微笑数量分布')
 plt.xlabel('微笑数量')
 plt.ylabel('人脸数量')

 # 检测结果详细信息
 plt.subplot(2, 3, (5, 6))
 plt.axis('off')

 if self.detection_results:
 analysis = self.analyze_detection_results()
 info_text = "人脸检测分析报告:\n\n"
 info_text += f"检测到人脸: {analysis['total_faces']} 个\n"
 info_text += f"检测到眼睛: {analysis['total_eyes']} 个\n"
 info_text += f"检测到微笑: {analysis['total_smiles']} 个\n"
 info_text += ".1f"
 info_text += ".1f"
 info_text += ".2f"

 plt.text(0.05, 0.95, info_text, fontsize=10, verticalalignment='top',
 fontfamily='monospace',
 bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue"))

 plt.tight_layout()
 plt.show()

 def create_test_image(self):
 """创建测试图像"""
 # 创建一个模拟的场景
 img = np.ones((400, 600, 3), dtype=np.uint8) * 220

 # 添加一些背景元素
 cv2.rectangle(img, (50, 50), (550, 350), (200, 200, 200), 2)

 # 添加模拟的人脸（椭圆形状）
 # 人脸1
 cv2.ellipse(img, (150, 150), (40, 50), 0, 0, 360, (180, 150, 120), -1)
 # 眼睛
 cv2.circle(img, (135, 140), 5, (50, 50, 50), -1)
 cv2.circle(img, (165, 140), 5, (50, 50, 50), -1)
 # 嘴巴（微笑）
 cv2.ellipse(img, (150, 170), (15, 5), 0, 0, 180, (100, 100, 100), -1)

 # 人脸2
 cv2.ellipse(img, (400, 200), (35, 45), 0, 0, 360, (190, 160, 130), -1)
 # 眼睛
 cv2.circle(img, (385, 190), 4, (60, 60, 60), -1)
 cv2.circle(img, (415, 190), 4, (60, 60, 60), -1)

 # 添加一些噪声和纹理
 noise = np.random.normal(0, 5, img.shape).astype(np.uint8)
 img = cv2.add(img, noise)

 return img

 def demo_face_detection(self):
 """演示人脸检测功能"""
 print("演示人脸检测功能...")

 # 创建测试图像
 test_img = self.create_test_image()
 cv2.imwrite('face_detection_test.jpg', cv2.cvtColor(test_img, cv2.COLOR_RGB2BGR))

 # 加载图像
 self.load_image('face_detection_test.jpg')

 # 检测人脸
 faces = self.detect_faces()

 print(f"检测到 {len(faces)} 个人脸")

 # 可视化结果
 self.visualize_detection()

 # 分析结果
 analysis = self.analyze_detection_results()
 print("\n检测分析结果:")
 for key, value in analysis.items():
 if isinstance(value, float):
 print(".3f")
 else:
 print(f"  {key}: {value}")

 # 清理临时文件
 if os.path.exists('face_detection_test.jpg'):
 os.remove('face_detection_test.jpg')

 def demo_parameter_tuning(self):
 """演示参数调优"""
 print("演示参数调优...")

 test_img = self.create_test_image()
 self.image = test_img

 # 测试不同的参数设置
 param_sets = [
 {'scale_factor': 1.05, 'min_neighbors': 3, 'name': '灵敏模式'},
 {'scale_factor': 1.1, 'min_neighbors': 5, 'name': '标准模式'},
 {'scale_factor': 1.2, 'min_neighbors': 8, 'name': '严格模式'},
 ]

 results = []

 plt.figure(figsize=(15, 5))

 for i, params in enumerate(param_sets):
 # 设置参数
 self.scale_factor = params['scale_factor']
 self.min_neighbors = params['min_neighbors']

 # 检测
 faces = self.detect_faces(draw_results=False)

 results.append({
 'name': params['name'],
 'faces': len(faces),
 'params': params
 })

 # 显示结果
 plt.subplot(1, 3, i+1)
 display_img = self.image.copy()
 for face in faces:
 x, y, w, h = face['bbox']
 cv2.rectangle(display_img, (x, y), (x+w, y+h), (0, 255, 0), 2)

 plt.imshow(display_img)
 plt.title(f"{params['name']}\n检测到 {len(faces)} 个人脸")
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 # 打印参数比较
 print("\n参数调优结果:")
 for result in results:
 print(f"{result['name']}: {result['faces']} 个人脸 "
 f"(scale_factor={result['params']['scale_factor']}, "
 f"min_neighbors={result['params']['min_neighbors']})")

 def real_time_detection_demo(self):
 """实时检测演示"""
 print("启动实时人脸检测演示...")
 print("按 'q' 退出程序")

 # 打开摄像头
 cap = cv2.VideoCapture(0)

 if not cap.isOpened():
 print("无法打开摄像头")
 return

 frame_count = 0
 detection_history = []

 while True:
 ret, frame = cap.read()
 if not ret:
 break

 frame_count += 1

 # 转换为RGB
 frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

 # 每隔几帧检测一次，避免性能问题
 if frame_count % 5 == 0:
 self.image = frame_rgb
 faces = self.detect_faces(draw_results=True)
 detection_history.append(len(faces))

 # 只保留最近10次的检测结果
 if len(detection_history) > 10:
 detection_history.pop(0)

 # 显示统计信息
 avg_detections = np.mean(detection_history) if detection_history else 0
 cv2.putText(frame_rgb, f"平均检测: {avg_detections:.1f} 人脸",
 (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

 # 显示结果
 cv2.imshow('实时人脸检测', cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR))

 # 按 'q' 退出
 if cv2.waitKey(1) & 0xFF == ord('q'):
 break

 cap.release()
 cv2.destroyAllWindows()

 print("实时检测演示结束")


def main():
 """主函数"""
 print("👤 人脸检测示例 - 目标检测与跟踪项目示例")
 print("=" * 50)
 print("展示Haar级联分类器的人脸检测和识别功能")
 print("=" * 50)

 import argparse
 parser = argparse.ArgumentParser(description='人脸检测示例')
 parser.add_argument('--image', help='输入图像路径')
 parser.add_argument('--demo', choices=['detection', 'tuning', 'realtime'],
 help='运行演示模式')

 args = parser.parse_args()

 detector = FaceDetector()

 try:
 if args.image:
 # 处理指定图像
 detector.load_image(args.image)
 detector.detect_faces()
 detector.visualize_detection()

 elif args.demo == 'tuning':
 # 参数调优演示
 detector.demo_parameter_tuning()

 elif args.demo == 'realtime':
 # 实时检测演示
 detector.real_time_detection_demo()

 else:
 # 默认演示
 print("运行人脸检测演示...")
 detector.demo_face_detection()

 except Exception as e:
 print(f"程序运行出错: {e}")

 print("\n使用方法:")
 print("1. 检测演示: python 07-03-face_detection.py --demo detection")
 print("2. 参数调优: python 07-03-face_detection.py --demo tuning")
 print("3. 实时检测: python 07-03-face_detection.py --demo realtime")
 print("4. 处理图像: python 07-03-face_detection.py --image image.jpg")


if __name__ == "__main__":
 main()
