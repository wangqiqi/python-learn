#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
摄像头实时处理 - 图像处理项目示例
展示摄像头实时处理的核心功能和应用

功能特性：
- 摄像头实时处理的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
实时摄像头魔法秀 - OpenCV基础项目示例
使用OpenCV的摄像头捕获和实时处理功能，创建一个有趣的实时摄像头魔法秀

功能特性：
- 实时摄像头捕获
- 多种魔法效果（滤镜、变形、特效）
- 人脸检测和特效
- 截图和录制功能
- 实时参数调节
- 魔法效果叠加

作者：图像处理魔法学院

import threading
from datetime import datetime
import argparse
import os
import time
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class CameraMagicShow:
 """实时摄像头魔法秀"""

 def __init__(self, camera_id=0):
 self.camera_id = camera_id
 self.cap = None
 self.is_running = False
 self.current_frame = None
 self.processed_frame = None

 # 魔法效果设置
 self.current_effect = 'original'
 self.effects = {
 'original': self._effect_original,
 'grayscale': self._effect_grayscale,
 'blur': self._effect_blur,
 'edge': self._effect_edge,
 'cartoon': self._effect_cartoon,
 'oil_painting': self._effect_oil_painting,
 'sketch': self._effect_sketch,
 'thermal': self._effect_thermal,
 'mosaic': self._effect_mosaic,
 'wave': self._effect_wave,
 'mirror': self._effect_mirror,
 'vintage': self._effect_vintage,
 }

 # 特效参数
 self.effect_params = {
 'blur_strength': 15,
 'edge_threshold1': 100,
 'edge_threshold2': 200,
 'cartoon_sigma_s': 150,
 'cartoon_sigma_r': 0.8,
 'mosaic_size': 20,
 'wave_amplitude': 10,
 'wave_frequency': 20,
 }

 # 人脸检测
 self.face_cascade = cv2.CascadeClassifier(
 cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
 self.eye_cascade = cv2.CascadeClassifier(
 cv2.data.haarcascades + 'haarcascade_eye.xml')

 # 录制相关
 self.is_recording = False
 self.video_writer = None
 self.record_start_time = None

 # 截图计数
 self.screenshot_count = 0

 def initialize_camera(self):
 """初始化摄像头"""
 self.cap = cv2.VideoCapture(self.camera_id)

 if not self.cap.isOpened():
 raise ValueError(f"无法打开摄像头 {self.camera_id}")

 # 设置摄像头参数
 self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
 self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
 self.cap.set(cv2.CAP_PROP_FPS, 30)

 # 获取摄像头信息
 width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
 height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
 fps = self.cap.get(cv2.CAP_PROP_FPS)

 print(f"摄像头初始化成功: {width}x{height} @ {fps} FPS")
 return True

 def start_show(self):
 """开始魔法秀"""
 if not self.initialize_camera():
 return False

 self.is_running = True

 print("  摄像头魔法秀开始！按 'q' 退出，'c' 截图，'r' 开始/停止录制")

 while self.is_running:
 ret, frame = self.cap.read()
 if not ret:
 print("无法读取摄像头帧")
 break

 # 翻转帧（镜像效果）
 frame = cv2.flip(frame, 1)

 # 保存原始帧
 self.current_frame = frame.copy()

 # 应用魔法效果
 self.processed_frame = self.apply_effect(frame, self.current_effect)

 # 添加特效叠加
 self._add_overlays(self.processed_frame)

 # 录制视频
 if self.is_recording and self.video_writer:
 self.video_writer.write(self.processed_frame)

 # 显示结果
 cv2.imshow('  摄像头魔法秀 - OpenCV魔法学院', self.processed_frame)

 # 处理键盘输入
 key = cv2.waitKey(1) & 0xFF
 if key == ord('q'):
 self.stop_show()
 break
 elif key == ord('c'):
 self.take_screenshot()
 elif key == ord('r'):
 self.toggle_recording()
 elif key == ord('1'):
 self.current_effect = 'original'
 elif key == ord('2'):
 self.current_effect = 'grayscale'
 elif key == ord('3'):
 self.current_effect = 'blur'
 elif key == ord('4'):
 self.current_effect = 'edge'
 elif key == ord('5'):
 self.current_effect = 'cartoon'
 elif key == ord('6'):
 self.current_effect = 'oil_painting'
 elif key == ord('7'):
 self.current_effect = 'sketch'
 elif key == ord('8'):
 self.current_effect = 'thermal'
 elif key == ord('9'):
 self.current_effect = 'mosaic'
 elif key == ord('0'):
 self.current_effect = 'wave'

 self.cleanup()

 def stop_show(self):
 """停止魔法秀"""
 self.is_running = False
 print("魔法秀结束")

 def apply_effect(self, frame, effect_name):
 """应用魔法效果"""
 if effect_name not in self.effects:
 return frame

 return self.effects[effect_name](frame)

 def _effect_original(self, frame):
 """原始效果"""
 return frame

 def _effect_grayscale(self, frame):
 """灰度效果"""
 return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

 def _effect_blur(self, frame):
 """模糊效果"""
 ksize = self.effect_params['blur_strength']
 if ksize % 2 == 0:
 ksize += 1  # 确保是奇数
 return cv2.GaussianBlur(frame, (ksize, ksize), 0)

 def _effect_edge(self, frame):
 """边缘检测效果"""
 gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
 edges = cv2.Canny(gray,
 self.effect_params['edge_threshold1'],
 self.effect_params['edge_threshold2'])
 return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

 def _effect_cartoon(self, frame):
 """卡通效果"""
 # 转换为灰度图
 gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

 # 应用双边滤波
 gray = cv2.bilateralFilter(gray,
 self.effect_params['cartoon_sigma_s'],
 self.effect_params['cartoon_sigma_r'] * 255,
 self.effect_params['cartoon_sigma_r'] * 255)

 # 检测边缘
 edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
 cv2.THRESH_BINARY, 9, 9)

 # 应用颜色滤波
 color = cv2.bilateralFilter(frame, 9, 300, 300)

 # 合并边缘和颜色
 cartoon = cv2.bitwise_and(color, color, mask=edges)

 return cartoon

 def _effect_oil_painting(self, frame):
 """油画效果"""
 # 转换为灰度图
 gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

 # 应用高斯模糊
 blurred = cv2.GaussianBlur(gray, (7, 7), 0)

 # 创建油画效果
 oil = cv2.xphoto.oilPainting(frame, 7, 1)

 return oil

 def _effect_sketch(self, frame):
 """素描效果"""
 # 转换为灰度图
 gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

 # 高斯模糊
 blurred = cv2.GaussianBlur(gray, (21, 21), 0)

 # 除法得到素描效果
 sketch = cv2.divide(gray, blurred, scale=256.0)

 return cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)

 def _effect_thermal(self, frame):
 """热成像效果"""
 # 转换为灰度图
 gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

 # 应用颜色映射
 thermal = cv2.applyColorMap(gray, cv2.COLORMAP_JET)

 return thermal

 def _effect_mosaic(self, frame):
 """马赛克效果"""
 # 获取参数
 mosaic_size = self.effect_params['mosaic_size']

 # 缩小图像
 small = cv2.resize(frame, None, fx=1.0/mosaic_size, fy=1.0/mosaic_size,
 interpolation=cv2.INTER_LINEAR)

 # 放大回原尺寸
 mosaic = cv2.resize(small, (frame.shape[1], frame.shape[0]),
 interpolation=cv2.INTER_NEAREST)

 return mosaic

 def _effect_wave(self, frame):
 """波浪效果"""
 height, width = frame.shape[:2]
 amplitude = self.effect_params['wave_amplitude']
 frequency = self.effect_params['wave_frequency']

 # 创建波浪映射
 map_x = np.zeros((height, width), np.float32)
 map_y = np.zeros((height, width), np.float32)

 for y in range(height):
 for x in range(width):
 map_x[y, x] = x + amplitude * np.sin(2 * np.pi * y / frequency)
 map_y[y, x] = y

 # 应用重映射
 wave = cv2.remap(frame, map_x, map_y, cv2.INTER_LINEAR,
 borderMode=cv2.BORDER_REPLICATE)

 return wave

 def _effect_mirror(self, frame):
 """镜像效果"""
 return cv2.flip(frame, 1)

 def _effect_vintage(self, frame):
 """复古效果"""
 # 转换为浮点数
 frame_float = frame.astype(np.float32) / 255.0

 # 复古滤镜矩阵
 vintage_filter = np.array([[0.393, 0.769, 0.189],
 [0.349, 0.686, 0.168],
 [0.272, 0.534, 0.131]])

 # 应用滤镜
 vintage = cv2.transform(frame_float, vintage_filter)

 # 确保值在0-1范围内
 vintage = np.clip(vintage, 0, 1)

 # 转换回uint8
 vintage = (vintage * 255).astype(np.uint8)

 return vintage

 def _add_overlays(self, frame):
 """添加叠加效果"""
 height, width = frame.shape[:2]

 # 添加当前效果名称
 effect_text = f"魔法效果: {self.current_effect}"
 cv2.putText(frame, effect_text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
 1, (255, 255, 255), 2, cv2.LINE_AA)

 # 添加操作提示
 instructions = [
 "Q: 退出",
 "C: 截图",
 "R: 录制",
 "1-0: 切换效果"
 ]

 for i, instruction in enumerate(instructions):
 cv2.putText(frame, instruction, (20, height - 40 - i*30),
 cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)

 # 如果正在录制，显示录制指示器
 if self.is_recording:
 # 录制指示器（红色圆点）
 cv2.circle(frame, (width - 50, 50), 20, (0, 0, 255), -1)
 cv2.putText(frame, "REC", (width - 90, 60), cv2.FONT_HERSHEY_SIMPLEX,
 0.7, (255, 255, 255), 2, cv2.LINE_AA)

 # 显示录制时间
 if self.record_start_time:
 elapsed = time.time() - self.record_start_time
 time_str = time.strftime("%M:%S", time.gmtime(elapsed))
 cv2.putText(frame, time_str, (width - 120, 90),
 cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

 def take_screenshot(self):
 """截图"""
 if self.processed_frame is None:
 return

 self.screenshot_count += 1
 timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
 filename = f"screenshot_{timestamp}_{self.screenshot_count:03d}.jpg"

 # 确保截图目录存在
 os.makedirs('screenshots', exist_ok=True)
 filepath = os.path.join('screenshots', filename)

 cv2.imwrite(filepath, self.processed_frame)
 print(f"📸 截图已保存: {filepath}")

 def toggle_recording(self):
 """切换录制状态"""
 if self.is_recording:
 self.stop_recording()
 else:
 self.start_recording()

 def start_recording(self):
 """开始录制"""
 if self.processed_frame is None:
 return

 # 确保录制目录存在
 os.makedirs('recordings', exist_ok=True)

 # 生成文件名
 timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
 filename = f"recording_{timestamp}.avi"
 filepath = os.path.join('recordings', filename)

 # 获取帧尺寸
 height, width = self.processed_frame.shape[:2]

 # 创建视频写入器
 fourcc = cv2.VideoWriter_fourcc(*'XVID')
 self.video_writer = cv2.VideoWriter(filepath, fourcc, 30.0, (width, height))

 if self.video_writer.isOpened():
 self.is_recording = True
 self.record_start_time = time.time()
 print(f"🎬 开始录制: {filepath}")
 else:
 print("录制启动失败")

 def stop_recording(self):
 """停止录制"""
 if self.video_writer:
 self.video_writer.release()
 self.video_writer = None

 self.is_recording = False
 self.record_start_time = None
 print("🎬 录制结束")

 def cleanup(self):
 """清理资源"""
 if self.cap:
 self.cap.release()

 if self.video_writer:
 self.video_writer.release()

 cv2.destroyAllWindows()

 def get_available_effects(self):
 """获取可用的魔法效果"""
 return list(self.effects.keys())

 def set_effect_parameter(self, param_name, value):
 """设置效果参数"""
 if param_name in self.effect_params:
 self.effect_params[param_name] = value
 return True
 return False

 def get_effect_parameter(self, param_name):
 """获取效果参数"""
 return self.effect_params.get(param_name, None)


def demo_magic_show():
 """演示摄像头魔法秀"""
 print("  摄像头魔法秀演示")
 print("=" * 50)

 # 创建魔法秀实例
 magic_show = CameraMagicShow()

 try:
 # 显示可用的效果
 effects = magic_show.get_available_effects()
 print(f"可用的魔法效果 ({len(effects)}种):")
 for i, effect in enumerate(effects, 1):
 print("2d")

 print("\n操作说明:")
 print("  Q: 退出魔法秀")
 print("  C: 截图 (保存到 screenshots/ 文件夹)")
 print("  R: 开始/停止录制 (保存到 recordings/ 文件夹)")
 print("  1-0: 切换魔法效果")
 print("  数字键对应效果：1-原始, 2-灰度, 3-模糊, 4-边缘, 5-卡通")
 print(" 6-油画, 7-素描, 8-热成像, 9-马赛克, 0-波浪")

 # 开始魔法秀
 magic_show.start_show()

 except KeyboardInterrupt:
 print("\n用户中断")
 except Exception as e:
 print(f"魔法秀出现错误: {e}")
 finally:
 magic_show.cleanup()


def demo_parameter_tuning():
 """演示参数调节"""
 print("参数调节演示...")

 magic_show = CameraMagicShow()

 # 显示当前参数
 print("当前效果参数:")
 for param, value in magic_show.effect_params.items():
 print(f"  {param}: {value}")

 # 修改一些参数
 magic_show.set_effect_parameter('blur_strength', 25)
 magic_show.set_effect_parameter('mosaic_size', 30)

 print("\n修改后的参数:")
 print(f"  blur_strength: {magic_show.get_effect_parameter('blur_strength')}")
 print(f"  mosaic_size: {magic_show.get_effect_parameter('mosaic_size')}")


def create_effect_preview():
 """创建效果预览"""
 print("创建效果预览...")

 # 这里可以创建静态的预览图像来展示各种效果
 # 为了演示，我们创建一个测试图像

 # 创建测试图像
 test_img = np.zeros((480, 640, 3), dtype=np.uint8)

 # 添加一些图案
 cv2.rectangle(test_img, (50, 50), (590, 430), (255, 255, 255), -1)
 cv2.circle(test_img, (320, 240), 100, (0, 0, 255), -1)
 cv2.putText(test_img, "OpenCV Magic", (200, 200),
 cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)

 # 保存测试图像
 cv2.imwrite('test_image.jpg', test_img)
 print("测试图像已保存: test_image.jpg")

 # 创建魔法秀实例并应用各种效果
 magic_show = CameraMagicShow()

 plt.figure(figsize=(15, 10))

 effects_to_show = ['original', 'grayscale', 'blur', 'edge', 'cartoon', 'thermal']

 for i, effect in enumerate(effects_to_show):
 processed = magic_show.apply_effect(test_img, effect)

 plt.subplot(2, 3, i+1)
 if len(processed.shape) == 3:
 plt.imshow(cv2.cvtColor(processed, cv2.COLOR_BGR2RGB))
 else:
 plt.imshow(processed, cmap='gray')
 plt.title(f'{effect}')
 plt.axis('off')

 plt.tight_layout()
 plt.savefig('effects_preview.png', dpi=300, bbox_inches='tight')
 plt.show()

 print("效果预览已保存: effects_preview.png")


def main():
 """主函数"""
 print("  实时摄像头魔法秀 - OpenCV基础项目示例")
 print("=" * 60)
 print("使用OpenCV的摄像头捕获和实时处理功能，创建一个有趣的实时摄像头魔法秀")
 print("=" * 60)

 # 解析命令行参数
 parser = argparse.ArgumentParser(description='实时摄像头魔法秀')
 parser.add_argument('--camera', type=int, default=0, help='摄像头ID (默认: 0)')
 parser.add_argument('--preview', action='store_true', help='创建效果预览')
 parser.add_argument('--params', action='store_true', help='显示参数信息')

 args = parser.parse_args()

 try:
 if args.preview:
 # 创建效果预览
 create_effect_preview()
 elif args.params:
 # 显示参数信息
 demo_parameter_tuning()
 else:
 # 启动摄像头魔法秀
 demo_magic_show()

 except KeyboardInterrupt:
 print("\n用户中断")
 except Exception as e:
 print(f"程序运行出错: {e}")

 print("\n感谢使用摄像头魔法秀！")


if __name__ == "__main__":
 main()
