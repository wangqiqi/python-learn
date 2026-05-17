#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
实时视觉处理系统 - 综合项目实战示例
整合实时图像处理技术：视频流处理 → 多目标跟踪 → 实时分析 → 性能优化

功能特性：
- 实时视频流处理
- 多目标检测和跟踪
- 实时性能监控
- 智能报警系统

作者：图像处理魔法学院
"""

import cv2
import numpy as np
import time
import threading
from queue import Queue
import matplotlib.pyplot as plt
from collections import deque

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class PerformanceMonitor:
    """性能监控器"""

    def __init__(self, window_size=100):
        self.fps_history = deque(maxlen=window_size)
        self.processing_times = deque(maxlen=window_size)
        self.memory_usage = deque(maxlen=window_size)

    def update(self, fps, processing_time):
        self.fps_history.append(fps)
        self.processing_times.append(processing_time)

    def get_stats(self):
        if not self.fps_history:
            return {'fps': 0, 'avg_time': 0, 'min_fps': 0, 'max_fps': 0}

        return {
            'fps': self.fps_history[-1],
            'avg_fps': np.mean(self.fps_history),
            'min_fps': np.min(self.fps_history),
            'max_fps': np.max(self.fps_history),
            'avg_time': np.mean(self.processing_times),
            'std_time': np.std(self.processing_times)
        }


class RealtimeVisionSystem:
    """实时视觉处理系统"""

    def __init__(self):
        self.cap = None
        self.is_running = False
        self.frame_queue = Queue(maxsize=30)
        self.result_queue = Queue(maxsize=30)

        # 初始化跟踪器
        self.trackers = []
        self.tracker_objects = []

        # 性能监控
        self.monitor = PerformanceMonitor()

        # 报警系统
        self.alerts = []
        self.alert_thresholds = {
            'fps_drop': 10,  # FPS低于10时报警
            'object_count': 5,  # 检测到5个以上对象时报警
            'motion_level': 1000  # 运动级别阈值
        }

    def initialize_camera(self, camera_id=0):
        """初始化摄像头"""
        self.cap = cv2.VideoCapture(camera_id)
        if not self.cap.isOpened():
            raise RuntimeError("无法打开摄像头")

        # 设置摄像头参数
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)

        print("✅ 摄像头初始化成功")
        return True

    def detect_motion(self, frame, prev_frame):
        """运动检测"""
        if prev_frame is None:
            return 0, frame

        # 计算帧差
        frame_diff = cv2.absdiff(frame, prev_frame)

        # 转换为灰度图
        gray_diff = cv2.cvtColor(frame_diff, cv2.COLOR_BGR2GRAY)

        # 阈值处理
        _, thresh = cv2.threshold(gray_diff, 25, 255, cv2.THRESH_BINARY)

        # 形态学操作去噪
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
        thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)

        # 计算运动级别
        motion_level = np.sum(thresh > 0)

        return motion_level, thresh

    def detect_objects(self, frame):
        """目标检测"""
        # 转换为灰度图
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # 高斯模糊
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)

        # 边缘检测
        edges = cv2.Canny(blurred, 50, 150)

        # 寻找轮廓
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        # 过滤小轮廓
        min_area = 500
        objects = []
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > min_area:
                # 计算边界框
                x, y, w, h = cv2.boundingRect(contour)
                objects.append({
                    'bbox': (x, y, w, h),
                    'area': area,
                    'center': (x + w//2, y + h//2)
                })

        return objects

    def initialize_trackers(self, frame, objects):
        """初始化多目标跟踪器"""
        self.trackers = []
        self.tracker_objects = []

        for obj in objects:
            x, y, w, h = obj['bbox']

            # 创建CSRT跟踪器（精度较高）
            tracker = cv2.TrackerCSRT_create()
            bbox = (x, y, w, h)

            success = tracker.init(frame, bbox)
            if success:
                self.trackers.append(tracker)
                self.tracker_objects.append(obj)

        print(f"✅ 初始化 {len(self.trackers)} 个目标跟踪器")

    def update_trackers(self, frame):
        """更新跟踪器"""
        tracked_objects = []

        for i, tracker in enumerate(self.trackers):
            success, bbox = tracker.update(frame)
            if success:
                x, y, w, h = [int(v) for v in bbox]
                tracked_objects.append({
                    'bbox': (x, y, w, h),
                    'tracker_id': i,
                    'center': (x + w//2, y + h//2)
                })

        return tracked_objects

    def check_alerts(self, fps, object_count, motion_level):
        """检查报警条件"""
        alerts = []

        if fps < self.alert_thresholds['fps_drop']:
            alerts.append(f"⚠️ FPS过低: {fps:.1f}")

        if object_count > self.alert_thresholds['object_count']:
            alerts.append(f"🚨 检测到多个目标: {object_count}个")

        if motion_level > self.alert_thresholds['motion_level']:
            alerts.append(f"🎯 检测到显著运动: {motion_level}")

        if alerts:
            self.alerts.extend(alerts)

        return alerts

    def draw_overlay(self, frame, objects, tracked_objects, motion_mask, alerts, stats):
        """绘制叠加信息"""
        overlay = frame.copy()

        # 绘制检测到的对象
        for obj in objects:
            x, y, w, h = obj['bbox']
            cv2.rectangle(overlay, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(overlay, f"Object: {obj['area']}", (x, y-10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

        # 绘制跟踪对象
        for obj in tracked_objects:
            x, y, w, h = obj['bbox']
            cv2.rectangle(overlay, (x, y), (x+w, y+h), (255, 0, 0), 2)
            cv2.putText(overlay, f"Track {obj['tracker_id']}", (x, y-10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

        # 绘制性能信息
        y_offset = 30
        cv2.putText(overlay, f"FPS: {stats['fps']:.1f}", (10, y_offset),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv2.putText(overlay, f"Objects: {len(objects)}", (10, y_offset + 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv2.putText(overlay, f"Tracked: {len(tracked_objects)}", (10, y_offset + 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

        # 绘制报警信息
        if alerts:
            for i, alert in enumerate(alerts[-3:]):  # 只显示最近3个报警
                cv2.putText(overlay, alert, (10, overlay.shape[0] - 30*(i+1)),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        # 添加半透明运动遮罩
        if motion_mask is not None:
            motion_overlay = cv2.applyColorMap(motion_mask, cv2.COLORMAP_HOT)
            overlay = cv2.addWeighted(overlay, 0.7, motion_overlay, 0.3, 0)

        return overlay

    def process_frame(self, frame, prev_frame):
        """处理单帧图像"""
        start_time = time.time()

        # 运动检测
        motion_level, motion_mask = self.detect_motion(frame, prev_frame)

        # 目标检测
        objects = self.detect_objects(frame)

        # 初始化跟踪器（如果还没有）
        if not self.trackers and objects:
            self.initialize_trackers(frame, objects)

        # 更新跟踪器
        tracked_objects = self.update_trackers(frame)

        # 性能统计
        processing_time = time.time() - start_time
        fps = 1.0 / processing_time if processing_time > 0 else 0
        self.monitor.update(fps, processing_time)

        # 检查报警
        stats = self.monitor.get_stats()
        alerts = self.check_alerts(stats['fps'], len(objects), motion_level)

        # 绘制叠加信息
        result_frame = self.draw_overlay(frame, objects, tracked_objects,
                                       motion_mask, alerts, stats)

        return {
            'frame': result_frame,
            'objects': objects,
            'tracked_objects': tracked_objects,
            'motion_level': motion_level,
            'stats': stats,
            'alerts': alerts
        }

    def start_realtime_processing(self):
        """开始实时处理"""
        if not self.cap:
            raise RuntimeError("请先初始化摄像头")

        self.is_running = True
        prev_frame = None
        frame_count = 0

        print("🎬 开始实时视觉处理...")
        print("按 'q' 键退出，按 'r' 键重置跟踪器，按 's' 键保存截图")

        while self.is_running:
            ret, frame = self.cap.read()
            if not ret:
                break

            # 处理帧
            result = self.process_frame(frame, prev_frame)
            prev_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            # 显示结果
            cv2.imshow('Realtime Vision System', result['frame'])

            frame_count += 1

            # 键盘控制
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('r'):
                # 重置跟踪器
                self.trackers = []
                self.tracker_objects = []
                print("🔄 跟踪器已重置")
            elif key == ord('s'):
                # 保存截图
                filename = f"vision_capture_{frame_count}.jpg"
                cv2.imwrite(filename, result['frame'])
                print(f"📸 截图已保存: {filename}")

        self.stop_processing()

    def stop_processing(self):
        """停止处理"""
        self.is_running = False
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()

        print("✅ 实时视觉处理已停止")

        # 显示最终统计
        final_stats = self.monitor.get_stats()
        print("\n📊 处理统计：")
        print(f"  平均FPS: {final_stats['avg_fps']:.1f}")
        print(f"  最低FPS: {final_stats['min_fps']:.1f} - 最高FPS: {final_stats['max_fps']:.1f}")
        print(f"  平均处理时间: {final_stats['avg_time']:.4f}秒")
        print(f"  处理时间标准差: {final_stats['std_time']:.4f}秒")

        if self.alerts:
            print(f"\n🚨 报警记录 ({len(self.alerts)}个)：")
            for alert in self.alerts[-5:]:  # 显示最后5个报警
                print(f"  {alert}")

    def benchmark_performance(self, duration=10):
        """性能基准测试"""
        if not self.cap:
            raise RuntimeError("请先初始化摄像头")

        print(f"🧪 开始性能基准测试 ({duration}秒)...")

        start_time = time.time()
        frame_count = 0
        prev_frame = None

        while time.time() - start_time < duration:
            ret, frame = self.cap.read()
            if not ret:
                break

            # 简化的处理（用于基准测试）
            result = self.process_frame(frame, prev_frame)
            prev_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            frame_count += 1

        total_time = time.time() - start_time
        avg_fps = frame_count / total_time

        print("📊 性能基准测试结果：")
        print(f"  测试时长: {total_time:.1f}秒")
        print(f"  平均FPS: {avg_fps:.1f}")
        print(f"  处理帧数: {frame_count}")

        return {
            'duration': total_time,
            'frames': frame_count,
            'avg_fps': avg_fps
        }


def main():
    """主函数"""
    print("👁️ 实时视觉处理系统启动！")
    print("=" * 50)

    system = RealtimeVisionSystem()

    try:
        # 初始化摄像头
        system.initialize_camera()

        # 可选：运行性能基准测试
        print("\n选择运行模式：")
        print("1. 实时处理模式")
        print("2. 性能基准测试")

        mode = input("请选择 (1/2) [默认1]: ").strip() or "1"

        if mode == "2":
            # 性能基准测试
            results = system.benchmark_performance(10)
            print("\n🎯 基准测试完成！")
        else:
            # 实时处理模式
            system.start_realtime_processing()

    except KeyboardInterrupt:
        print("\n⏹️ 用户中断处理")
    except Exception as e:
        print(f"❌ 系统错误: {e}")
    finally:
        system.stop_processing()


if __name__ == "__main__":
    main()
