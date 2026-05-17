#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
智能图像格式转换器 - 图像处理项目示例
展示智能图像格式转换器的核心功能和应用

功能特性：
- 智能图像格式转换器的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


 项目1：智能图像格式转换器
魔法功能：
- 批量转换图像格式
- 统一图像尺寸
- 自动色彩优化
- 处理进度显示

魔法特色：完整的GUI界面，支持拖拽操作

from tkinter import filedialog, ttk
from tkinter import messagebox
import threading
import tkinter as tk
import os
from PIL import Image, ImageEnhance
import cv2
import numpy as np


class ImageConverterApp:
 """智能图像格式转换器"""

 def __init__(self):
 self.root = tk.Tk()
 self.root.title(" 智能图像格式转换器 v1.0")
 self.root.geometry("600x500")

 # 初始化变量
 self.input_folder = ""
 self.output_folder = ""
 self.target_format = tk.StringVar(value="JPEG")
 self.target_size = tk.StringVar(value="保持原尺寸")
 self.quality = tk.IntVar(value=85)
 self.contrast = tk.DoubleVar(value=1.0)
 self.brightness = tk.DoubleVar(value=1.0)

 self.setup_ui()
 self.conversion_thread = None
 self.is_converting = False

 def setup_ui(self):
 """设置用户界面"""
 # 主框架
 main_frame = ttk.Frame(self.root, padding="10")
 main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

 # 标题
 title_label = ttk.Label(main_frame, text="  智能图像格式转换器",
 font=("Arial", 16, "bold"))
 title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

 # 输入文件夹选择
 ttk.Label(main_frame, text="  输入文件夹:").grid(row=1, column=0, sticky=tk.W, pady=5)
 self.input_entry = ttk.Entry(main_frame, width=50)
 self.input_entry.grid(row=1, column=1, pady=5, padx=(10, 0))
 ttk.Button(main_frame, text="选择文件夹",
 command=self.select_input_folder).grid(row=1, column=2, padx=(10, 0))

 # 输出文件夹选择
 ttk.Label(main_frame, text="📂 输出文件夹:").grid(row=2, column=0, sticky=tk.W, pady=5)
 self.output_entry = ttk.Entry(main_frame, width=50)
 self.output_entry.grid(row=2, column=1, pady=5, padx=(10, 0))
 ttk.Button(main_frame, text="选择文件夹",
 command=self.select_output_folder).grid(row=2, column=2, padx=(10, 0))

 # 转换格式选择
 ttk.Label(main_frame, text="  目标格式:").grid(row=3, column=0, sticky=tk.W, pady=5)
 format_combo = ttk.Combobox(main_frame, textvariable=self.target_format,
 values=["JPEG", "PNG", "BMP", "TIFF", "WebP"])
 format_combo.grid(row=3, column=1, sticky=tk.W, pady=5, padx=(10, 0))

 # 尺寸设置
 ttk.Label(main_frame, text="  目标尺寸:").grid(row=4, column=0, sticky=tk.W, pady=5)
 size_combo = ttk.Combobox(main_frame, textvariable=self.target_size,
 values=["保持原尺寸", "800x600", "1024x768", "1920x1080", "自定义"])
 size_combo.grid(row=4, column=1, sticky=tk.W, pady=5, padx=(10, 0))

 # 质量设置
 ttk.Label(main_frame, text="  质量设置:").grid(row=5, column=0, sticky=tk.W, pady=5)
 quality_frame = ttk.Frame(main_frame)
 quality_frame.grid(row=5, column=1, sticky=tk.W, pady=5, padx=(10, 0))

 ttk.Label(quality_frame, text="压缩质量:").grid(row=0, column=0)
 ttk.Scale(quality_frame, from_=1, to=100, variable=self.quality,
 orient=tk.HORIZONTAL).grid(row=0, column=1, padx=(10, 0))

 # 色彩增强设置
 ttk.Label(main_frame, text="  色彩增强:").grid(row=6, column=0, sticky=tk.W, pady=5)
 enhance_frame = ttk.Frame(main_frame)
 enhance_frame.grid(row=6, column=1, sticky=tk.W, pady=5, padx=(10, 0))

 ttk.Label(enhance_frame, text="对比度:").grid(row=0, column=0)
 ttk.Scale(enhance_frame, from_=0.5, to=2.0, variable=self.contrast,
 orient=tk.HORIZONTAL).grid(row=0, column=1, padx=(10, 0))

 ttk.Label(enhance_frame, text="亮度:").grid(row=1, column=0, pady=(10, 0))
 ttk.Scale(enhance_frame, from_=0.5, to=2.0, variable=self.brightness,
 orient=tk.HORIZONTAL).grid(row=1, column=1, padx=(10, 0), pady=(10, 0))

 # 进度条
 self.progress_var = tk.DoubleVar()
 self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var,
 maximum=100)
 self.progress_bar.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)

 # 状态标签
 self.status_label = ttk.Label(main_frame, text="准备就绪")
 self.status_label.grid(row=8, column=0, columnspan=3, pady=5)

 # 控制按钮
 button_frame = ttk.Frame(main_frame)
 button_frame.grid(row=9, column=0, columnspan=3, pady=10)

 self.convert_button = ttk.Button(button_frame, text="  开始转换",
 command=self.start_conversion)
 self.convert_button.grid(row=0, column=0, padx=5)

 ttk.Button(button_frame, text="🛑 停止转换",
 command=self.stop_conversion).grid(row=0, column=1, padx=5)

 ttk.Button(button_frame, text="  预览设置",
 command=self.preview_settings).grid(row=0, column=2, padx=5)

 def select_input_folder(self):
 """选择输入文件夹"""
 folder = filedialog.askdirectory(title="选择输入文件夹")
 if folder:
 self.input_folder = folder
 self.input_entry.delete(0, tk.END)
 self.input_entry.insert(0, folder)

 def select_output_folder(self):
 """选择输出文件夹"""
 folder = filedialog.askdirectory(title="选择输出文件夹")
 if folder:
 self.output_folder = folder
 self.output_entry.delete(0, tk.END)
 self.output_entry.insert(0, folder)

 def preview_settings(self):
 """预览当前设置"""
 settings = f"""
当前转换设置预览：

  输入文件夹: {self.input_folder or '未选择'}
📂 输出文件夹: {self.output_folder or '未选择'}
  目标格式: {self.target_format.get()}
  目标尺寸: {self.target_size.get()}
  压缩质量: {self.quality.get()}%
  对比度: {self.contrast.get():.1f}
  亮度: {self.brightness.get():.1f}
 """
 messagebox.showinfo("设置预览", settings.strip())

 def start_conversion(self):
 """开始转换"""
 if not self.input_folder or not self.output_folder:
 messagebox.showerror("错误", "请选择输入和输出文件夹！")
 return

 if self.is_converting:
 return

 self.is_converting = True
 self.convert_button.config(state="disabled")
 self.conversion_thread = threading.Thread(target=self.convert_images)
 self.conversion_thread.start()

 def stop_conversion(self):
 """停止转换"""
 self.is_converting = False
 self.status_label.config(text="转换已停止")
 self.convert_button.config(state="normal")

 def convert_images(self):
 """执行图像转换"""
 try:
 # 获取所有图像文件
 image_files = []
 for ext in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp']:
 image_files.extend([
 f for f in os.listdir(self.input_folder)
 if f.lower().endswith(ext)
 ])

 if not image_files:
 self.root.after(0, lambda: messagebox.showwarning("警告", "输入文件夹中没有找到图像文件！"))
 return

 total_files = len(image_files)
 self.root.after(0, lambda: self.progress_var.set(0))

 converted_count = 0
 for i, filename in enumerate(image_files):
 if not self.is_converting:
 break

 input_path = os.path.join(self.input_folder, filename)
 output_filename = os.path.splitext(filename)[0] + f'.{self.target_format.get().lower()}'
 output_path = os.path.join(self.output_folder, output_filename)

 try:
 # 使用PIL进行图像处理
 with Image.open(input_path) as img:
 # 应用色彩增强
 if self.contrast.get() != 1.0:
 img = ImageEnhance.Contrast(img).enhance(self.contrast.get())
 if self.brightness.get() != 1.0:
 img = ImageEnhance.Brightness(img).enhance(self.brightness.get())

 # 调整尺寸
 if self.target_size.get() != "保持原尺寸":
 if self.target_size.get() == "自定义":
 # 这里可以添加自定义尺寸对话框
 pass
 else:
 width, height = map(int, self.target_size.get().split('x'))
 img = img.resize((width, height), Image.Resampling.LANCZOS)

 # 保存图像
 if self.target_format.get().upper() in ['JPEG', 'WEBP']:
 img.save(output_path, self.target_format.get().upper(),
 quality=self.quality.get())
 else:
 img.save(output_path, self.target_format.get().upper())

 converted_count += 1

 # 更新进度
 progress = (i + 1) / total_files * 100
 self.root.after(0, lambda p=progress: self.progress_var.set(p))
 self.root.after(0, lambda: self.status_label.config(
 text=f"正在转换: {filename} ({i+1}/{total_files})"))

 except Exception as e:
 print(f"转换失败 {filename}: {e}")

 # 完成
 self.root.after(0, lambda: self.progress_var.set(100))
 self.root.after(0, lambda: self.status_label.config(
 text=f"转换完成！成功转换 {converted_count}/{total_files} 个文件"))
 self.root.after(0, lambda: messagebox.showinfo(
 "完成", f"图像转换完成！\n成功转换: {converted_count} 个文件\n失败: {total_files - converted_count} 个文件"))

 except Exception as e:
 self.root.after(0, lambda: messagebox.showerror("错误", f"转换过程中出现错误: {e}"))

 finally:
 self.is_converting = False
 self.root.after(0, lambda: self.convert_button.config(state="normal"))

def main():
 """主函数"""
 app = ImageConverterApp()
 app.root.mainloop()

if __name__ == "__main__":
 print(" 智能图像格式转换器启动中...")
 main()
