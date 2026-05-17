#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
智能视频播放器 - 图像处理项目示例
展示智能视频播放器的核心功能和应用

功能特性：
- 智能视频播放器的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
智能视频播放器 - OpenCV基础项目示例
使用OpenCV的视频处理功能，创建一个功能丰富的智能视频播放器

功能特性：
- 视频文件播放
- 实时视频流处理
- 视频帧提取和保存
- 视频信息获取
- 播放控制（播放/暂停/停止）
- 视频滤镜效果
- 截图功能

作者：图像处理魔法学院

from tkinter import filedialog, ttk
import threading
import tkinter as tk
import argparse
import os
import sys
import time
from PIL import Image
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class SmartVideoPlayer:
 """智能视频播放器"""

 def __init__(self):
 self.video_capture = None
 self.current_frame = None
 self.frame_count = 0
 self.fps = 0
 self.frame_width = 0
 self.frame_height = 0
 self.current_frame_number = 0
 self.total_frames = 0
 self.is_playing = False
 self.is_paused = False
 self.video_path = None

 # 滤镜效果
 self.current_filter = None
 self.filter_functions = {
 'original': self._filter_original,
 'grayscale': self._filter_grayscale,
 'blur': self._filter_blur,
 'edge': self._filter_edge,
 'sepia': self._filter_sepia,
 'negative': self._filter_negative,
 'emboss': self._filter_emboss,
 }

 def load_video(self, video_path):
 """加载视频文件"""
 if not os.path.exists(video_path):
 raise FileNotFoundError(f"视频文件不存在: {video_path}")

 # 释放之前的视频捕获对象
 if self.video_capture is not None:
 self.video_capture.release()

 # 创建新的视频捕获对象
 self.video_capture = cv2.VideoCapture(video_path)
 self.video_path = video_path

 if not self.video_capture.isOpened():
 raise ValueError(f"无法打开视频文件: {video_path}")

 # 获取视频信息
 self.frame_count = int(self.video_capture.get(cv2.CAP_PROP_FRAME_COUNT))
 self.fps = self.video_capture.get(cv2.CAP_PROP_FPS)
 self.frame_width = int(self.video_capture.get(cv2.CAP_PROP_FRAME_WIDTH))
 self.frame_height = int(self.video_capture.get(cv2.CAP_PROP_FRAME_HEIGHT))

 # 重置播放状态
 self.current_frame_number = 0
 self.is_playing = False
 self.is_paused = False
 self.total_frames = self.frame_count

 print(f"视频加载成功: {os.path.basename(video_path)}")
 print(f"分辨率: {self.frame_width}x{self.frame_height}")
 print(f"帧率: {self.fps:.2f} FPS")
 print(f"总帧数: {self.frame_count}")
 print(f"时长: {self.frame_count/self.fps:.2f} 秒")
 def read_frame(self, frame_number=None):
 """读取指定帧"""
 if self.video_capture is None:
 raise ValueError("请先加载视频")

 if frame_number is not None:
 # 跳转到指定帧
 self.video_capture.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
 self.current_frame_number = frame_number

 # 读取帧
 ret, frame = self.video_capture.read()

 if ret:
 # 转换为RGB格式
 self.current_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
 self.current_frame_number += 1
 return self.current_frame
 else:
 return None

 def apply_filter(self, frame, filter_name):
 """应用滤镜效果"""
 if filter_name not in self.filter_functions:
 raise ValueError(f"不支持的滤镜: {filter_name}")

 return self.filter_functions[filter_name](frame)

 def _filter_original(self, frame):
 """原始效果"""
 return frame

 def _filter_grayscale(self, frame):
 """灰度效果"""
 return cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)

 def _filter_blur(self, frame):
 """模糊效果"""
 return cv2.GaussianBlur(frame, (15, 15), 0)

 def _filter_edge(self, frame):
 """边缘检测效果"""
 gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
 edges = cv2.Canny(gray, 100, 200)
 return cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)

 def _filter_sepia(self, frame):
 """复古效果"""
 sepia_filter = np.array([[0.272, 0.534, 0.131],
 [0.349, 0.686, 0.168],
 [0.393, 0.769, 0.189]])
 sepia_frame = cv2.transform(frame, sepia_filter)
 sepia_frame = np.clip(sepia_frame, 0, 255).astype(np.uint8)
 return sepia_frame

 def _filter_negative(self, frame):
 """负片效果"""
 return 255 - frame

 def _filter_emboss(self, frame):
 """浮雕效果"""
 gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
 kernel = np.array([[-2, -1, 0],
 [-1,  1, 1],
 [ 0,  1, 2]])
 embossed = cv2.filter2D(gray, -1, kernel)
 embossed = cv2.convertScaleAbs(embossed)
 return cv2.cvtColor(embossed, cv2.COLOR_GRAY2RGB)

 def extract_frames(self, output_folder, interval=30, start_frame=0, end_frame=None):
 """提取视频帧"""
 if self.video_capture is None:
 raise ValueError("请先加载视频")

 # 创建输出文件夹
 os.makedirs(output_folder, exist_ok=True)

 # 设置结束帧
 if end_frame is None:
 end_frame = self.frame_count

 # 重置到开始帧
 self.video_capture.set(cv2.CAP_PROP_POS_FRAMES, start_frame)

 extracted_count = 0
 current_frame = start_frame

 print(f"开始提取帧... (间隔: {interval}帧)")

 while current_frame < end_frame:
 frame = self.read_frame()
 if frame is None:
 break

 # 保存帧
 frame_filename = "06d"
 frame_path = os.path.join(output_folder, frame_filename)

 # 保存为PIL图像以获得更好的质量
 pil_image = Image.fromarray(frame)
 pil_image.save(frame_path, 'JPEG', quality=95)

 extracted_count += 1
 current_frame += interval

 # 跳转到下一帧
 self.video_capture.set(cv2.CAP_PROP_POS_FRAMES, current_frame)

 if extracted_count % 10 == 0:
 print(f"已提取 {extracted_count} 帧...")

 print(f"帧提取完成，共提取 {extracted_count} 帧")
 return extracted_count

 def get_video_info(self):
 """获取视频详细信息"""
 if self.video_capture is None:
 return None

 info = {
 'filename': os.path.basename(self.video_path) if self.video_path else 'Unknown',
 'frame_count': self.frame_count,
 'fps': self.fps,
 'width': self.frame_width,
 'height': self.frame_height,
 'duration': self.frame_count / self.fps if self.fps > 0 else 0,
 'current_frame': self.current_frame_number,
 'is_playing': self.is_playing,
 'is_paused': self.is_paused
 }

 return info

 def seek_to_frame(self, frame_number):
 """跳转到指定帧"""
 if self.video_capture is None:
 raise ValueError("请先加载视频")

 if frame_number < 0:
 frame_number = 0
 elif frame_number >= self.frame_count:
 frame_number = self.frame_count - 1

 self.current_frame_number = frame_number
 self.video_capture.set(cv2.CAP_PROP_POS_FRAMES, frame_number)

 return self.read_frame()

 def create_thumbnail(self, output_path, frame_number=None, size=(320, 240)):
 """创建视频缩略图"""
 if self.video_capture is None:
 raise ValueError("请先加载视频")

 # 如果没有指定帧号，使用视频中间帧
 if frame_number is None:
 frame_number = self.frame_count // 2

 # 读取指定帧
 frame = self.seek_to_frame(frame_number)
 if frame is None:
 return False

 # 调整大小
 thumbnail = cv2.resize(frame, size, interpolation=cv2.INTER_LINEAR)

 # 保存缩略图
 pil_image = Image.fromarray(thumbnail)
 pil_image.save(output_path, 'JPEG', quality=90)

 return True

 def create_video_preview(self, output_path, duration=10, fps=10):
 """创建视频预览GIF"""
 if self.video_capture is None:
 raise ValueError("请先加载视频")

 # 计算需要提取的帧数
 total_frames = int(duration * fps)
 frame_interval = max(1, self.frame_count // total_frames)

 frames = []

 # 重置到视频开始
 self.video_capture.set(cv2.CAP_PROP_POS_FRAMES, 0)

 for i in range(total_frames):
 frame = self.read_frame()
 if frame is None:
 break

 # 调整帧大小
 frame_resized = cv2.resize(frame, (320, 180), interpolation=cv2.INTER_LINEAR)
 frames.append(Image.fromarray(frame_resized))

 # 跳过一些帧
 current_pos = int(self.video_capture.get(cv2.CAP_PROP_POS_FRAMES))
 self.video_capture.set(cv2.CAP_PROP_POS_FRAMES, current_pos + frame_interval - 1)

 if frames:
 # 保存为GIF
 frames[0].save(output_path, save_all=True, append_images=frames[1:],
 duration=int(1000/fps), loop=0)
 return True

 return False

 def close(self):
 """关闭视频播放器"""
 if self.video_capture is not None:
 self.video_capture.release()
 self.video_capture = None

 self.is_playing = False
 self.is_paused = False
 self.current_frame = None
 self.video_path = None


class VideoPlayerGUI:
 """视频播放器图形界面"""

 def __init__(self):
 self.player = SmartVideoPlayer()
 self.current_filter = 'original'
 self.is_playing = False
 self.play_thread = None

 # 创建主窗口
 self.root = tk.Tk()
 self.root.title("  智能视频播放器 - OpenCV魔法学院")
 self.root.geometry("1200x800")

 # 创建界面组件
 self._create_widgets()

 def _create_widgets(self):
 """创建界面组件"""
 # 菜单栏
 menubar = tk.Menu(self.root)
 self.root.config(menu=menubar)

 # 文件菜单
 file_menu = tk.Menu(menubar, tearoff=0)
 menubar.add_cascade(label="文件", menu=file_menu)
 file_menu.add_command(label="打开视频", command=self._open_video)
 file_menu.add_command(label="提取帧", command=self._extract_frames)
 file_menu.add_separator()
 file_menu.add_command(label="退出", command=self.root.quit)

 # 工具菜单
 tools_menu = tk.Menu(menubar, tearoff=0)
 menubar.add_cascade(label="工具", menu=tools_menu)
 tools_menu.add_command(label="创建缩略图", command=self._create_thumbnail)
 tools_menu.add_command(label="创建预览GIF", command=self._create_preview)

 # 主框架
 main_frame = ttk.Frame(self.root)
 main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

 # 视频显示区域
 self.video_label = ttk.Label(main_frame, text="请打开视频文件", background='gray')
 self.video_label.pack(fill=tk.BOTH, expand=True)

 # 控制面板
 control_frame = ttk.Frame(main_frame)
 control_frame.pack(fill=tk.X, pady=10)

 # 播放控制按钮
 self.play_button = ttk.Button(control_frame, text="▶  播放", command=self._toggle_play)
 self.play_button.pack(side=tk.LEFT, padx=5)

 self.stop_button = ttk.Button(control_frame, text="⏹  停止", command=self._stop)
 self.stop_button.pack(side=tk.LEFT, padx=5)

 # 进度条
 self.progress_var = tk.DoubleVar()
 self.progress_bar = ttk.Scale(control_frame, from_=0, to=100,
 variable=self.progress_var, command=self._seek)
 self.progress_bar.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

 # 时间显示
 self.time_label = ttk.Label(control_frame, text="00:00 / 00:00")
 self.time_label.pack(side=tk.LEFT, padx=5)

 # 滤镜选择
 ttk.Label(control_frame, text="滤镜:").pack(side=tk.LEFT, padx=5)
 self.filter_var = tk.StringVar(value='original')
 filter_combo = ttk.Combobox(control_frame, textvariable=self.filter_var,
 values=list(self.player.filter_functions.keys()),
 state='readonly', width=10)
 filter_combo.pack(side=tk.LEFT, padx=5)
 filter_combo.bind('<<ComboboxSelected>>', self._change_filter)

 # 截图按钮
 self.screenshot_button = ttk.Button(control_frame, text="📸 截图", command=self._take_screenshot)
 self.screenshot_button.pack(side=tk.RIGHT, padx=5)

 # 状态栏
 self.status_var = tk.StringVar(value="就绪")
 status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN)
 status_bar.pack(fill=tk.X, side=tk.BOTTOM)

 def _open_video(self):
 """打开视频文件"""
 file_path = filedialog.askopenfilename(
 title="选择视频文件",
 filetypes=[("视频文件", "*.mp4 *.avi *.mov *.mkv *.wmv"),
 ("所有文件", "*.*")]
 )

 if file_path:
 try:
 self.player.load_video(file_path)
 self.status_var.set(f"已加载: {os.path.basename(file_path)}")

 # 更新进度条
 self.progress_bar.config(to=self.player.frame_count)

 # 显示第一帧
 self._show_frame(self.player.read_frame(0))

 except Exception as e:
 self.status_var.set(f"加载失败: {e}")

 def _toggle_play(self):
 """切换播放/暂停状态"""
 if not self.player.video_capture:
 return

 if self.is_playing:
 self._pause()
 else:
 self._play()

 def _play(self):
 """开始播放"""
 if not self.player.video_capture or self.is_playing:
 return

 self.is_playing = True
 self.play_button.config(text="⏸  暂停")
 self.status_var.set("播放中...")

 # 在后台线程中播放
 self.play_thread = threading.Thread(target=self._play_loop, daemon=True)
 self.play_thread.start()

 def _pause(self):
 """暂停播放"""
 self.is_playing = False
 self.play_button.config(text="▶  播放")
 self.status_var.set("已暂停")

 def _stop(self):
 """停止播放"""
 self.is_playing = False
 self.play_button.config(text="▶  播放")
 self.player.seek_to_frame(0)
 self._show_frame(self.player.read_frame(0))
 self.progress_var.set(0)
 self.status_var.set("已停止")

 def _play_loop(self):
 """播放循环"""
 while self.is_playing and self.player.video_capture:
 frame = self.player.read_frame()
 if frame is None:
 # 播放结束
 self.is_playing = False
 self.root.after(0, lambda: self.play_button.config(text="▶  播放"))
 self.root.after(0, lambda: self.status_var.set("播放结束"))
 break

 # 应用滤镜
 filtered_frame = self.player.apply_filter(frame, self.current_filter)

 # 在主线程中显示帧
 self.root.after(0, lambda f=filtered_frame: self._show_frame(f))

 # 更新进度
 progress = (self.player.current_frame_number / self.player.frame_count) * 100
 self.root.after(0, lambda p=progress: self.progress_var.set(p))

 # 更新时间显示
 current_time = self.player.current_frame_number / self.player.fps
 total_time = self.player.frame_count / self.player.fps
 time_str = ".1f"
 self.root.after(0, lambda t=time_str: self.time_label.config(text=t))

 # 控制播放速度
 time.sleep(1.0 / self.player.fps)

 def _show_frame(self, frame):
 """显示帧"""
 if frame is None:
 return

 # 转换为PIL图像
 pil_image = Image.fromarray(frame)

 # 调整大小以适应显示区域
 display_width = 800
 display_height = 600
 pil_image.thumbnail((display_width, display_height), Image.LANCZOS)

 # 转换为PhotoImage
 self.photo_image = self._pil_to_photo(pil_image)
 self.video_label.config(image=self.photo_image, text="")

 def _pil_to_photo(self, pil_image):
 """将PIL图像转换为Tkinter PhotoImage"""
 return tk.PhotoImage(image=pil_image)

 def _seek(self, value):
 """跳转到指定位置"""
 if self.player.video_capture:
 frame_number = int(float(value) * self.player.frame_count / 100)
 frame = self.player.seek_to_frame(frame_number)
 if frame is not None:
 filtered_frame = self.player.apply_filter(frame, self.current_filter)
 self._show_frame(filtered_frame)

 def _change_filter(self, event=None):
 """改变滤镜"""
 self.current_filter = self.filter_var.get()

 # 如果当前有帧，立即应用新滤镜
 if self.player.current_frame is not None:
 filtered_frame = self.player.apply_filter(self.player.current_frame, self.current_filter)
 self._show_frame(filtered_frame)

 def _take_screenshot(self):
 """截图"""
 if self.player.current_frame is None:
 return

 file_path = filedialog.asksaveasfilename(
 title="保存截图",
 defaultextension=".jpg",
 filetypes=[("JPEG文件", "*.jpg"), ("PNG文件", "*.png"), ("所有文件", "*.*")]
 )

 if file_path:
 try:
 filtered_frame = self.player.apply_filter(self.player.current_frame, self.current_filter)
 pil_image = Image.fromarray(filtered_frame)
 pil_image.save(file_path)
 self.status_var.set(f"截图已保存: {os.path.basename(file_path)}")
 except Exception as e:
 self.status_var.set(f"保存失败: {e}")

 def _extract_frames(self):
 """提取帧"""
 if not self.player.video_capture:
 return

 # 选择输出文件夹
 output_folder = filedialog.askdirectory(title="选择输出文件夹")
 if not output_folder:
 return

 try:
 # 提取帧
 frame_count = self.player.extract_frames(output_folder, interval=30)
 self.status_var.set(f"帧提取完成，共提取 {frame_count} 帧")
 except Exception as e:
 self.status_var.set(f"帧提取失败: {e}")

 def _create_thumbnail(self):
 """创建缩略图"""
 if not self.player.video_capture:
 return

 file_path = filedialog.asksaveasfilename(
 title="保存缩略图",
 defaultextension=".jpg",
 filetypes=[("JPEG文件", "*.jpg"), ("PNG文件", "*.png")]
 )

 if file_path:
 try:
 success = self.player.create_thumbnail(file_path)
 if success:
 self.status_var.set(f"缩略图已创建: {os.path.basename(file_path)}")
 else:
 self.status_var.set("缩略图创建失败")
 except Exception as e:
 self.status_var.set(f"创建失败: {e}")

 def _create_preview(self):
 """创建预览GIF"""
 if not self.player.video_capture:
 return

 file_path = filedialog.asksaveasfilename(
 title="保存预览GIF",
 defaultextension=".gif",
 filetypes=[("GIF文件", "*.gif")]
 )

 if file_path:
 try:
 success = self.player.create_video_preview(file_path)
 if success:
 self.status_var.set(f"预览GIF已创建: {os.path.basename(file_path)}")
 else:
 self.status_var.set("预览GIF创建失败")
 except Exception as e:
 self.status_var.set(f"创建失败: {e}")

 def run(self):
 """运行GUI"""
 self.root.mainloop()

 # 清理资源
 self.player.close()


def demo_basic_video_operations():
 """演示基本的视频操作"""
 print("演示基本的视频操作...")

 # 创建视频播放器
 player = SmartVideoPlayer()

 # 这里我们创建一个简单的测试视频（如果有的话）
 # 为了演示，我们将处理一个不存在的视频来展示错误处理

 try:
 # 尝试加载视频（这里会失败，因为我们没有提供视频文件）
 # player.load_video('sample_video.mp4')

 print("请提供一个视频文件来测试功能")
 print("或者运行GUI版本: python 02-project-smart_video_player.py --gui")

 except Exception as e:
 print(f"视频操作演示: {e}")


def demo_frame_extraction():
 """演示帧提取功能"""
 print("演示帧提取功能...")

 # 注意：这个演示需要实际的视频文件
 print("帧提取功能演示需要实际的视频文件")
 print("请在GUI界面中使用或提供视频文件路径")


def demo_filters():
 """演示滤镜效果"""
 print("演示滤镜效果...")

 # 创建播放器
 player = SmartVideoPlayer()

 # 显示可用的滤镜
 print("可用的滤镜效果:")
 for filter_name in player.filter_functions.keys():
 print(f"  - {filter_name}")

 print("在GUI界面中可以实时预览这些滤镜效果")


def create_sample_video():
 """创建一个简单的示例视频用于测试"""
 print("创建示例视频...")

 # 创建一个简单的动画视频
 width, height = 640, 480
 fps = 30
 duration = 5  # 5秒

 # 创建视频写入器
 fourcc = cv2.VideoWriter_fourcc(*'mp4v')
 out = cv2.VideoWriter('sample_video.mp4', fourcc, fps, (width, height))

 total_frames = fps * duration

 for i in range(total_frames):
 # 创建帧
 frame = np.zeros((height, width, 3), dtype=np.uint8)

 # 添加一些动画元素
 center_x = int(width/2 + width/4 * np.sin(i * 0.1))
 center_y = int(height/2 + height/4 * np.cos(i * 0.1))

 # 绘制圆形
 cv2.circle(frame, (center_x, center_y), 50, (255, 0, 0), -1)

 # 添加文字
 cv2.putText(frame, f'Frame: {i+1}', (50, 50), cv2.FONT_HERSHEY_SIMPLEX,
 1, (255, 255, 255), 2)

 # 写入帧
 out.write(frame)

 out.release()
 print("示例视频创建完成: sample_video.mp4")


def main():
 """主函数"""
 print("  智能视频播放器 - OpenCV基础项目示例")
 print("=" * 50)
 print("使用OpenCV的视频处理功能，创建功能丰富的智能视频播放器")
 print("=" * 50)

 # 解析命令行参数
 parser = argparse.ArgumentParser(description='智能视频播放器')
 parser.add_argument('--video', help='视频文件路径')
 parser.add_argument('--extract-frames', help='提取帧到指定文件夹')
 parser.add_argument('--create-thumbnail', help='创建缩略图')
 parser.add_argument('--create-preview', help='创建预览GIF')
 parser.add_argument('--gui', action='store_true', help='启动图形界面')
 parser.add_argument('--create-sample', action='store_true', help='创建示例视频')

 args = parser.parse_args()

 if args.create_sample:
 # 创建示例视频
 create_sample_video()
 return

 if args.gui:
 # 启动GUI
 try:
 app = VideoPlayerGUI()
 app.run()
 except Exception as e:
 print(f"GUI启动失败: {e}")
 print("请确保安装了tkinter: pip install tk")
 return

 if args.video:
 # 处理指定的视频文件
 player = SmartVideoPlayer()

 try:
 player.load_video(args.video)

 if args.extract_frames:
 # 提取帧
 frame_count = player.extract_frames(args.extract_frames)
 print(f"帧提取完成，共提取 {frame_count} 帧")

 elif args.create_thumbnail:
 # 创建缩略图
 success = player.create_thumbnail(args.create_thumbnail)
 if success:
 print(f"缩略图已创建: {args.create_thumbnail}")
 else:
 print("缩略图创建失败")

 elif args.create_preview:
 # 创建预览GIF
 success = player.create_video_preview(args.create_preview)
 if success:
 print(f"预览GIF已创建: {args.create_preview}")
 else:
 print("预览GIF创建失败")

 else:
 # 显示视频信息
 info = player.get_video_info()
 print("视频信息:")
 for key, value in info.items():
 print(f"  {key}: {value}")

 except Exception as e:
 print(f"处理失败: {e}")
 finally:
 player.close()

 else:
 # 运行演示
 print("运行演示...")

 demo_basic_video_operations()
 demo_filters()

 print("\n" + "=" * 50)
 print("演示完成！")
 print("\n使用方法:")
 print("1. 创建示例视频: python 02-project-smart_video_player.py --create-sample")
 print("2. 启动GUI界面: python 02-project-smart_video_player.py --gui")
 print("3. 处理视频文件: python 02-project-smart_video_player.py --video path/to/video.mp4")
 print("4. 提取帧: python 02-project-smart_video_player.py --video video.mp4 --extract-frames output_folder")


if __name__ == "__main__":
 main()
