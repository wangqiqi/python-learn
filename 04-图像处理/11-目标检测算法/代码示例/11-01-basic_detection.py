#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
基础目标检测 - 图像处理项目示例
展示基础目标检测的核心功能和应用

功能特性：
- 基础目标检测的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


目标检测与跟踪示例代码
本文件包含了Haar级联检测、Meanshift跟踪、多目标跟踪、YOLO目标检测等示例代码

import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


def haarcascade_face_detection():
 """Haar级联人脸检测示例"""
 print("运行Haar级联人脸检测示例...")
 
 # 加载Haar级联分类器
 face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
 eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
 
 # 创建一个简单的测试图像（使用OpenCV的摄像头获取）
 # 注意：在实际使用时，你可以替换为自己的图像路径
 cap = cv2.VideoCapture(0)
 ret, img = cap.read()
 cap.release()
 
 # 如果无法获取摄像头图像，创建一个测试图像
 if not ret:
 img = np.zeros((480, 640, 3), dtype=np.uint8)
 # 绘制一些简单的人脸形状供检测
 cv2.ellipse(img, (320, 240), (100, 130), 0, 0, 360, (255, 255, 255), -1)
 cv2.circle(img, (280, 210), 20, (0, 0, 0), -1)
 cv2.circle(img, (360, 210), 20, (0, 0, 0), -1)
 cv2.ellipse(img, (320, 270), (40, 20), 0, 0, 360, (0, 0, 0), -1)
 
 gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
 
 # 检测人脸
 faces = face_cascade.detectMultiScale(gray, 1.3, 5)
 
 # 在图像上标记人脸和眼睛
 for (x, y, w, h) in faces:
 cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
 roi_gray = gray[y:y+h, x:x+w]
 roi_color = img[y:y+h, x:x+w]
 eyes = eye_cascade.detectMultiScale(roi_gray)
 for (ex, ey, ew, eh) in eyes:
 cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)
 
 # 显示结果
 plt.figure(figsize=(10, 8))
 plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
 plt.title('人脸和眼睛检测结果')
 plt.axis('off')
 plt.show()


def meanshift_tracking():
 """Meanshift目标跟踪示例"""
 print("运行Meanshift目标跟踪示例...")
 
 # 创建一个简单的测试视频模拟
 # 注意：在实际使用时，你可以使用摄像头或视频文件
 
 # 创建第一帧
 frame1 = np.zeros((480, 640, 3), dtype=np.uint8)
 # 在第一帧中绘制一个彩色物体
 cv2.rectangle(frame1, (200, 150), (300, 250), (0, 0, 255), -1)  # 红色矩形
 
 # 选择跟踪区域
 r, h, c, w = 150, 100, 200, 100
 track_window = (c, r, w, h)
 
 # 提取ROI并计算直方图
 roi = frame1[r:r+h, c:c+w]
 hsv_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
 mask = cv2.inRange(hsv_roi, np.array((0., 60., 32.)), np.array((180., 255., 255.)))
 roi_hist = cv2.calcHist([hsv_roi], [0], mask, [180], [0, 180])
 cv2.normalize(roi_hist, roi_hist, 0, 255, cv2.NORM_MINMAX)
 
 # 设置终止条件
 term_crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 1)
 
 # 创建一个序列帧来模拟运动
 frames = []
 for i in range(20):
 frame = np.zeros((480, 640, 3), dtype=np.uint8)
 # 移动矩形（从左到右）
 x_pos = 200 + i * 5
 cv2.rectangle(frame, (x_pos, 150), (x_pos+100, 250), (0, 0, 255), -1)
 frames.append(frame)
 
 # 模拟跟踪过程
 plt.figure(figsize=(15, 10))
 
 for i, frame in enumerate(frames[:5]):  # 只显示前5帧结果
 hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
 dst = cv2.calcBackProject([hsv], [0], roi_hist, [0, 180], 1)
 
 # 应用meanshift获取新位置
 ret, track_window = cv2.meanShift(dst, track_window, term_crit)
 
 # 在图像上绘制跟踪窗口
 x, y, w, h = track_window
 img2 = cv2.rectangle(frame.copy(), (x, y), (x+w, y+h), 255, 2)
 
 plt.subplot(2, 3, i+1)
 plt.imshow(cv2.cvtColor(img2, cv2.COLOR_BGR2RGB))
 plt.title(f'Meanshift跟踪 - 帧 {i+1}')
 plt.axis('off')
 
 plt.tight_layout()
 plt.show()


def multi_object_tracking():
 """多目标跟踪示例"""
 print("运行多目标跟踪示例...")
 
 # 创建一个简单的测试场景
 frame = np.zeros((480, 640, 3), dtype=np.uint8)
 
 # 绘制几个不同颜色的物体
 cv2.rectangle(frame, (100, 150), (200, 250), (0, 0, 255), -1)  # 红色矩形
 cv2.circle(frame, (350, 200), 50, (0, 255, 0), -1)  # 绿色圆形
 cv2.ellipse(frame, (500, 250), (60, 30), 0, 0, 360, (255, 0, 0), -1)  # 蓝色椭圆
 
 # 创建跟踪器
 tracker = cv2.legacy.MultiTracker_create()
 
 # 添加跟踪对象
 # 手动定义ROI
 bboxes = [(100, 150, 100, 100), (300, 150, 100, 100), (440, 220, 120, 60)]
 colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]
 
 for bbox in bboxes:
 tracker.add(cv2.legacy.TrackerKCF_create(), frame, bbox)
 
 # 创建一个序列帧来模拟运动
 frames = []
 for i in range(20):
 new_frame = np.zeros((480, 640, 3), dtype=np.uint8)
 # 移动对象
 x1 = 100 + i * 3
 x2 = 300 + i * 2
 x3 = 440 + i * 1
 
 cv2.rectangle(new_frame, (x1, 150), (x1+100, 250), (0, 0, 255), -1)
 cv2.circle(new_frame, (x2+50, 200), 50, (0, 255, 0), -1)
 cv2.ellipse(new_frame, (x3+60, 250), (60, 30), 0, 0, 360, (255, 0, 0), -1)
 frames.append(new_frame)
 
 # 模拟跟踪过程
 plt.figure(figsize=(15, 10))
 
 for i, frame in enumerate(frames[:5]):  # 只显示前5帧结果
 # 更新跟踪器
 success, boxes = tracker.update(frame)
 
 # 绘制跟踪框
 tracked_frame = frame.copy()
 for j, box in enumerate(boxes):
 (x, y, w, h) = [int(v) for v in box]
 cv2.rectangle(tracked_frame, (x, y), (x + w, y + h), colors[j], 2)
 
 plt.subplot(2, 3, i+1)
 plt.imshow(cv2.cvtColor(tracked_frame, cv2.COLOR_BGR2RGB))
 plt.title(f'多目标跟踪 - 帧 {i+1}')
 plt.axis('off')
 
 plt.tight_layout()
 plt.show()


def realtime_object_tracking():
 """实时目标跟踪示例"""
 print("运行实时目标跟踪示例...")
 print("注意：此示例在实际运行时需要摄像头")
 
 # 创建一个模拟的演示
 # 选择跟踪器类型
 tracker_types = ['BOOSTING', 'MIL', 'KCF', 'TLD', 'MEDIANFLOW', 'GOTURN', 'MOSSE', 'CSRT']
 tracker_type = tracker_types[2]  # 使用KCF跟踪器
 
 # 创建一个简单的测试场景
 frame = np.zeros((480, 640, 3), dtype=np.uint8)
 
 # 绘制一个移动的物体
 cv2.rectangle(frame, (200, 150), (300, 250), (0, 0, 255), -1)  # 红色矩形
 
 # 定义ROI
 bbox = (200, 150, 100, 100)
 
 # 创建跟踪器
 if tracker_type == 'BOOSTING':
 tracker = cv2.legacy.TrackerBoosting_create()
 elif tracker_type == 'MIL':
 tracker = cv2.legacy.TrackerMIL_create()
 elif tracker_type == 'KCF':
 tracker = cv2.legacy.TrackerKCF_create()
 elif tracker_type == 'TLD':
 tracker = cv2.legacy.TrackerTLD_create()
 elif tracker_type == 'MEDIANFLOW':
 tracker = cv2.legacy.TrackerMedianFlow_create()
 elif tracker_type == 'GOTURN':
 tracker = cv2.legacy.TrackerGOTURN_create()
 elif tracker_type == 'MOSSE':
 tracker = cv2.legacy.TrackerMOSSE_create()
 elif tracker_type == 'CSRT':
 tracker = cv2.legacy.TrackerCSRT_create()
 
 # 初始化跟踪器
 tracker.init(frame, bbox)
 
 # 创建一个序列帧来模拟运动
 frames = []
 for i in range(20):
 new_frame = np.zeros((480, 640, 3), dtype=np.uint8)
 # 移动矩形（从左到右）
 x_pos = 200 + i * 5
 cv2.rectangle(new_frame, (x_pos, 150), (x_pos+100, 250), (0, 0, 255), -1)
 frames.append(new_frame)
 
 # 模拟跟踪过程
 plt.figure(figsize=(15, 10))
 
 for i, frame in enumerate(frames[:5]):  # 只显示前5帧结果
 # 更新跟踪器
 success, bbox = tracker.update(frame)
 
 # 绘制跟踪框
 tracked_frame = frame.copy()
 if success:
 # 跟踪成功
 p1 = (int(bbox[0]), int(bbox[1]))
 p2 = (int(bbox[0] + bbox[2]), int(bbox[1] + bbox[3]))
 cv2.rectangle(tracked_frame, p1, p2, (255, 0, 0), 2, 1)
 cv2.putText(tracked_frame, "跟踪成功", (100, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2)
 else:
 # 跟踪失败
 cv2.putText(tracked_frame, "跟踪失败", (100, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 255), 2)
 
 # 显示跟踪器类型
 cv2.putText(tracked_frame, tracker_type + " 跟踪", (100, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (50, 170, 50), 2)
 
 plt.subplot(2, 3, i+1)
 plt.imshow(cv2.cvtColor(tracked_frame, cv2.COLOR_BGR2RGB))
 plt.title(f'实时目标跟踪 - 帧 {i+1}')
 plt.axis('off')
 
 plt.tight_layout()
 plt.show()


def yolo_like_detection():
 """简化版YOLO目标检测示例"""
 print("运行简化版目标检测示例...")
 
 # 创建一个简单的测试场景
 img = np.zeros((480, 640, 3), dtype=np.uint8)
 
 # 绘制一些简单的对象
 cv2.rectangle(img, (100, 150), (200, 300), (255, 0, 0), -1)  # 蓝色矩形（模拟汽车）
 cv2.rectangle(img, (300, 100), (350, 250), (0, 255, 0), -1)  # 绿色矩形（模拟行人）
 cv2.circle(img, (500, 200), 40, (0, 0, 255), -1)  # 红色圆形（模拟球）
 
 # 简化版目标检测（手动标注）
 # 在实际应用中，这里会使用真实的YOLO模型
 objects = [
 {'label': '汽车', 'bbox': (100, 150, 100, 150), 'confidence': 0.92, 'color': (255, 0, 0)},
 {'label': '行人', 'bbox': (300, 100, 50, 150), 'confidence': 0.88, 'color': (0, 255, 0)},
 {'label': '球', 'bbox': (460, 160, 80, 80), 'confidence': 0.95, 'color': (0, 0, 255)}
 ]
 
 # 绘制检测结果
 font = cv2.FONT_HERSHEY_SIMPLEX
 for obj in objects:
 x, y, w, h = obj['bbox']
 label = obj['label']
 confidence = obj['confidence']
 color = obj['color']
 
 # 绘制边界框
 cv2.rectangle(img, (x, y), (x + w, y + h), color, 2)
 
 # 添加标签和置信度
 text = f'{label} {confidence:.2f}'
 cv2.putText(img, text, (x, y - 10), font, 0.5, color, 2)
 
 # 显示结果
 plt.figure(figsize=(10, 8))
 plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
 plt.title('简化版目标检测结果')
 plt.axis('off')
 plt.show()

 print("注意：完整的YOLO检测需要下载预训练模型权重和配置文件")
 print("1. 下载YOLOv3权重：https://pjreddie.com/media/files/yolov3.weights")
 print("2. 下载配置文件：https://github.com/pjreddie/darknet/blob/master/cfg/yolov3.cfg")
 print("3. 下载类别名称文件：https://github.com/pjreddie/darknet/blob/master/data/coco.names")


def object_tracker_comparison():
 """不同目标跟踪算法对比"""
 print("运行不同目标跟踪算法对比示例...")
 
 # 创建一个简单的测试场景
 frame = np.zeros((480, 640, 3), dtype=np.uint8)
 
 # 绘制一个移动的物体
 cv2.rectangle(frame, (200, 150), (300, 250), (0, 0, 255), -1)  # 红色矩形
 
 # 定义ROI
 bbox = (200, 150, 100, 100)
 
 # 选择几种跟踪器进行比较
 tracker_types = ['KCF', 'CSRT', 'MOSSE', 'MIL']
 trackers = []
 
 # 创建跟踪器
 for type_name in tracker_types:
 if type_name == 'KCF':
 trackers.append((type_name, cv2.legacy.TrackerKCF_create()))
 elif type_name == 'CSRT':
 trackers.append((type_name, cv2.legacy.TrackerCSRT_create()))
 elif type_name == 'MOSSE':
 trackers.append((type_name, cv2.legacy.TrackerMOSSE_create()))
 elif type_name == 'MIL':
 trackers.append((type_name, cv2.legacy.TrackerMIL_create()))
 
 # 初始化所有跟踪器
 for name, tracker in trackers:
 tracker.init(frame, bbox)
 
 # 创建一个序列帧来模拟运动和一些干扰
 frames = []
 for i in range(20):
 new_frame = np.zeros((480, 640, 3), dtype=np.uint8)
 # 移动矩形（从左到右，带一些上下移动）
 x_pos = 200 + i * 5
 y_pos = 150 + int(10 * np.sin(i/3))  # 小幅度上下摆动
 cv2.rectangle(new_frame, (x_pos, y_pos), (x_pos+100, y_pos+100), (0, 0, 255), -1)
 
 # 在第10帧添加一个干扰物
 if i > 10:
 cv2.rectangle(new_frame, (x_pos-50, y_pos+30), (x_pos, y_pos+80), (0, 255, 0), -1)
 
 frames.append(new_frame)
 
 # 比较不同跟踪器的性能
 plt.figure(figsize=(15, 15))
 
 # 只显示第1、5、10、15帧的结果
 display_frames = [0, 4, 9, 14]
 
 for frame_idx, i in enumerate(display_frames):
 frame = frames[i]
 
 for tracker_idx, (name, tracker) in enumerate(trackers):
 # 更新跟踪器
 success, bbox = tracker.update(frame)
 
 # 绘制跟踪结果
 result_frame = frame.copy()
 if success:
 p1 = (int(bbox[0]), int(bbox[1]))
 p2 = (int(bbox[0] + bbox[2]), int(bbox[1] + bbox[3]))
 cv2.rectangle(result_frame, p1, p2, (255, 0, 0), 2, 1)
 cv2.putText(result_frame, "跟踪成功", (100, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
 else:
 cv2.putText(result_frame, "跟踪失败", (100, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
 
 cv2.putText(result_frame, name, (100, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (50, 170, 50), 1)
 
 # 绘制子图
 plt.subplot(len(display_frames), len(trackers), frame_idx * len(trackers) + tracker_idx + 1)
 plt.imshow(cv2.cvtColor(result_frame, cv2.COLOR_BGR2RGB))
 plt.title(f'{name} - 帧 {i+1}')
 plt.axis('off')
 
 plt.tight_layout()
 plt.show()
 
 print("跟踪算法比较总结：")
 print("- KCF：速度快，准确率较高，适合实时应用")
 print("- CSRT：精度最高，但速度较慢")
 print("- MOSSE：速度最快，但精度较低")
 print("- MIL：稳定性好，但速度较慢")


def main():
 """主函数，运行所有目标检测与跟踪示例"""
 print("=== 目标检测与跟踪示例 ===")
 
 # 运行各个示例
 haarcascade_face_detection()
 meanshift_tracking()
 multi_object_tracking()
 realtime_object_tracking()
 yolo_like_detection()
 object_tracker_comparison()
 
 print("所有示例运行完毕！")


if __name__ == "__main__":
 main()
