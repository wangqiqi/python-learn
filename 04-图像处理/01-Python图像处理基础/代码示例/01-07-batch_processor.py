#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
批量图像处理器 - 图像处理项目示例
展示批量图像处理器的核心功能和应用

功能特性：
- 批量图像处理器的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


📦 项目3：批量图像处理器
魔法功能：
- 文件夹批量处理
- 多种格式支持
- ⚙  可配置参数
- 处理统计报告

魔法特色：企业级批量处理工具

from tqdm import tqdm
import concurrent.futures
import logging
from datetime import datetime
import argparse
import json
import os
from PIL import Image, ImageEnhance
import cv2
import numpy as np


# 配置日志
logging.basicConfig(level=logging.INFO,
 format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class BatchImageProcessor:
 """批量图像处理器"""

 def __init__(self, config_path=None):
 """初始化处理器"""
 self.config = self.load_config(config_path)
 self.stats = {
 'total_files': 0,
 'processed_files': 0,
 'failed_files': 0,
 'processing_time': 0,
 'start_time': None,
 'end_time': None
 }

 # 支持的图像格式
 self.supported_formats = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp', '.gif'}

 def load_config(self, config_path=None):
 """加载配置文件"""
 default_config = {
 'input_dir': './input',
 'output_dir': './output',
 'operations': {
 'resize': {'enabled': False, 'width': 800, 'height': 600},
 'convert_format': {'enabled': False, 'format': 'JPEG'},
 'adjust_quality': {'enabled': False, 'quality': 85},
 'enhance_color': {
 'enabled': False,
 'brightness': 1.0,
 'contrast': 1.0,
 'saturation': 1.0
 },
 'add_watermark': {'enabled': False, 'text': '', 'position': 'bottom_right'}
 },
 'parallel_processing': True,
 'max_workers': 4,
 'backup_original': True,
 'generate_report': True
 }

 if config_path and os.path.exists(config_path):
 try:
 with open(config_path, 'r', encoding='utf-8') as f:
 user_config = json.load(f)
 # 合并配置
 self.merge_config(default_config, user_config)
 logger.info(f"已加载配置文件: {config_path}")
 except Exception as e:
 logger.error(f"加载配置文件失败: {e}")

 return default_config

 def merge_config(self, base_config, user_config):
 """递归合并配置"""
 for key, value in user_config.items():
 if key in base_config and isinstance(base_config[key], dict) and isinstance(value, dict):
 self.merge_config(base_config[key], value)
 else:
 base_config[key] = value

 def find_image_files(self, directory):
 """查找目录中的所有图像文件"""
 image_files = []
 for root, dirs, files in os.walk(directory):
 for file in files:
 if any(file.lower().endswith(ext) for ext in self.supported_formats):
 image_files.append(os.path.join(root, file))
 return image_files

 def process_single_image(self, input_path, output_path):
 """处理单个图像"""
 try:
 # 使用PIL处理图像
 with Image.open(input_path) as img:
 original_format = img.format
 operations = self.config['operations']

 # 1. 调整尺寸
 if operations['resize']['enabled']:
 width = operations['resize']['width']
 height = operations['resize']['height']
 img = img.resize((width, height), Image.Resampling.LANCZOS)
 logger.debug(f"调整尺寸: {input_path} -> {width}x{height}")

 # 2. 色彩增强
 if operations['enhance_color']['enabled']:
 enhance_config = operations['enhance_color']

 if enhance_config['brightness'] != 1.0:
 img = ImageEnhance.Brightness(img).enhance(enhance_config['brightness'])

 if enhance_config['contrast'] != 1.0:
 img = ImageEnhance.Contrast(img).enhance(enhance_config['contrast'])

 if enhance_config['saturation'] != 1.0:
 img = ImageEnhance.Color(img).enhance(enhance_config['saturation'])

 logger.debug(f"色彩增强: {input_path}")

 # 3. 添加水印
 if operations['add_watermark']['enabled'] and operations['add_watermark']['text']:
 img = self.add_watermark(img, operations['add_watermark'])
 logger.debug(f"添加水印: {input_path}")

 # 4. 保存图像
 save_params = {}
 if operations['convert_format']['enabled']:
 target_format = operations['convert_format']['format'].upper()
 output_path = os.path.splitext(output_path)[0] + f'.{target_format.lower()}'
 else:
 target_format = original_format or 'JPEG'

 if target_format in ['JPEG', 'WEBP'] and operations['adjust_quality']['enabled']:
 save_params['quality'] = operations['adjust_quality']['quality']

 # 确保输出目录存在
 os.makedirs(os.path.dirname(output_path), exist_ok=True)

 img.save(output_path, target_format, **save_params)
 logger.debug(f"保存图像: {output_path}")

 return True, None

 except Exception as e:
 error_msg = f"处理失败 {input_path}: {str(e)}"
 logger.error(error_msg)
 return False, error_msg

 def add_watermark(self, img, watermark_config):
 """添加水印"""
 from PIL import ImageDraw, ImageFont

 # 创建绘图对象
 draw = ImageDraw.Draw(img)

 # 设置字体
 try:
 font = ImageFont.truetype("arial.ttf", 20)
 except:
 font = ImageFont.load_default()

 # 水印文本
 text = watermark_config['text']
 position = watermark_config['position']

 # 计算文本位置
 bbox = draw.textbbox((0, 0), text, font=font)
 text_width = bbox[2] - bbox[0]
 text_height = bbox[3] - bbox[1]

 width, height = img.size

 if position == 'bottom_right':
 x = width - text_width - 10
 y = height - text_height - 10
 elif position == 'bottom_left':
 x, y = 10, height - text_height - 10
 elif position == 'top_right':
 x, y = width - text_width - 10, 10
 elif position == 'top_left':
 x, y = 10, 10
 else:  # center
 x = (width - text_width) // 2
 y = (height - text_height) // 2

 # 添加半透明背景
 draw.rectangle([x-5, y-5, x+text_width+5, y+text_height+5],
 fill=(255, 255, 255, 128))

 # 绘制水印文字
 draw.text((x, y), text, fill=(0, 0, 0, 255), font=font)

 return img

 def process_batch(self):
 """批量处理图像"""
 start_time = datetime.now()
 self.stats['start_time'] = start_time.isoformat()

 # 查找输入文件
 input_dir = self.config['input_dir']
 if not os.path.exists(input_dir):
 logger.error(f"输入目录不存在: {input_dir}")
 return False

 image_files = self.find_image_files(input_dir)
 self.stats['total_files'] = len(image_files)

 if not image_files:
 logger.warning(f"在 {input_dir} 中没有找到支持的图像文件")
 return False

 logger.info(f"找到 {len(image_files)} 个图像文件待处理")

 # 准备输出目录
 output_dir = self.config['output_dir']
 os.makedirs(output_dir, exist_ok=True)

 # 备份原始文件（如果启用）
 if self.config.get('backup_original', True):
 backup_dir = os.path.join(output_dir, 'backup')
 self.backup_original_files(image_files, backup_dir)

 # 处理图像
 success_count = 0
 failed_files = []

 if self.config.get('parallel_processing', True):
 # 并行处理
 max_workers = self.config.get('max_workers', 4)
 with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
 # 准备任务
 futures = []
 for input_path in image_files:
 # 计算相对路径
 rel_path = os.path.relpath(input_path, input_dir)
 output_path = os.path.join(output_dir, rel_path)

 future = executor.submit(self.process_single_image, input_path, output_path)
 futures.append((future, input_path))

 # 显示进度条
 with tqdm(total=len(futures), desc="处理进度") as pbar:
 for future, input_path in futures:
 try:
 success, error = future.result(timeout=30)
 if success:
 success_count += 1
 else:
 failed_files.append((input_path, error))
 except Exception as e:
 failed_files.append((input_path, str(e)))
 pbar.update(1)
 else:
 # 串行处理
 with tqdm(total=len(image_files), desc="处理进度") as pbar:
 for input_path in image_files:
 rel_path = os.path.relpath(input_path, input_dir)
 output_path = os.path.join(output_dir, rel_path)

 success, error = self.process_single_image(input_path, output_path)
 if success:
 success_count += 1
 else:
 failed_files.append((input_path, error))
 pbar.update(1)

 # 更新统计信息
 end_time = datetime.now()
 self.stats.update({
 'processed_files': success_count,
 'failed_files': len(failed_files),
 'end_time': end_time.isoformat(),
 'processing_time': (end_time - start_time).total_seconds()
 })

 # 生成报告
 if self.config.get('generate_report', True):
 self.generate_report(failed_files)

 # 输出统计信息
 logger.info("=" * 50)
 logger.info("批量处理完成！")
 logger.info(f"总文件数: {self.stats['total_files']}")
 logger.info(f"成功处理: {self.stats['processed_files']}")
 logger.info(f"处理失败: {self.stats['failed_files']}")
 logger.info(".2f")
 logger.info("=" * 50)

 return success_count > 0

 def backup_original_files(self, file_list, backup_dir):
 """备份原始文件"""
 import shutil

 logger.info(f"备份原始文件到: {backup_dir}")
 for file_path in file_list:
 # 保持相对路径结构
 rel_path = os.path.relpath(file_path, self.config['input_dir'])
 backup_path = os.path.join(backup_dir, rel_path)

 # 确保备份目录存在
 os.makedirs(os.path.dirname(backup_path), exist_ok=True)

 # 复制文件
 shutil.copy2(file_path, backup_path)

 logger.info(f"已备份 {len(file_list)} 个原始文件")

 def generate_report(self, failed_files):
 """生成处理报告"""
 report = {
 'processing_stats': self.stats,
 'configuration': self.config,
 'failed_files': [{'file': f, 'error': e} for f, e in failed_files],
 'generated_at': datetime.now().isoformat()
 }

 report_path = os.path.join(self.config['output_dir'], 'processing_report.json')
 with open(report_path, 'w', encoding='utf-8') as f:
 json.dump(report, f, indent=2, ensure_ascii=False)

 logger.info(f"处理报告已生成: {report_path}")

 # 生成文本摘要
 summary_path = os.path.join(self.config['output_dir'], 'processing_summary.txt')
 with open(summary_path, 'w', encoding='utf-8') as f:
 f.write("批量图像处理报告\n")
 f.write("=" * 50 + "\n")
 f.write(f"处理开始时间: {self.stats['start_time']}\n")
 f.write(f"处理结束时间: {self.stats['end_time']}\n")
 f.write(".2f")
 f.write(f"总文件数: {self.stats['total_files']}\n")
 f.write(f"成功处理: {self.stats['processed_files']}\n")
 f.write(f"处理失败: {self.stats['failed_files']}\n")
 f.write("\n失败文件列表:\n")
 for file_path, error in failed_files:
 f.write(f"  - {file_path}: {error}\n")

 logger.info(f"处理摘要已生成: {summary_path}")

def main():
 """主函数"""
 parser = argparse.ArgumentParser(description='批量图像处理器')
 parser.add_argument('--config', '-c', help='配置文件路径')
 parser.add_argument('--input', '-i', help='输入目录')
 parser.add_argument('--output', '-o', help='输出目录')

 args = parser.parse_args()

 # 创建处理器
 processor = BatchImageProcessor(args.config)

 # 命令行参数覆盖配置
 if args.input:
 processor.config['input_dir'] = args.input
 if args.output:
 processor.config['output_dir'] = args.output

 # 开始处理
 success = processor.process_batch()

 if success:
 print("  批量图像处理完成！")
 return 0
 else:
 print("  批量图像处理失败！")
 return 1

if __name__ == "__main__":
 exit(main())
