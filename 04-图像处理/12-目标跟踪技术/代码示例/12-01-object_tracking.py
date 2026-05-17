#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
目标跟踪算法 - 图像处理项目示例
展示目标跟踪算法的核心功能和应用

功能特性：
- 目标跟踪算法的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
目标跟踪示例 - 目标检测与跟踪项目示例
展示多种目标跟踪算法：Meanshift、CamShift、多目标跟踪

功能特性：
- Meanshift目标跟踪
- CamShift目标跟踪
- 多目标跟踪实现
- 跟踪器性能评估
- 实时跟踪演示

作者：图像处理魔法学院

from collections import defaultdict
import time
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class ObjectTracker:
 """目标跟踪器"""

 def __init__(self):
 self.trackers = {}
 self.tracker_types = {
 'csrt': cv2.TrackerCSRT_create,
 'kcf': cv2.TrackerKCF_create,
 'mil': cv2.TrackerMIL_create,
 'tld': cv2.TrackerTLD_create,
 'medianflow': cv2.TrackerMedianFlow_create,
 'mosse': cv2.TrackerMOSSE_create
 }

 self.tracking_history = defaultdict(list)
 self.colors = {}

 def add_tracker(self, frame, bbox, tracker_type='kcf', object_id=None):
 """添加跟踪器"""
 if tracker_type not in self.tracker_types:
 raise ValueError(f"不支持的跟踪器类型: {tracker_type}")

 if object_id is None:
 object_id = len(self.trackers)

 # 创建跟踪器
 tracker = self.tracker_types[tracker_type]()

 # 初始化跟踪器
 success = tracker.init(frame, bbox)
 if success:
 self.trackers[object_id] = {
 'tracker': tracker,
 'bbox': bbox,
 'type': tracker_type,
 'active': True,
 'start_time': time.time()
 }
 self.colors[object_id] = self._get_random_color()
 print(f"成功添加 {tracker_type.upper()} 跟踪器 (ID: {object_id})")
 return object_id
 else:
 print(f"跟踪器 {tracker_type.upper()} 初始化失败")
 return None

 def update_trackers(self, frame):
 """更新所有跟踪器"""
 active_trackers = {}

 for object_id, tracker_info in self.trackers.items():
 if not tracker_info['active']:
 continue

 tracker = tracker_info['tracker']
 success, bbox = tracker.update(frame)

 if success:
 tracker_info['bbox'] = bbox
 center = self._get_bbox_center(bbox)
 self.tracking_history[object_id].append(center)
 active_trackers[object_id] = tracker_info
 else:
 tracker_info['active'] = False
 print(f"跟踪器 {object_id} 丢失目标")

 self.trackers = active_trackers
 return active_trackers

 def _get_bbox_center(self, bbox):
 """获取边界框中心点"""
 x, y, w, h = bbox
 return (int(x + w/2), int(y + h/2))

 def _get_random_color(self):
 """获取随机颜色"""
 return (np.random.randint(0, 255),
 np.random.randint(0, 255),
 np.random.randint(0, 255))

 def draw_tracking_results(self, frame):
 """绘制跟踪结果"""
 result = frame.copy()

 for object_id, tracker_info in self.trackers.items():
 if not tracker_info['active']:
 continue

 bbox = tracker_info['bbox']
 color = self.colors[object_id]

 # 绘制边界框
 x, y, w, h = bbox
 cv2.rectangle(result, (x, y), (x+w, y+h), color, 2)

 # 绘制轨迹
 if len(self.tracking_history[object_id]) > 1:
 history = self.tracking_history[object_id][-20:]  # 最近20个点
 for i in range(1, len(history)):
 cv2.line(result, history[i-1], history[i], color, 2)

 # 显示信息
 duration = time.time() - tracker_info['start_time']
 label = f"ID:{object_id} ({tracker_info['type'].upper()}) {duration:.1f}s"
 cv2.putText(result, label, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX,
 0.6, color, 2)

 return result

 def compare_trackers(self, video_path, initial_bbox, tracker_types=None):
 """比较不同跟踪器的性能"""
 if tracker_types is None:
 tracker_types = ['csrt', 'kcf', 'mil', 'mosse']

 cap = cv2.VideoCapture(video_path)
 if not cap.isOpened():
 raise ValueError(f"无法打开视频: {video_path}")

 # 为每种跟踪器创建实例
 trackers = {}
 for tracker_type in tracker_types:
 if tracker_type in self.tracker_types:
 cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # 重置到视频开始
 ret, frame = cap.read()
 if ret:
 tracker_id = self.add_tracker(frame, initial_bbox, tracker_type)
 if tracker_id is not None:
 trackers[tracker_type] = tracker_id

 # 跟踪过程
 frame_count = 0
 results = {tracker_type: [] for tracker_type in trackers.keys()}

 while True:
 ret, frame = cap.read()
 if not ret:
 break

 frame_count += 1

 # 更新跟踪
 active = self.update_trackers(frame)

 # 记录结果
 for tracker_type, tracker_id in trackers.items():
 if tracker_id in active:
 bbox = active[tracker_id]['bbox']
 center = self._get_bbox_center(bbox)
 results[tracker_type].append({
 'frame': frame_count,
 'bbox': bbox,
 'center': center,
 'active': True
 })
 else:
 results[tracker_type].append({
 'frame': frame_count,
 'active': False
 })

 if frame_count >= 100:  # 最多跟踪100帧
 break

 cap.release()

 # 分析结果
 self.analyze_tracking_results(results)
 return results

 def analyze_tracking_results(self, results):
 """分析跟踪结果"""
 print("\n跟踪器性能分析:")
 print("-" * 50)

 for tracker_type, tracking_data in results.items():
 total_frames = len(tracking_data)
 active_frames = sum(1 for d in tracking_data if d['active'])
 success_rate = active_frames / total_frames * 100

 # 计算轨迹稳定性（如果有数据）
 stability = 0
 if active_frames > 1:
 centers = [d['center'] for d in tracking_data if d['active']]
 if len(centers) > 1:
 # 计算相邻帧之间的距离变化
 distances = []
 for i in range(1, len(centers)):
 dist = np.linalg.norm(np.array(centers[i]) - np.array(centers[i-1]))
 distances.append(dist)
 stability = np.std(distances) if distances else 0

 print(f"{tracker_type.upper():<8}: 成功率 {success_rate:>5.1f}%, "
 f"稳定性 {stability:>6.2f}")

 def demo_meanshift_tracking(self):
 """Meanshift跟踪演示"""
 print("演示Meanshift目标跟踪...")

 # 创建测试视频序列
 frames = self._create_test_video_sequence()

 # 选择初始目标区域（第一帧中的矩形）
 initial_bbox = (50, 50, 60, 40)  # x, y, w, h

 # 初始化Meanshift跟踪
 roi = frames[0][initial_bbox[1]:initial_bbox[1]+initial_bbox[3],
 initial_bbox[0]:initial_bbox[0]+initial_bbox[2]]

 # 转换为HSV色彩空间
 hsv_roi = cv2.cvtColor(roi, cv2.COLOR_RGB2HSV)
 mask = cv2.inRange(hsv_roi, np.array((0., 60., 32.)), np.array((180., 255., 255.)))
 roi_hist = cv2.calcHist([hsv_roi], [0], mask, [180], [0, 180])
 cv2.normalize(roi_hist, roi_hist, 0, 255, cv2.NORM_MINMAX)

 # 设置终止条件
 term_crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 1)

 plt.figure(figsize=(15, 8))

 for i, frame in enumerate(frames):
 # 转换为HSV
 hsv = cv2.cvtColor(frame, cv2.COLOR_RGB2HSV)

 # 反向投影
 dst = cv2.calcBackProject([hsv], [0], roi_hist, [0, 180], 1)

 # 应用Meanshift
 ret, initial_bbox = cv2.meanShift(dst, initial_bbox, term_crit)

 # 绘制结果
 result = frame.copy()
 x, y, w, h = initial_bbox
 cv2.rectangle(result, (x, y), (x+w, y+h), (0, 255, 0), 2)
 cv2.putText(result, f"Meanshift Tracking - Frame {i+1}", (20, 40),
 cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

 plt.subplot(2, 4, i+1)
 plt.imshow(result)
 plt.title(f'帧 {i+1}')
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 def demo_camshift_tracking(self):
 """CamShift跟踪演示"""
 print("演示CamShift目标跟踪...")

 frames = self._create_test_video_sequence()
 initial_bbox = (50, 50, 60, 40)

 # 初始化CamShift
 roi = frames[0][initial_bbox[1]:initial_bbox[1]+initial_bbox[3],
 initial_bbox[0]:initial_bbox[0]+initial_bbox[2]]

 hsv_roi = cv2.cvtColor(roi, cv2.COLOR_RGB2HSV)
 mask = cv2.inRange(hsv_roi, np.array((0., 60., 32.)), np.array((180., 255., 255.)))
 roi_hist = cv2.calcHist([hsv_roi], [0], mask, [180], [0, 180])
 cv2.normalize(roi_hist, roi_hist, 0, 255, cv2.NORM_MINMAX)

 term_crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 1)

 plt.figure(figsize=(15, 8))

 track_window = initial_bbox

 for i, frame in enumerate(frames):
 hsv = cv2.cvtColor(frame, cv2.COLOR_RGB2HSV)
 dst = cv2.calcBackProject([hsv], [0], roi_hist, [0, 180], 1)

 # 应用CamShift
 ret, track_window = cv2.CamShift(dst, track_window, term_crit)

 # 绘制结果
 result = frame.copy()

 # CamShift返回旋转矩形
 pts = cv2.boxPoints(ret)
 pts = np.int0(pts)
 cv2.polylines(result, [pts], True, (0, 255, 0), 2)

 # 同时绘制边界框
 x, y, w, h = track_window
 cv2.rectangle(result, (x, y), (x+w, y+h), (255, 0, 0), 2)

 cv2.putText(result, f"CamShift Tracking - Frame {i+1}", (20, 40),
 cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

 plt.subplot(2, 4, i+1)
 plt.imshow(result)
 plt.title(f'帧 {i+1}')
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 def demo_multi_object_tracking(self):
 """多目标跟踪演示"""
 print("演示多目标跟踪...")

 # 创建包含多个运动物体的场景
 frames = self._create_multi_object_sequence()

 # 初始化多个跟踪器
 initial_bboxes = [
 (50, 50, 40, 40), # 目标1
 (200, 60, 35, 35), # 目标2
 (100, 150, 45, 45),  # 目标3
 ]

 # 为每个目标添加跟踪器
 for i, bbox in enumerate(initial_bboxes):
 self.add_tracker(frames[0], bbox, 'kcf', object_id=i+1)

 plt.figure(figsize=(15, 10))

 for i, frame in enumerate(frames):
 # 更新跟踪器
 self.update_trackers(frame)

 # 绘制结果
 result = self.draw_tracking_results(frame)

 cv2.putText(result, f"Multi-Object Tracking - Frame {i+1}", (20, 40),
 cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

 plt.subplot(3, 3, i+1)
 plt.imshow(result)
 plt.title(f'帧 {i+1}')
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 # 显示跟踪统计
 print("\n多目标跟踪统计:")
 for obj_id, history in self.tracking_history.items():
 tracker_info = self.trackers.get(obj_id, {})
 tracker_type = tracker_info.get('type', 'unknown')
 print(f"目标 {obj_id} ({tracker_type}): {len(history)} 帧轨迹")

 def _create_test_video_sequence(self):
 """创建测试视频序列"""
 base_frame = np.ones((250, 350, 3), dtype=np.uint8) * 200

 # 添加背景元素
 cv2.rectangle(base_frame, (20, 20), (330, 230), (180, 180, 180), 2)
 cv2.circle(base_frame, (100, 200), 30, (150, 150, 150), -1)

 frames = []
 for i in range(8):
 frame = base_frame.copy()

 # 移动的目标（模拟）
 offset_x = i * 8
 offset_y = i * 3

 # 绘制移动物体
 cv2.rectangle(frame, (50 + offset_x, 50 + offset_y),
 (110 + offset_x, 90 + offset_y), (100, 100, 255), -1)

 # 添加一些噪声
 noise = np.random.normal(0, 2, frame.shape).astype(np.uint8)
 frame = cv2.add(frame, noise)

 frames.append(frame)

 return frames

 def _create_multi_object_sequence(self):
 """创建多目标测试序列"""
 base_frame = np.ones((300, 400, 3), dtype=np.uint8) * 220

 frames = []
 for i in range(9):
 frame = base_frame.copy()

 # 目标1：水平移动
 x1 = 50 + i * 6
 cv2.rectangle(frame, (x1, 50), (x1+40, 90), (255, 100, 100), -1)

 # 目标2：斜向移动
 x2 = 200 + i * 4
 y2 = 60 + i * 2
 cv2.rectangle(frame, (x2, y2), (x2+35, y2+35), (100, 255, 100), -1)

 # 目标3：垂直移动
 y3 = 150 + i * 5
 cv2.rectangle(frame, (100, y3), (145, y3+45), (100, 100, 255), -1)

 frames.append(frame)

 return frames

 def interactive_tracking_demo(self):
 """交互式跟踪演示"""
 print("启动交互式目标跟踪演示...")
 print("在图像上选择目标区域，然后观看跟踪效果")

 # 创建测试图像
 test_image = self._create_test_video_sequence()[0]

 # 这里可以添加鼠标选择ROI的功能
 # 为了简化，使用预定义的ROI
 initial_bbox = (50, 50, 60, 40)

 # 初始化跟踪器
 self.add_tracker(test_image, initial_bbox, 'kcf')

 # 模拟跟踪过程
 frames = self._create_test_video_sequence()

 plt.figure(figsize=(15, 8))

 for i, frame in enumerate(frames):
 self.update_trackers(frame)
 result = self.draw_tracking_results(frame)

 plt.subplot(2, 4, i+1)
 plt.imshow(result)
 plt.title(f'跟踪帧 {i+1}')
 plt.axis('off')

 plt.tight_layout()
 plt.show()


def main():
 """主函数"""
 print("  目标跟踪示例 - 目标检测与跟踪项目示例")
 print("=" * 50)
 print("展示多种目标跟踪算法：Meanshift、CamShift、多目标跟踪")
 print("=" * 50)

 import argparse
 parser = argparse.ArgumentParser(description='目标跟踪示例')
 parser.add_argument('--demo', choices=['meanshift', 'camshift', 'multi', 'interactive'],
 help='运行演示模式')
 parser.add_argument('--video', help='输入视频文件路径')
 parser.add_argument('--bbox', nargs=4, type=int,
 metavar=('X', 'Y', 'W', 'H'), help='初始目标边界框 (x y w h)')

 args = parser.parse_args()

 tracker = ObjectTracker()

 try:
 if args.demo == 'meanshift':
 tracker.demo_meanshift_tracking()

 elif args.demo == 'camshift':
 tracker.demo_camshift_tracking()

 elif args.demo == 'multi':
 tracker.demo_multi_object_tracking()

 elif args.demo == 'interactive':
 tracker.interactive_tracking_demo()

 elif args.video and args.bbox:
 # 处理视频文件
 results = tracker.compare_trackers(args.video, tuple(args.bbox))
 print("跟踪完成！")

 else:
 # 默认演示
 print("运行多目标跟踪演示...")
 tracker.demo_multi_object_tracking()

 except Exception as e:
 print(f"程序运行出错: {e}")

 print("\n使用方法:")
 print("1. Meanshift演示: python 07-02-object_tracking.py --demo meanshift")
 print("2. CamShift演示: python 07-02-object_tracking.py --demo camshift")
 print("3. 多目标演示: python 07-02-object_tracking.py --demo multi")
 print("4. 视频跟踪: python 07-02-object_tracking.py --video video.mp4 --bbox 100 100 50 50")


if __name__ == "__main__":
 main()
