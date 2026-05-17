#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
图像处理模块

该模块负责照片的编辑和处理功能。
"""

import os
import numpy as np
import cv2
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
import matplotlib.pyplot as plt

class ImageProcessor:
    """图像处理器类"""
    
    def __init__(self, config=None):
        """初始化图像处理器"""
        self.config = config
        
    def load_image(self, image_path):
        """加载图像
        
        参数:
            image_path: 图像的路径
        
        返回:
            加载的图像（PIL Image对象），如果加载失败则返回None
        """
        try:
            image = Image.open(image_path)
            return image
        except Exception as e:
            print(f"加载图像失败 '{image_path}': {str(e)}")
            return None
    
    def save_image(self, image, image_path, format=None, quality=95):
        """保存图像
        
        参数:
            image: PIL Image对象
            image_path: 保存的路径
            format: 图像格式，如果为None则从文件扩展名推断
            quality: 保存质量（1-100），适用于JPEG格式
        
        返回:
            是否保存成功
        """
        try:
            # 确保目录存在
            dir_path = os.path.dirname(image_path)
            if dir_path and not os.path.exists(dir_path):
                os.makedirs(dir_path)
            
            # 保存图像
            if format is None:
                image.save(image_path, quality=quality)
            else:
                image.save(image_path, format=format, quality=quality)
            
            return True
        except Exception as e:
            print(f"保存图像失败 '{image_path}': {str(e)}")
            return False
    
    def resize_image(self, image, width=None, height=None, keep_aspect_ratio=True, interpolation=Image.LANCZOS):
        """调整图像大小
        
        参数:
            image: PIL Image对象
            width: 新的宽度
            height: 新的高度
            keep_aspect_ratio: 是否保持宽高比
            interpolation: 插值方法
        
        返回:
            调整大小后的图像
        """
        try:
            if width is None and height is None:
                return image
            
            if keep_aspect_ratio:
                # 获取原始尺寸
                orig_width, orig_height = image.size
                
                if width is not None and height is None:
                    # 按宽度缩放
                    ratio = width / orig_width
                    new_height = int(orig_height * ratio)
                    return image.resize((width, new_height), interpolation)
                elif height is not None and width is None:
                    # 按高度缩放
                    ratio = height / orig_height
                    new_width = int(orig_width * ratio)
                    return image.resize((new_width, height), interpolation)
                else:
                    # 同时指定了宽度和高度，使用最小的比例
                    ratio = min(width / orig_width, height / orig_height)
                    new_width = int(orig_width * ratio)
                    new_height = int(orig_height * ratio)
                    return image.resize((new_width, new_height), interpolation)
            else:
                # 不保持宽高比，直接调整到指定尺寸
                return image.resize((width, height), interpolation)
        except Exception as e:
            print(f"调整图像大小失败: {str(e)}")
            return image
    
    def crop_image(self, image, left, top, right, bottom):
        """裁剪图像
        
        参数:
            image: PIL Image对象
            left: 左边界
            top: 上边界
            right: 右边界
            bottom: 下边界
        
        返回:
            裁剪后的图像
        """
        try:
            return image.crop((left, top, right, bottom))
        except Exception as e:
            print(f"裁剪图像失败: {str(e)}")
            return image
    
    def rotate_image(self, image, angle, expand=True, fillcolor=None):
        """旋转图像
        
        参数:
            image: PIL Image对象
            angle: 旋转角度（度）
            expand: 是否扩展画布以适应整个旋转后的图像
            fillcolor: 填充颜色，如果为None则使用背景色
        
        返回:
            旋转后的图像
        """
        try:
            if fillcolor is not None:
                return image.rotate(angle, expand=expand, fillcolor=fillcolor)
            else:
                return image.rotate(angle, expand=expand)
        except Exception as e:
            print(f"旋转图像失败: {str(e)}")
            return image
    
    def flip_image(self, image, direction='horizontal'):
        """翻转图像
        
        参数:
            image: PIL Image对象
            direction: 翻转方向，'horizontal'（水平）或 'vertical'（垂直）
        
        返回:
            翻转后的图像
        """
        try:
            if direction == 'horizontal':
                return ImageOps.mirror(image)
            elif direction == 'vertical':
                return ImageOps.flip(image)
            else:
                print(f"未知的翻转方向: {direction}")
                return image
        except Exception as e:
            print(f"翻转图像失败: {str(e)}")
            return image
    
    def adjust_brightness(self, image, factor):
        """调整图像亮度
        
        参数:
            image: PIL Image对象
            factor: 亮度调整因子，1.0表示原始亮度，大于1增加亮度，小于1降低亮度
        
        返回:
            调整亮度后的图像
        """
        try:
            enhancer = ImageEnhance.Brightness(image)
            return enhancer.enhance(factor)
        except Exception as e:
            print(f"调整亮度失败: {str(e)}")
            return image
    
    def adjust_contrast(self, image, factor):
        """调整图像对比度
        
        参数:
            image: PIL Image对象
            factor: 对比度调整因子，1.0表示原始对比度，大于1增加对比度，小于1降低对比度
        
        返回:
            调整对比度后的图像
        """
        try:
            enhancer = ImageEnhance.Contrast(image)
            return enhancer.enhance(factor)
        except Exception as e:
            print(f"调整对比度失败: {str(e)}")
            return image
    
    def adjust_saturation(self, image, factor):
        """调整图像饱和度
        
        参数:
            image: PIL Image对象
            factor: 饱和度调整因子，1.0表示原始饱和度，大于1增加饱和度，小于1降低饱和度
        
        返回:
            调整饱和度后的图像
        """
        try:
            enhancer = ImageEnhance.Color(image)
            return enhancer.enhance(factor)
        except Exception as e:
            print(f"调整饱和度失败: {str(e)}")
            return image
    
    def adjust_sharpness(self, image, factor):
        """调整图像锐度
        
        参数:
            image: PIL Image对象
            factor: 锐度调整因子，1.0表示原始锐度，大于1增加锐度，小于1降低锐度
        
        返回:
            调整锐度后的图像
        """
        try:
            enhancer = ImageEnhance.Sharpness(image)
            return enhancer.enhance(factor)
        except Exception as e:
            print(f"调整锐度失败: {str(e)}")
            return image
    
    def convert_to_grayscale(self, image):
        """将图像转换为灰度图
        
        参数:
            image: PIL Image对象
        
        返回:
            灰度图
        """
        try:
            return image.convert('L')
        except Exception as e:
            print(f"转换为灰度图失败: {str(e)}")
            return image
    
    def apply_sepia(self, image):
        """应用棕褐色调滤镜
        
        参数:
            image: PIL Image对象
        
        返回:
            应用棕褐色调后的图像
        """
        try:
            # 转换为RGB模式
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # 创建棕褐色调滤镜
            sepia = Image.new('RGB', image.size)
            width, height = image.size
            
            for x in range(width):
                for y in range(height):
                    r, g, b = image.getpixel((x, y))
                    
                    # 计算棕褐色调的值
                    tr = int(0.393 * r + 0.769 * g + 0.189 * b)
                    tg = int(0.349 * r + 0.686 * g + 0.168 * b)
                    tb = int(0.272 * r + 0.534 * g + 0.131 * b)
                    
                    # 确保值在0-255范围内
                    tr = min(255, tr)
                    tg = min(255, tg)
                    tb = min(255, tb)
                    
                    sepia.putpixel((x, y), (tr, tg, tb))
            
            return sepia
        except Exception as e:
            print(f"应用棕褐色调失败: {str(e)}")
            return image
    
    def apply_blur(self, image, radius=2):
        """应用模糊滤镜
        
        参数:
            image: PIL Image对象
            radius: 模糊半径
        
        返回:
            应用模糊后的图像
        """
        try:
            return image.filter(ImageFilter.GaussianBlur(radius=radius))
        except Exception as e:
            print(f"应用模糊滤镜失败: {str(e)}")
            return image
    
    def apply_sharpen(self, image):
        """应用锐化滤镜
        
        参数:
            image: PIL Image对象
        
        返回:
            应用锐化后的图像
        """
        try:
            return image.filter(ImageFilter.SHARPEN)
        except Exception as e:
            print(f"应用锐化滤镜失败: {str(e)}")
            return image
    
    def apply_edge_detection(self, image):
        """应用边缘检测
        
        参数:
            image: PIL Image对象
        
        返回:
            边缘检测后的图像
        """
        try:
            # 转换为numpy数组
            img_array = np.array(image)
            
            # 如果是彩色图像，转换为灰度图
            if len(img_array.shape) == 3:
                img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            
            # 应用Canny边缘检测
            edges = cv2.Canny(img_array, 100, 200)
            
            # 转换回PIL图像
            return Image.fromarray(edges)
        except Exception as e:
            print(f"应用边缘检测失败: {str(e)}")
            return image
    
    def apply_threshold(self, image, threshold=128):
        """应用阈值处理
        
        参数:
            image: PIL Image对象
            threshold: 阈值
        
        返回:
            阈值处理后的图像
        """
        try:
            # 转换为灰度图
            if image.mode != 'L':
                image = image.convert('L')
            
            # 应用阈值处理
            return image.point(lambda x: 255 if x > threshold else 0, '1')
        except Exception as e:
            print(f"应用阈值处理失败: {str(e)}")
            return image
    
    def adjust_colors(self, image, r_factor=1.0, g_factor=1.0, b_factor=1.0):
        """调整图像的颜色通道
        
        参数:
            image: PIL Image对象
            r_factor: 红色通道调整因子
            g_factor: 绿色通道调整因子
            b_factor: 蓝色通道调整因子
        
        返回:
            调整颜色后的图像
        """
        try:
            # 转换为RGB模式
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # 转换为numpy数组
            img_array = np.array(image)
            
            # 调整各个颜色通道
            img_array[:,:,0] = np.clip(img_array[:,:,0] * r_factor, 0, 255)  # 红色通道
            img_array[:,:,1] = np.clip(img_array[:,:,1] * g_factor, 0, 255)  # 绿色通道
            img_array[:,:,2] = np.clip(img_array[:,:,2] * b_factor, 0, 255)  # 蓝色通道
            
            # 转换回PIL图像
            return Image.fromarray(img_array.astype(np.uint8))
        except Exception as e:
            print(f"调整颜色通道失败: {str(e)}")
            return image
    
    def add_text(self, image, text, position, font=None, size=20, color=(255, 255, 255), background_color=None):
        """在图像上添加文本
        
        参数:
            image: PIL Image对象
            text: 要添加的文本
            position: 文本位置 (x, y)
            font: 字体对象
            size: 字体大小
            color: 文本颜色
            background_color: 背景颜色，如果为None则没有背景
        
        返回:
            添加文本后的图像
        """
        try:
            # 转换为RGB模式
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # 创建一个可编辑的图像副本
            result = image.copy()
            
            # 导入PIL的ImageDraw模块
            from PIL import ImageDraw
            draw = ImageDraw.Draw(result)
            
            # 如果没有提供字体，使用默认字体
            if font is None:
                # 尝试使用PIL的默认字体
                try:
                    from PIL import ImageFont
                    # 使用PIL的默认字体（可能需要根据系统调整）
                    font = ImageFont.load_default()
                except:
                    font = None
            
            # 如果有背景颜色，先绘制背景
            if background_color is not None and font is not None:
                # 获取文本的尺寸
                text_width, text_height = draw.textsize(text, font=font)
                
                # 计算背景的位置和大小
                bg_x, bg_y = position
                bg_width = text_width + 10  # 添加一些边距
                bg_height = text_height + 10
                
                # 绘制背景矩形
                draw.rectangle([(bg_x - 5, bg_y - 5), (bg_x + bg_width - 5, bg_y + bg_height - 5)], fill=background_color)
            
            # 添加文本
            if font is not None:
                draw.text(position, text, font=font, fill=color)
            else:
                draw.text(position, text, fill=color)
            
            return result
        except Exception as e:
            print(f"添加文本失败: {str(e)}")
            return image
    
    def create_collage(self, images, grid_size, spacing=0, background_color=(255, 255, 255)):
        """创建照片拼贴
        
        参数:
            images: PIL Image对象列表
            grid_size: (rows, cols) 拼贴的行列数
            spacing: 图像之间的间距
            background_color: 背景颜色
        
        返回:
            拼贴后的图像
        """
        try:
            if not images:
                return None
            
            rows, cols = grid_size
            
            # 计算每行每列应该放置的图像数量
            total_images = len(images)
            actual_cols = min(cols, total_images)
            actual_rows = (total_images + actual_cols - 1) // actual_cols  # 向上取整
            
            # 确定每张图像的大小（使用第一张图像的大小作为基准）
            first_image = images[0]
            img_width, img_height = first_image.size
            
            # 计算拼贴的总大小
            collage_width = actual_cols * img_width + (actual_cols - 1) * spacing
            collage_height = actual_rows * img_height + (actual_rows - 1) * spacing
            
            # 创建拼贴背景
            collage = Image.new('RGB', (collage_width, collage_height), background_color)
            
            # 将每张图像添加到拼贴中
            for i, img in enumerate(images):
                if i >= actual_rows * actual_cols:
                    break
                
                # 计算图像的位置
                row = i // actual_cols
                col = i % actual_cols
                x = col * (img_width + spacing)
                y = row * (img_height + spacing)
                
                # 调整图像大小以适应
                resized_img = img.resize((img_width, img_height), Image.LANCZOS)
                
                # 粘贴图像
                collage.paste(resized_img, (x, y))
            
            return collage
        except Exception as e:
            print(f"创建照片拼贴失败: {str(e)}")
            return None
    
    def create_slideshow(self, images, duration=2, output_path=None):
        """创建简单的幻灯片（GIF格式）
        
        参数:
            images: PIL Image对象列表
            duration: 每张图像的显示时间（秒）
            output_path: 输出文件路径
        
        返回:
            如果指定了output_path，返回是否保存成功；否则返回GIF图像对象
        """
        try:
            if not images:
                return False if output_path else None
            
            # 确保所有图像都是RGB模式
            rgb_images = []
            for img in images:
                if img.mode != 'RGB':
                    rgb_images.append(img.convert('RGB'))
                else:
                    rgb_images.append(img)
            
            # 计算每张图像的持续时间（单位：毫秒）
            frame_duration = int(duration * 1000)
            
            if output_path:
                # 保存为GIF文件
                rgb_images[0].save(
                    output_path,
                    save_all=True,
                    append_images=rgb_images[1:],
                    duration=frame_duration,
                    loop=0  # 0表示无限循环
                )
                return True
            else:
                # 返回GIF图像对象（注意：PIL不直接支持返回GIF对象）
                # 这里我们返回第一张图像作为占位符
                return rgb_images[0]
        except Exception as e:
            print(f"创建幻灯片失败: {str(e)}")
            return False if output_path else None

if __name__ == "__main__":
    # 测试图像处理类
    import sys
    
    # 创建图像处理器
    processor = ImageProcessor()
    
    if len(sys.argv) < 2:
        print("用法: python image_processor.py <图像路径>")
        sys.exit(1)
    
    # 获取图像路径
    image_path = sys.argv[1]
    
    # 加载图像
    image = processor.load_image(image_path)
    if image is None:
        print("无法加载图像")
        sys.exit(1)
    
    print(f"成功加载图像: {image_path}")
    print(f"图像尺寸: {image.size}")
    print(f"图像模式: {image.mode}")
    
    # 调整大小示例
    resized_image = processor.resize_image(image, width=500)
    print(f"调整大小后尺寸: {resized_image.size}")
    
    # 转换为灰度图示例
    gray_image = processor.convert_to_grayscale(image)
    
    # 保存处理后的图像
    base_name = os.path.basename(image_path)
    name_without_ext, ext = os.path.splitext(base_name)
    
    # 保存调整大小后的图像
    resized_path = f"{name_without_ext}_resized{ext}"
    processor.save_image(resized_image, resized_path)
    print(f"已保存调整大小后的图像到: {resized_path}")
    
    # 保存灰度图像
    gray_path = f"{name_without_ext}_gray{ext}"
    processor.save_image(gray_image, gray_path)
    print(f"已保存灰度图像到: {gray_path}")
    
    print("图像处理测试完成!")