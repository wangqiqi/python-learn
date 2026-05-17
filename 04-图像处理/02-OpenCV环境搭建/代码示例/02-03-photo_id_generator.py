#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
魔法证件照生成器 - 图像处理项目示例
展示魔法证件照生成器的核心功能和应用

功能特性：
- 魔法证件照生成器的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
魔法证件照生成器 - OpenCV基础项目示例
使用OpenCV的基本图像操作功能，创建一个智能的证件照生成器

功能特性：
- 图像加载和显示
- 图像缩放和裁剪
- 色彩空间转换
- 几何变换（旋转、翻转）
- 批量处理能力
- 证件照规格标准化

作者：图像处理魔法学院

import glob
import argparse
import os
from PIL import Image, ImageDraw, ImageFont
import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class PhotoIDGenerator:
 """魔法证件照生成器"""

 def __init__(self):
 self.original_image = None
 self.processed_image = None
 self.photo_specs = {
 '一寸': {'size': (295, 413), 'ratio': 0.714},  # 295x413像素，宽高比约0.714
 '二寸': {'size': (413, 579), 'ratio': 0.714},  # 413x579像素
 '小一寸': {'size': (260, 378), 'ratio': 0.689},  # 260x378像素
 '大一寸': {'size': (390, 567), 'ratio': 0.688},  # 390x567像素
 }

 def load_image(self, image_path):
 """加载图像并进行基础预处理"""
 if not os.path.exists(image_path):
 raise FileNotFoundError(f"图像文件不存在: {image_path}")

 # 使用OpenCV读取图像
 self.original_image = cv2.imread(image_path)

 if self.original_image is None:
 raise ValueError(f"无法读取图像: {image_path}")

 # 转换为RGB格式（OpenCV默认是BGR）
 self.original_image = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2RGB)
 self.processed_image = self.original_image.copy()

 print(f"图像加载成功，大小: {self.original_image.shape}")
 return self.original_image

 def resize_image(self, target_size, maintain_aspect_ratio=True):
 """调整图像大小"""
 if self.original_image is None:
 raise ValueError("请先加载图像")

 height, width = self.original_image.shape[:2]

 if maintain_aspect_ratio:
 # 保持宽高比的缩放
 aspect_ratio = width / height

 if width > height:
 # 宽大于高，以宽度为基准
 new_width = target_size[0]
 new_height = int(new_width / aspect_ratio)
 else:
 # 高大于宽，以高度为基准
 new_height = target_size[1]
 new_width = int(new_height * aspect_ratio)

 # 确保不超过目标尺寸
 if new_width > target_size[0]:
 new_width = target_size[0]
 new_height = int(new_width / aspect_ratio)
 if new_height > target_size[1]:
 new_height = target_size[1]
 new_width = int(new_height * aspect_ratio)

 resized = cv2.resize(self.original_image, (new_width, new_height), interpolation=cv2.INTER_LINEAR)
 else:
 # 不保持宽高比的缩放
 resized = cv2.resize(self.original_image, target_size, interpolation=cv2.INTER_LINEAR)

 self.processed_image = resized
 return resized

 def crop_to_standard_ratio(self, target_ratio):
 """裁剪图像到标准宽高比"""
 if self.original_image is None:
 raise ValueError("请先加载图像")

 height, width = self.original_image.shape[:2]
 current_ratio = width / height

 if abs(current_ratio - target_ratio) < 0.01:
 # 比例已经合适，无需裁剪
 self.processed_image = self.original_image.copy()
 return self.processed_image

 if current_ratio > target_ratio:
 # 图像过宽，需要裁剪宽度
 new_width = int(height * target_ratio)
 offset = (width - new_width) // 2
 cropped = self.original_image[:, offset:offset + new_width]
 else:
 # 图像过高，需要裁剪高度
 new_height = int(width / target_ratio)
 offset = (height - new_height) // 2
 cropped = self.original_image[offset:offset + new_height, :]

 self.processed_image = cropped
 return cropped

 def create_photo_id(self, spec_name='一寸', background_color=(255, 255, 255)):
 """创建标准证件照"""
 if spec_name not in self.photo_specs:
 raise ValueError(f"不支持的规格: {spec_name}。支持的规格: {list(self.photo_specs.keys())}")

 spec = self.photo_specs[spec_name]

 # 首先裁剪到标准比例
 self.crop_to_standard_ratio(spec['ratio'])

 # 然后调整到标准尺寸
 self.resize_image(spec['size'], maintain_aspect_ratio=True)

 # 创建带有背景的证件照
 final_size = spec['size']
 photo_id = np.full((final_size[1], final_size[0], 3), background_color, dtype=np.uint8)

 # 将处理后的图像居中放置
 h, w = self.processed_image.shape[:2]
 x_offset = (final_size[0] - w) // 2
 y_offset = (final_size[1] - h) // 2

 photo_id[y_offset:y_offset+h, x_offset:x_offset+w] = self.processed_image

 self.processed_image = photo_id
 return photo_id

 def add_border(self, border_width=5, border_color=(0, 0, 0)):
 """为证件照添加边框"""
 if self.processed_image is None:
 raise ValueError("请先处理图像")

 # 创建带有边框的图像
 h, w = self.processed_image.shape[:2]
 bordered = np.full((h + 2*border_width, w + 2*border_width, 3), border_color, dtype=np.uint8)
 bordered[border_width:border_width+h, border_width:border_width+w] = self.processed_image

 self.processed_image = bordered
 return bordered

 def convert_to_grayscale(self):
 """转换为灰度图像"""
 if self.processed_image is None:
 raise ValueError("请先处理图像")

 gray = cv2.cvtColor(self.processed_image, cv2.COLOR_RGB2GRAY)
 # 转换回3通道以保持一致性
 gray_3ch = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)
 self.processed_image = gray_3ch
 return gray_3ch

 def rotate_image(self, angle):
 """旋转图像"""
 if self.processed_image is None:
 raise ValueError("请先处理图像")

 height, width = self.processed_image.shape[:2]
 center = (width // 2, height // 2)

 # 计算旋转矩阵
 rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)

 # 计算旋转后的图像尺寸
 cos = np.abs(rotation_matrix[0, 0])
 sin = np.abs(rotation_matrix[0, 1])

 new_width = int((height * sin) + (width * cos))
 new_height = int((height * cos) + (width * sin))

 # 调整旋转矩阵以考虑平移
 rotation_matrix[0, 2] += (new_width / 2) - center[0]
 rotation_matrix[1, 2] += (new_height / 2) - center[1]

 # 应用旋转
 rotated = cv2.warpAffine(self.processed_image, rotation_matrix, (new_width, new_height),
 borderValue=(255, 255, 255))

 self.processed_image = rotated
 return rotated

 def flip_image(self, flip_code=1):
 """翻转图像"""
 if self.processed_image is None:
 raise ValueError("请先处理图像")

 # flip_code: 0=垂直翻转, 1=水平翻转, -1=同时翻转
 flipped = cv2.flip(self.processed_image, flip_code)
 self.processed_image = flipped
 return flipped

 def batch_process(self, input_folder, output_folder, spec_name='一寸',
 add_border=True, border_width=5):
 """批量处理文件夹中的所有图像"""
 if not os.path.exists(input_folder):
 raise FileNotFoundError(f"输入文件夹不存在: {input_folder}")

 # 创建输出文件夹
 os.makedirs(output_folder, exist_ok=True)

 # 获取所有图像文件
 image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.bmp', '*.tiff']
 image_files = []
 for ext in image_extensions:
 image_files.extend(glob.glob(os.path.join(input_folder, ext)))

 print(f"找到 {len(image_files)} 个图像文件待处理")

 processed_count = 0
 for image_file in image_files:
 try:
 # 加载图像
 self.load_image(image_file)

 # 创建证件照
 self.create_photo_id(spec_name)

 # 添加边框（可选）
 if add_border:
 self.add_border(border_width)

 # 保存结果
 filename = os.path.splitext(os.path.basename(image_file))[0]
 output_path = os.path.join(output_folder, f"{filename}_id_{spec_name}.jpg")
 self.save_image(output_path)

 processed_count += 1
 print(f"处理完成: {os.path.basename(image_file)} -> {os.path.basename(output_path)}")

 except Exception as e:
 print(f"处理失败 {os.path.basename(image_file)}: {e}")
 continue

 print(f"批量处理完成，共处理 {processed_count} 个文件")
 return processed_count

 def show_comparison(self, titles=None):
 """显示原始图像和处理后的图像对比"""
 if self.original_image is None:
 raise ValueError("请先加载图像")

 images = [self.original_image]
 image_titles = ['原始图像']

 if self.processed_image is not None:
 images.append(self.processed_image)
 image_titles.append('处理后图像')

 if titles:
 image_titles = titles[:len(images)] + image_titles[len(titles):]

 plt.figure(figsize=(15, 8))

 for i, (img, title) in enumerate(zip(images, image_titles)):
 plt.subplot(1, len(images), i+1)
 if len(img.shape) == 3:
 plt.imshow(img)
 else:
 plt.imshow(img, cmap='gray')
 plt.title(title)
 plt.axis('off')

 plt.tight_layout()
 plt.show()

 def save_image(self, output_path):
 """保存处理后的图像"""
 if self.processed_image is None:
 raise ValueError("没有可保存的图像")

 # 确保输出目录存在
 output_dir = os.path.dirname(output_path)
 if output_dir and not os.path.exists(output_dir):
 os.makedirs(output_dir)

 # OpenCV保存时需要转换为BGR格式
 if len(self.processed_image.shape) == 3:
 save_image = cv2.cvtColor(self.processed_image, cv2.COLOR_RGB2BGR)
 else:
 save_image = self.processed_image

 cv2.imwrite(output_path, save_image)
 print(f"图像已保存至: {output_path}")


def create_demo_image():
 """创建一个演示用的虚拟人像图像"""
 # 创建一个渐变背景
 img = np.zeros((600, 400, 3), dtype=np.uint8)

 # 创建渐变背景
 for i in range(600):
 for j in range(400):
 img[i, j] = [int(255 * (i/600)), int(255 * (j/400)), 150]

 # 绘制一个简单的头像
 center = (200, 200)
 cv2.circle(img, center, 80, (255, 200, 150), -1)  # 脸

 # 眼睛
 cv2.circle(img, (180, 180), 8, (255, 255, 255), -1)
 cv2.circle(img, (220, 180), 8, (255, 255, 255), -1)
 cv2.circle(img, (180, 180), 4, (0, 0, 0), -1)
 cv2.circle(img, (220, 180), 4, (0, 0, 0), -1)

 # 嘴巴
 cv2.ellipse(img, (200, 220), (20, 10), 0, 0, 180, (200, 100, 100), 2)

 # 头发
 cv2.ellipse(img, (200, 160), (60, 40), 0, 180, 360, (100, 50, 0), -1)

 return img


def demo_single_photo():
 """演示单个照片处理"""
 print("演示单个照片处理...")

 # 创建证件照生成器
 generator = PhotoIDGenerator()

 # 创建演示图像
 demo_img = create_demo_image()
 cv2.imwrite('demo_photo.jpg', cv2.cvtColor(demo_img, cv2.COLOR_RGB2BGR))

 # 加载图像
 generator.load_image('demo_photo.jpg')

 # 创建一寸证件照
 generator.create_photo_id('一寸')
 generator.add_border(border_width=10, border_color=(0, 0, 0))

 # 显示对比
 generator.show_comparison(['原始照片', '一寸证件照'])

 # 保存结果
 generator.save_image('demo_id_photo.jpg')

 # 清理临时文件
 if os.path.exists('demo_photo.jpg'):
 os.remove('demo_photo.jpg')


def demo_different_specs():
 """演示不同规格的证件照"""
 print("演示不同规格的证件照...")

 # 创建证件照生成器
 generator = PhotoIDGenerator()

 # 创建演示图像
 demo_img = create_demo_image()
 cv2.imwrite('demo_photo.jpg', cv2.cvtColor(demo_img, cv2.COLOR_RGB2BGR))

 # 加载图像
 generator.load_image('demo_photo.jpg')

 plt.figure(figsize=(15, 10))

 # 生成不同规格的证件照
 specs = ['小一寸', '一寸', '大一寸', '二寸']
 for i, spec in enumerate(specs):
 # 重新加载图像
 generator.load_image('demo_photo.jpg')

 # 创建指定规格的证件照
 generator.create_photo_id(spec)
 generator.add_border(border_width=5)

 # 显示结果
 plt.subplot(2, 2, i+1)
 plt.imshow(generator.processed_image)
 plt.title(f'{spec}证件照\n{generator.photo_specs[spec]["size"][0]}x{generator.photo_specs[spec]["size"][1]}像素')
 plt.axis('off')

 plt.tight_layout()
 plt.savefig('different_specs_demo.png', dpi=300, bbox_inches='tight')
 plt.show()

 # 清理临时文件
 if os.path.exists('demo_photo.jpg'):
 os.remove('demo_photo.jpg')


def demo_batch_processing():
 """演示批量处理"""
 print("演示批量处理...")

 # 创建一些测试图像
 test_images_dir = 'test_images'
 os.makedirs(test_images_dir, exist_ok=True)

 # 生成5张不同的测试图像
 for i in range(5):
 # 创建不同颜色的头像
 img = create_demo_image()

 # 修改颜色以区分不同图像
 color_shift = i * 50
 img = np.clip(img + color_shift, 0, 255).astype(np.uint8)

 # 保存测试图像
 cv2.imwrite(f'{test_images_dir}/test_photo_{i+1}.jpg', cv2.cvtColor(img, cv2.COLOR_RGB2BGR))

 # 创建输出目录
 output_dir = 'id_photos_output'
 os.makedirs(output_dir, exist_ok=True)

 # 创建证件照生成器
 generator = PhotoIDGenerator()

 # 批量处理
 processed_count = generator.batch_process(test_images_dir, output_dir, '一寸')

 print(f"批量处理完成，共处理了 {processed_count} 张照片")

 # 显示一些处理结果
 plt.figure(figsize=(15, 6))

 for i in range(min(5, processed_count)):
 # 读取原始图像
 original = cv2.imread(f'{test_images_dir}/test_photo_{i+1}.jpg')
 original = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)

 # 读取处理后的图像
 processed = cv2.imread(f'{output_dir}/test_photo_{i+1}_id_一寸.jpg')
 processed = cv2.cvtColor(processed, cv2.COLOR_BGR2RGB)

 plt.subplot(2, 5, i+1)
 plt.imshow(original)
 plt.title(f'原始照片 {i+1}')
 plt.axis('off')

 plt.subplot(2, 5, i+6)
 plt.imshow(processed)
 plt.title(f'证件照 {i+1}')
 plt.axis('off')

 plt.tight_layout()
 plt.savefig('batch_processing_demo.png', dpi=300, bbox_inches='tight')
 plt.show()

 print("批量处理演示完成，结果已保存")


def demo_image_operations():
 """演示基本的图像操作"""
 print("演示基本的图像操作...")

 # 创建证件照生成器
 generator = PhotoIDGenerator()

 # 创建演示图像
 demo_img = create_demo_image()
 cv2.imwrite('demo_photo.jpg', cv2.cvtColor(demo_img, cv2.COLOR_RGB2BGR))

 # 加载图像
 generator.load_image('demo_photo.jpg')

 plt.figure(figsize=(15, 10))

 # 显示原始图像
 plt.subplot(2, 3, 1)
 plt.imshow(generator.original_image)
 plt.title('原始图像')
 plt.axis('off')

 # 灰度化
 generator.convert_to_grayscale()
 plt.subplot(2, 3, 2)
 plt.imshow(generator.processed_image)
 plt.title('灰度化')
 plt.axis('off')

 # 重新加载并旋转
 generator.load_image('demo_photo.jpg')
 generator.rotate_image(15)
 plt.subplot(2, 3, 3)
 plt.imshow(generator.processed_image)
 plt.title('旋转15度')
 plt.axis('off')

 # 重新加载并水平翻转
 generator.load_image('demo_photo.jpg')
 generator.flip_image(1)  # 水平翻转
 plt.subplot(2, 3, 4)
 plt.imshow(generator.processed_image)
 plt.title('水平翻转')
 plt.axis('off')

 # 重新加载并垂直翻转
 generator.load_image('demo_photo.jpg')
 generator.flip_image(0)  # 垂直翻转
 plt.subplot(2, 3, 5)
 plt.imshow(generator.processed_image)
 plt.title('垂直翻转')
 plt.axis('off')

 # 重新加载并创建证件照
 generator.load_image('demo_photo.jpg')
 generator.create_photo_id('一寸')
 plt.subplot(2, 3, 6)
 plt.imshow(generator.processed_image)
 plt.title('一寸证件照')
 plt.axis('off')

 plt.tight_layout()
 plt.savefig('image_operations_demo.png', dpi=300, bbox_inches='tight')
 plt.show()

 # 清理临时文件
 if os.path.exists('demo_photo.jpg'):
 os.remove('demo_photo.jpg')


def interactive_demo():
 """交互式演示"""
 print("魔法证件照生成器 - 交互式演示")
 print("=" * 40)

 # 创建证件照生成器
 generator = PhotoIDGenerator()

 # 显示支持的规格
 print("支持的证件照规格:")
 for spec_name, spec_info in generator.photo_specs.items():
 print(f"  {spec_name}: {spec_info['size'][0]}x{spec_info['size'][1]}像素")

 while True:
 print("\n请选择操作:")
 print("1. 处理单张照片")
 print("2. 批量处理照片")
 print("3. 查看规格信息")
 print("4. 退出")

 choice = input("请输入选择 (1-4): ").strip()

 if choice == '1':
 # 处理单张照片
 image_path = input("请输入图像文件路径: ").strip()
 if not os.path.exists(image_path):
 print("文件不存在，请重新输入")
 continue

 spec_name = input("请输入规格名称 (一寸/二寸/小一寸/大一寸): ").strip()
 if spec_name not in generator.photo_specs:
 print("不支持的规格，使用默认的一寸规格")
 spec_name = '一寸'

 try:
 # 加载并处理图像
 generator.load_image(image_path)
 generator.create_photo_id(spec_name)
 generator.add_border()

 # 显示结果
 generator.show_comparison([f'原始图像', f'{spec_name}证件照'])

 # 询问是否保存
 save_choice = input("是否保存结果? (y/n): ").strip().lower()
 if save_choice == 'y':
 output_path = input("请输入保存路径: ").strip()
 generator.save_image(output_path)

 except Exception as e:
 print(f"处理失败: {e}")

 elif choice == '2':
 # 批量处理
 input_folder = input("请输入输入文件夹路径: ").strip()
 output_folder = input("请输入输出文件夹路径: ").strip()
 spec_name = input("请输入规格名称 (一寸/二寸/小一寸/大一寸): ").strip()

 if spec_name not in generator.photo_specs:
 print("不支持的规格，使用默认的一寸规格")
 spec_name = '一寸'

 try:
 processed_count = generator.batch_process(input_folder, output_folder, spec_name)
 print(f"批量处理完成，共处理 {processed_count} 张照片")
 except Exception as e:
 print(f"批量处理失败: {e}")

 elif choice == '3':
 # 显示规格信息
 print("\n证件照规格详情:")
 for spec_name, spec_info in generator.photo_specs.items():
 size = spec_info['size']
 ratio = spec_info['ratio']
 print(f"  {spec_name}:")
 print(f" 尺寸: {size[0]}x{size[1]}像素")
 print(f" 宽高比: {ratio:.3f}")
 print(f" 用途: 身份证、护照、证件等")

 elif choice == '4':
 print("感谢使用魔法证件照生成器！")
 break

 else:
 print("无效选择，请重新输入")


def main():
 """主函数"""
 print("  魔法证件照生成器 - OpenCV基础项目示例")
 print("=" * 50)
 print("使用OpenCV的基本图像操作功能，创建智能证件照生成器")
 print("=" * 50)

 # 检查是否以命令行参数方式运行
 parser = argparse.ArgumentParser(description='魔法证件照生成器')
 parser.add_argument('--demo', choices=['single', 'specs', 'batch', 'operations', 'interactive'],
 help='运行指定的演示模式')
 parser.add_argument('--input', help='输入图像路径')
 parser.add_argument('--output', help='输出图像路径')
 parser.add_argument('--spec', default='一寸', choices=['一寸', '二寸', '小一寸', '大一寸'],
 help='证件照规格')

 args = parser.parse_args()

 if args.demo:
 if args.demo == 'single':
 demo_single_photo()
 elif args.demo == 'specs':
 demo_different_specs()
 elif args.demo == 'batch':
 demo_batch_processing()
 elif args.demo == 'operations':
 demo_image_operations()
 elif args.demo == 'interactive':
 interactive_demo()
 elif args.input:
 # 处理指定的输入图像
 generator = PhotoIDGenerator()
 try:
 generator.load_image(args.input)
 generator.create_photo_id(args.spec)
 generator.add_border()

 if args.output:
 generator.save_image(args.output)
 else:
 generator.show_comparison([f'原始图像', f'{args.spec}证件照'])
 except Exception as e:
 print(f"处理失败: {e}")
 else:
 # 默认运行所有演示
 print("运行完整演示...")

 try:
 demo_single_photo()
 demo_different_specs()
 demo_image_operations()
 demo_batch_processing()

 print("\n" + "=" * 50)
 print("所有演示完成！生成的图像文件:")
 print("- demo_id_photo.jpg: 单张照片处理结果")
 print("- different_specs_demo.png: 不同规格对比")
 print("- image_operations_demo.png: 图像操作演示")
 print("- batch_processing_demo.png: 批量处理结果")
 print("- id_photos_output/: 批量处理输出目录")

 except Exception as e:
 print(f"演示过程中出现错误: {e}")

 print("\n如需交互式体验，请运行: python 02-project-photo_id_generator.py --demo interactive")


if __name__ == "__main__":
 main()
