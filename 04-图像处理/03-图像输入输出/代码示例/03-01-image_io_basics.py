#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
图像处理示例 - 图像处理项目示例
展示图像处理示例的核心功能和应用

功能特性：
- 图像处理示例的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
图像IO基础示例 - 图像输入输出项目示例
演示图像的读取、显示、保存等基本IO操作

功能特性：
- 多种格式图像读取
- 图像属性检查
- 保存参数控制
- 批量处理演示
- 错误处理机制

作者：图像处理魔法学院

from pathlib import Path
import os
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class ImageIOHandler:
 """图像IO处理器"""

 def __init__(self):
 self.supported_formats = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif', '.webp']

 def read_image(self, image_path, flags=cv2.IMREAD_COLOR):
 """读取图像"""
 if not os.path.exists(image_path):
 raise FileNotFoundError(f"图像文件不存在: {image_path}")

 image = cv2.imread(image_path, flags)
 if image is None:
 raise ValueError(f"无法读取图像文件: {image_path}")

 return image

 def display_image_info(self, image, filename=""):
 """显示图像信息"""
 height, width = image.shape[:2]
 channels = image.shape[2] if len(image.shape) > 2 else 1
 dtype = image.dtype
 size_bytes = image.nbytes

 print(f"  文件名: {filename}")
 print(f"📐 尺寸: {width} x {height} 像素")
 print(f"  通道数: {channels}")
 print(f"  数据类型: {dtype}")
 print(".2f"
 print(f"🗂 形状: {image.shape}")

 return {
 'width': width,
 'height': height,
 'channels': channels,
 'dtype': dtype,
 'size_mb': size_bytes / (1024 * 1024)
 }

 def save_image(self, image, output_path, quality=95):
 """保存图像"""
 # 确保输出目录存在
 output_dir = os.path.dirname(output_path)
 if output_dir and not os.path.exists(output_dir):
 os.makedirs(output_dir)

 # 根据文件扩展名确定保存参数
 ext = Path(output_path).suffix.lower()

 if ext in ['.jpg', '.jpeg']:
 # JPEG质量参数 (0-100)
 params = [cv2.IMWRITE_JPEG_QUALITY, quality]
 elif ext == '.png':
 # PNG压缩级别 (0-9)
 params = [cv2.IMWRITE_PNG_COMPRESSION, 6]
 elif ext in ['.tiff', '.tif']:
 # TIFF参数
 params = [cv2.IMWRITE_TIFF_COMPRESSION, 1]
 else:
 params = []

 success = cv2.imwrite(output_path, image, params)
 if success:
 print(f"  图像已保存: {output_path}")
 return True
 else:
 print(f"  保存失败: {output_path}")
 return False

 def batch_convert_format(self, input_dir, output_dir, target_format='png', quality=95):
 """批量转换图像格式"""
 if not os.path.exists(input_dir):
 raise ValueError(f"输入目录不存在: {input_dir}")

 os.makedirs(output_dir, exist_ok=True)

 converted_count = 0
 total_size_before = 0
 total_size_after = 0

 for filename in os.listdir(input_dir):
 if not any(filename.lower().endswith(ext) for ext in self.supported_formats):
 continue

 input_path = os.path.join(input_dir, filename)
 name_without_ext = Path(filename).stem
 output_filename = f"{name_without_ext}.{target_format}"
 output_path = os.path.join(output_dir, output_filename)

 try:
 # 读取图像
 image = self.read_image(input_path)

 # 获取原文件大小
 size_before = os.path.getsize(input_path)
 total_size_before += size_before

 # 保存为新格式
 self.save_image(image, output_path, quality)

 # 获取新文件大小
 if os.path.exists(output_path):
 size_after = os.path.getsize(output_path)
 total_size_after += size_after

 ratio = size_after / size_before if size_before > 0 else 1
 print(".2f")

 converted_count += 1

 except Exception as e:
 print(f"  处理失败 {filename}: {e}")

 if converted_count > 0:
 avg_ratio = total_size_after / total_size_before if total_size_before > 0 else 1
 print("
  批量转换总结:" print(f" 转换文件数: {converted_count}")
 print(".2f"
 print(".2f")
 print(".2f")

 def create_test_image(self, width=400, height=300):
 """创建测试图像"""
 # 创建一个彩色测试图像
 image = np.zeros((height, width, 3), dtype=np.uint8)

 # 添加一些图案
 # 红色矩形
 cv2.rectangle(image, (50, 50), (150, 120), (255, 0, 0), -1)

 # 绿色圆形
 cv2.circle(image, (250, 100), 50, (0, 255, 0), -1)

 # 蓝色文字
 cv2.putText(image, "OpenCV Test", (50, 250),
 cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

 # 添加渐变
 for i in range(width):
 color = int(255 * i / width)
 cv2.line(image, (i, 280), (i, 300), (color, color, color))

 return image

 def demonstrate_io_operations(self):
 """演示IO操作"""
 print(" 图像IO操作演示")
 print("=" * 50)

 # 1. 创建测试图像
 print("1 ⃣ 创建测试图像...")
 test_image = self.create_test_image()
 self.display_image_info(test_image, "test_image")

 # 2. 保存为不同格式
 print("\n2 ⃣ 保存为不同格式...")
 formats = ['jpg', 'png', 'bmp']
 qualities = [95, 90, 85]

 for fmt, quality in zip(formats, qualities):
 output_path = f"test_output.{fmt}"
 self.save_image(test_image, output_path, quality)

 if os.path.exists(output_path):
 size = os.path.getsize(output_path) / 1024  # KB
 print(".1f")

 # 3. 读取并比较
 print("\n3 ⃣ 读取并比较不同格式...")
 for fmt in formats:
 try:
 img = self.read_image(f"test_output.{fmt}")
 print(f"  {fmt.upper()}格式读取成功: {img.shape}")
 except Exception as e:
 print(f"  {fmt.upper()}格式读取失败: {e}")

 # 4. 批量转换演示（如果有测试目录）
 print("\n4 ⃣ 批量转换演示...")
 if os.path.exists("test_images"):
 self.batch_convert_format("test_images", "converted_images", "png")
 else:
 print(" 跳过批量转换（无测试目录）")

 # 清理临时文件
 for fmt in formats:
 path = f"test_output.{fmt}"
 if os.path.exists(path):
 os.remove(path)

 print("\n  IO操作演示完成！")

 def analyze_image_formats(self):
 """分析不同图像格式的特点"""
 print("  图像格式分析")
 print("=" * 50)

 # 创建测试图像
 test_image = self.create_test_image(800, 600)

 formats_info = {
 'jpg': {'desc': '有损压缩，文件小', 'quality': 95},
 'png': {'desc': '无损压缩，支持透明', 'quality': None},
 'bmp': {'desc': '无压缩，文件大', 'quality': None},
 'tiff': {'desc': '专业格式，支持多页', 'quality': None}
 }

 results = []

 for fmt, info in formats_info.items():
 output_path = f"format_test.{fmt}"

 try:
 if info['quality'] is not None:
 self.save_image(test_image, output_path, info['quality'])
 else:
 self.save_image(test_image, output_path)

 if os.path.exists(output_path):
 size_kb = os.path.getsize(output_path) / 1024
 results.append({
 'format': fmt.upper(),
 'size_kb': size_kb,
 'description': info['desc']
 })

 os.remove(output_path)

 except Exception as e:
 print(f"  {fmt.upper()}格式测试失败: {e}")

 # 显示结果表格
 if results:
 print("
  格式对比:" print("<8" print("-" * 50)

 for result in results:
 print("<8"
 print("\n  建议:")
 print("• JPG: 照片和自然图像，注重文件大小")
 print("• PNG: 图形和需要透明度的图像")
 print("• BMP: 无损保存，文件较大")
 print("• TIFF: 专业应用，支持高质量")

 def interactive_format_converter(self):
 """交互式格式转换器"""
 print("  交互式图像格式转换器")
 print("=" * 50)

 # 获取用户输入
 input_path = input("请输入源图像路径: ").strip()
 if not input_path:
 print("使用默认测试图像")
 test_img = self.create_test_image()
 input_path = "temp_test_image.jpg"
 cv2.imwrite(input_path, cv2.cvtColor(test_img, cv2.COLOR_RGB2BGR))

 target_format = input("请输入目标格式 (jpg/png/bmp/tiff): ").strip().lower()
 if target_format not in ['jpg', 'png', 'bmp', 'tiff']:
 target_format = 'png'
 print("使用默认格式: PNG")

 quality = 95
 if target_format in ['jpg', 'jpeg']:
 quality_input = input("请输入JPEG质量 (0-100): ").strip()
 try:
 quality = int(quality_input)
 quality = max(0, min(100, quality))
 except:
 print("使用默认质量: 95")

 try:
 # 读取图像
 image = self.read_image(input_path)
 print(f"  成功读取图像: {image.shape}")

 # 生成输出路径
 input_name = Path(input_path).stem
 output_path = f"{input_name}_converted.{target_format}"

 # 保存图像
 self.save_image(image, output_path, quality)

 # 显示结果
 if os.path.exists(output_path):
 orig_size = os.path.getsize(input_path) / 1024
 new_size = os.path.getsize(output_path) / 1024
 ratio = new_size / orig_size if orig_size > 0 else 1

 print("
  转换成功!" print(".1f" print(".1f" print(".2f" print(f"  输出文件: {output_path}")

 except Exception as e:
 print(f"  转换失败: {e}")

 # 清理临时文件
 if input_path.startswith("temp_"):
 try:
 os.remove(input_path)
 except:
 pass


def main():
 """主函数"""
 print(" 图像IO基础示例 - 图像输入输出项目示例")
 print("=" * 50)
 print("展示图像的读取、显示、保存等基本IO操作")
 print("=" * 50)

 import argparse
 parser = argparse.ArgumentParser(description='图像IO基础示例')
 parser.add_argument('--demo', choices=['io', 'formats', 'convert'],
 help='运行演示模式')
 parser.add_argument('--input', help='输入图像路径')
 parser.add_argument('--output', help='输出图像路径')
 parser.add_argument('--format', choices=['jpg', 'png', 'bmp', 'tiff'],
 default='png', help='目标格式')

 args = parser.parse_args()

 handler = ImageIOHandler()

 try:
 if args.demo == 'formats':
 # 格式分析演示
 handler.analyze_image_formats()

 elif args.demo == 'convert':
 # 交互式转换
 handler.interactive_format_converter()

 elif args.input and args.output:
 # 转换指定文件
 image = handler.read_image(args.input)
 handler.display_image_info(image, args.input)
 handler.save_image(image, args.output)

 else:
 # 默认IO演示
 print("运行图像IO操作演示...")
 handler.demonstrate_io_operations()

 except Exception as e:
 print(f"程序运行出错: {e}")

 print("\n使用方法:")
 print("1. IO演示: python 03-01-image_io_basics.py --demo io")
 print("2. 格式分析: python 03-01-image_io_basics.py --demo formats")
 print("3. 交互转换: python 03-01-image_io_basics.py --demo convert")
 print("4. 文件转换: python 03-01-image_io_basics.py --input img.jpg --output out.png")


if __name__ == "__main__":
 main()
