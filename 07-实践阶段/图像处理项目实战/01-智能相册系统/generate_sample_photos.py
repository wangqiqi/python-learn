#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""生成示例照片脚本

该脚本用于生成一些示例照片，用于演示智能相册系统的功能。
"""

import os
import sys
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cv2
import time
from datetime import datetime, timedelta

# 设置中文字体支持
FONT_PATH = None

# 尝试查找系统中的中文字体
if os.name == 'nt':  # Windows系统
    # 尝试加载Windows系统中的中文字体
    possible_fonts = [
        'C:\\Windows\\Fonts\\simhei.ttf',  # 黑体
        'C:\\Windows\\Fonts\\simsun.ttc',  # 宋体
        'C:\\Windows\\Fonts\\msyh.ttc',   # 微软雅黑
    ]
    for font in possible_fonts:
        if os.path.exists(font):
            FONT_PATH = font
            break
else:  # Linux/Mac系统
    # 尝试加载系统中的中文字体
    possible_fonts = [
        '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc',  # 文泉驿微米黑
        '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',    # 文泉驿正黑
        '/System/Library/Fonts/PingFang.ttc',              # 苹果系统PingFang
    ]
    for font in possible_fonts:
        if os.path.exists(font):
            FONT_PATH = font
            break

class SamplePhotoGenerator:
    """示例照片生成器"""
    
    def __init__(self, output_dir):
        """初始化照片生成器
        
        参数:
            output_dir: 输出目录路径
        """
        self.output_dir = output_dir
        
        # 确保输出目录存在
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
    
    def generate_landscape_photo(self, width=800, height=600):
        """生成风景照片
        
        参数:
            width: 照片宽度
            height: 照片高度
        
        返回:
            PIL图像对象
        """
        # 创建空白图像
        image = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(image)
        
        # 绘制天空（从上到下渐变）
        for y in range(height // 2):
            # 从蓝色到浅蓝色渐变
            r = 135 + int((y / (height // 2)) * 30)
            g = 206 + int((y / (height // 2)) * 10)
            b = 235 - int((y / (height // 2)) * 20)
            draw.line([(0, y), (width, y)], fill=(r, g, b))
        
        # 绘制地面（从浅绿色到深绿色渐变）
        for y in range(height // 2, height):
            # 从浅绿色到深绿色渐变
            progress = (y - height // 2) / (height // 2)
            r = int(34 + progress * 10)
            g = int(139 + progress * 20)
            b = int(34 + progress * 10)
            draw.line([(0, y), (width, y)], fill=(r, g, b))
        
        # 绘制太阳
        sun_radius = min(width, height) // 10
        sun_x = width // 4
        sun_y = height // 4
        draw.ellipse([
            (sun_x - sun_radius, sun_y - sun_radius),
            (sun_x + sun_radius, sun_y + sun_radius)
        ], fill=(255, 255, 0))
        
        # 随机绘制几朵云
        for _ in range(random.randint(2, 5)):
            cloud_x = random.randint(0, width)
            cloud_y = random.randint(0, height // 3)
            cloud_size = random.randint(50, 150)
            self._draw_cloud(draw, cloud_x, cloud_y, cloud_size)
        
        # 随机绘制几棵树
        for _ in range(random.randint(3, 7)):
            tree_x = random.randint(50, width - 50)
            tree_y = height // 2
            tree_height = random.randint(100, 200)
            self._draw_tree(draw, tree_x, tree_y, tree_height)
        
        return image
    
    def _draw_cloud(self, draw, x, y, size):
        """绘制一朵云
        
        参数:
            draw: ImageDraw对象
            x: 云的中心x坐标
            y: 云的中心y坐标
            size: 云的大小
        """
        # 用多个椭圆绘制云朵
        cloud_parts = [
            (0, 0, size * 0.6, size * 0.4),
            (-size * 0.3, -size * 0.2, size * 0.3, size * 0.3),
            (size * 0.3, -size * 0.2, size * 0.3, size * 0.3),
            (-size * 0.4, size * 0.1, size * 0.3, size * 0.3),
            (size * 0.4, size * 0.1, size * 0.3, size * 0.3),
        ]
        
        for part in cloud_parts:
            dx, dy, w, h = part
            draw.ellipse([
                (x + dx - w/2, y + dy - h/2),
                (x + dx + w/2, y + dy + h/2)
            ], fill=(255, 255, 255))
    
    def _draw_tree(self, draw, x, y, height):
        """绘制一棵树
        
        参数:
            draw: ImageDraw对象
            x: 树的中心x坐标
            y: 树的底部y坐标
            height: 树的高度
        """
        # 绘制树干
        trunk_width = max(5, height // 20)
        draw.rectangle([
            (x - trunk_width // 2, y - height // 3),
            (x + trunk_width // 2, y)
        ], fill=(139, 69, 19))  # 树干颜色：棕色
        
        # 绘制树冠（用几个三角形堆叠）
        crown_colors = [(0, 100, 0), (34, 139, 34), (50, 205, 50)]
        crown_size = min(height // 3, 100)
        
        for i in range(3):
            crown_y = y - height // 3 - i * crown_size // 2
            triangle_height = crown_size // 2
            triangle_width = crown_size + i * crown_size // 4
            
            # 绘制三角形树冠
            draw.polygon([
                (x, crown_y - triangle_height),
                (x - triangle_width // 2, crown_y + triangle_height // 2),
                (x + triangle_width // 2, crown_y + triangle_height // 2)
            ], fill=crown_colors[i % len(crown_colors)])
    
    def generate_portrait_photo(self, width=600, height=800):
        """生成人物肖像照片
        
        参数:
            width: 照片宽度
            height: 照片高度
        
        返回:
            PIL图像对象
        """
        # 创建空白图像
        image = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(image)
        
        # 绘制背景（渐变）
        for y in range(height):
            # 从浅灰色到深灰色渐变
            gray_value = 200 - int((y / height) * 100)
            draw.line([(0, y), (width, y)], fill=(gray_value, gray_value, gray_value))
        
        # 随机选择背景颜色
        background_color = (random.randint(150, 220), random.randint(150, 220), random.randint(150, 220))
        
        # 绘制圆形背景
        center_x = width // 2
        center_y = height // 3
        radius = min(width, height) // 4
        draw.ellipse([
            (center_x - radius, center_y - radius),
            (center_x + radius, center_y + radius)
        ], fill=background_color)
        
        # 绘制简化的人脸
        face_radius = radius // 2
        face_color = (random.randint(200, 255), random.randint(180, 220), random.randint(160, 200))  # 肤色
        
        draw.ellipse([
            (center_x - face_radius, center_y - face_radius),
            (center_x + face_radius, center_y + face_radius)
        ], fill=face_color)
        
        # 绘制眼睛
        eye_size = face_radius // 6
        eye_offset_x = face_radius // 2
        eye_offset_y = -face_radius // 5
        
        # 左眼
        draw.ellipse([
            (center_x - eye_offset_x - eye_size, center_y + eye_offset_y - eye_size),
            (center_x - eye_offset_x + eye_size, center_y + eye_offset_y + eye_size)
        ], fill=(255, 255, 255))
        draw.ellipse([
            (center_x - eye_offset_x - eye_size // 2, center_y + eye_offset_y - eye_size // 2),
            (center_x - eye_offset_x + eye_size // 2, center_y + eye_offset_y + eye_size // 2)
        ], fill=(0, 0, 0))
        
        # 右眼
        draw.ellipse([
            (center_x + eye_offset_x - eye_size, center_y + eye_offset_y - eye_size),
            (center_x + eye_offset_x + eye_size, center_y + eye_offset_y + eye_size)
        ], fill=(255, 255, 255))
        draw.ellipse([
            (center_x + eye_offset_x - eye_size // 2, center_y + eye_offset_y - eye_size // 2),
            (center_x + eye_offset_x + eye_size // 2, center_y + eye_offset_y + eye_size // 2)
        ], fill=(0, 0, 0))
        
        # 绘制嘴巴
        mouth_width = face_radius // 2
        mouth_height = face_radius // 6
        mouth_offset_y = face_radius // 3
        
        draw.arc([
            (center_x - mouth_width, center_y + mouth_offset_y - mouth_height),
            (center_x + mouth_width, center_y + mouth_offset_y + mouth_height)
        ], start=0, end=180, fill=(0, 0, 0), width=2)
        
        # 绘制头发
        hair_color = (random.randint(0, 100), random.randint(0, 100), random.randint(0, 100))
        hair_radius = face_radius + face_radius // 4
        
        # 绘制头发轮廓（半圆形）
        draw.arc([
            (center_x - hair_radius, center_y - hair_radius),
            (center_x + hair_radius, center_y + hair_radius // 2)
        ], start=180, end=360, fill=hair_color, width=hair_radius // 3)
        
        # 绘制头发细节
        for _ in range(10):
            hair_length = random.randint(hair_radius // 2, hair_radius)
            hair_angle = random.uniform(0, 2 * 3.14159)
            hair_x1 = center_x + int(hair_radius * 0.7 * np.cos(hair_angle))
            hair_y1 = center_y + int(hair_radius * 0.7 * np.sin(hair_angle))
            hair_x2 = center_x + int(hair_length * np.cos(hair_angle))
            hair_y2 = center_y + int(hair_length * np.sin(hair_angle))
            
            draw.line([(hair_x1, hair_y1), (hair_x2, hair_y2)], fill=hair_color, width=3)
        
        return image
    
    def generate_city_photo(self, width=800, height=600):
        """生成城市照片
        
        参数:
            width: 照片宽度
            height: 照片高度
        
        返回:
            PIL图像对象
        """
        # 创建空白图像
        image = Image.new('RGB', (width, height), color='black')
        draw = ImageDraw.Draw(image)
        
        # 绘制夜晚天空
        for y in range(height // 3):
            # 从深蓝色到黑色渐变
            progress = y / (height // 3)
            r = int(10 * (1 - progress))
            g = int(20 * (1 - progress))
            b = int(40 * (1 - progress))
            draw.line([(0, y), (width, y)], fill=(r, g, b))
        
        # 绘制星星
        for _ in range(random.randint(50, 100)):
            star_x = random.randint(0, width - 1)
            star_y = random.randint(0, height // 3 - 1)
            star_size = random.randint(1, 2)
            star_brightness = random.randint(150, 255)
            draw.ellipse([
                (star_x - star_size, star_y - star_size),
                (star_x + star_size, star_y + star_size)
            ], fill=(star_brightness, star_brightness, star_brightness))
        
        # 绘制城市轮廓
        building_widths = []
        building_heights = []
        building_colors = []
        
        # 随机生成建筑物
        x = 0
        while x < width:
            building_width = random.randint(30, 80)
            building_height = random.randint(height // 4, height // 2)
            
            # 确保最后一个建筑物不会超出画布
            if x + building_width > width:
                building_width = width - x
            
            building_widths.append(building_width)
            building_heights.append(building_height)
            
            # 随机选择建筑物颜色
            building_color = (random.randint(50, 100), random.randint(50, 100), random.randint(50, 100))
            building_colors.append(building_color)
            
            # 绘制建筑物
            draw.rectangle([
                (x, height - building_height),
                (x + building_width, height)
            ], fill=building_color)
            
            # 绘制窗户
            window_size = max(5, building_width // 10)
            window_spacing = window_size // 2
            
            for wx in range(x + window_spacing, x + building_width - window_spacing, window_size + window_spacing):
                for wy in range(height - building_height + window_spacing, height - window_spacing, window_size + window_spacing):
                    # 随机决定窗户是否亮着
                    if random.random() > 0.6:
                        window_color = (random.randint(200, 255), random.randint(200, 255), random.randint(150, 200))
                        draw.rectangle([
                            (wx, wy),
                            (wx + window_size, wy + window_size)
                        ], fill=window_color)
            
            x += building_width
        
        return image
    
    def generate_animal_photo(self, width=600, height=600):
        """生成动物照片
        
        参数:
            width: 照片宽度
            height: 照片高度
        
        返回:
            PIL图像对象
        """
        # 创建空白图像
        image = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(image)
        
        # 绘制背景（草地）
        for y in range(height // 2, height):
            # 从浅绿色到深绿色渐变
            progress = (y - height // 2) / (height // 2)
            r = int(34 + progress * 10)
            g = int(139 + progress * 20)
            b = int(34 + progress * 10)
            draw.line([(0, y), (width, y)], fill=(r, g, b))
        
        # 绘制一些草
        for _ in range(100):
            grass_x = random.randint(0, width)
            grass_y = height // 2 + random.randint(0, height // 2)
            grass_height = random.randint(10, 30)
            
            # 绘制单片草叶
            draw.line([
                (grass_x, grass_y),
                (grass_x + random.randint(-5, 5), grass_y - grass_height)
            ], fill=(0, 100, 0), width=2)
        
        # 随机选择动物类型
        animal_type = random.choice(['cat', 'dog', 'rabbit'])
        
        # 绘制动物
        center_x = width // 2
        center_y = height // 2 + height // 6
        size = min(width, height) // 3
        
        if animal_type == 'cat':
            self._draw_cat(draw, center_x, center_y, size)
        elif animal_type == 'dog':
            self._draw_dog(draw, center_x, center_y, size)
        else:  # rabbit
            self._draw_rabbit(draw, center_x, center_y, size)
        
        return image
    
    def _draw_cat(self, draw, x, y, size):
        """绘制一只猫
        
        参数:
            draw: ImageDraw对象
            x: 猫的中心x坐标
            y: 猫的中心y坐标
            size: 猫的大小
        """
        # 随机选择颜色
        fur_color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
        
        # 绘制身体
        body_radius = size // 2
        draw.ellipse([
            (x - body_radius * 1.2, y - body_radius // 2),
            (x + body_radius * 0.8, y + body_radius // 2)
        ], fill=fur_color)
        
        # 绘制头部
        head_radius = size // 3
        draw.ellipse([
            (x - head_radius, y - body_radius - head_radius),
            (x + head_radius, y - body_radius)
        ], fill=fur_color)
        
        # 绘制耳朵
        ear_height = head_radius // 2
        ear_width = head_radius // 3
        
        # 左耳朵
        draw.polygon([
            (x - head_radius, y - body_radius - head_radius),
            (x - head_radius - ear_width, y - body_radius - head_radius - ear_height),
            (x - head_radius + ear_width, y - body_radius - head_radius - ear_height // 2)
        ], fill=fur_color)
        
        # 右耳朵
        draw.polygon([
            (x + head_radius, y - body_radius - head_radius),
            (x + head_radius + ear_width, y - body_radius - head_radius - ear_height),
            (x + head_radius - ear_width, y - body_radius - head_radius - ear_height // 2)
        ], fill=fur_color)
        
        # 绘制眼睛
        eye_size = head_radius // 6
        eye_offset_x = head_radius // 2
        eye_offset_y = -head_radius // 6
        
        # 左眼
        draw.ellipse([
            (x - eye_offset_x - eye_size, y - body_radius + eye_offset_y - eye_size),
            (x - eye_offset_x + eye_size, y - body_radius + eye_offset_y + eye_size)
        ], fill=(255, 255, 255))
        draw.ellipse([
            (x - eye_offset_x - eye_size // 2, y - body_radius + eye_offset_y - eye_size // 2),
            (x - eye_offset_x + eye_size // 2, y - body_radius + eye_offset_y + eye_size // 2)
        ], fill=(0, 0, 255))
        
        # 右眼
        draw.ellipse([
            (x + eye_offset_x - eye_size, y - body_radius + eye_offset_y - eye_size),
            (x + eye_offset_x + eye_size, y - body_radius + eye_offset_y + eye_size)
        ], fill=(255, 255, 255))
        draw.ellipse([
            (x + eye_offset_x - eye_size // 2, y - body_radius + eye_offset_y - eye_size // 2),
            (x + eye_offset_x + eye_size // 2, y - body_radius + eye_offset_y + eye_size // 2)
        ], fill=(0, 0, 255))
        
        # 绘制鼻子
        nose_size = head_radius // 5
        draw.ellipse([
            (x - nose_size, y - body_radius + nose_size),
            (x + nose_size, y - body_radius + nose_size * 2)
        ], fill=(255, 182, 193))
        
        # 绘制嘴巴
        draw.line([
            (x, y - body_radius + nose_size * 2),
            (x, y - body_radius + nose_size * 3)
        ], fill=(0, 0, 0), width=1)
        draw.line([
            (x, y - body_radius + nose_size * 2),
            (x - nose_size, y - body_radius + nose_size * 3)
        ], fill=(0, 0, 0), width=1)
        draw.line([
            (x, y - body_radius + nose_size * 2),
            (x + nose_size, y - body_radius + nose_size * 3)
        ], fill=(0, 0, 0), width=1)
        
        # 绘制胡须
        whisker_length = head_radius // 2
        
        # 上胡须
        draw.line([
            (x - head_radius // 1.5, y - body_radius + nose_size // 2),
            (x - whisker_length, y - body_radius)
        ], fill=(0, 0, 0), width=1)
        draw.line([
            (x + head_radius // 1.5, y - body_radius + nose_size // 2),
            (x + whisker_length, y - body_radius)
        ], fill=(0, 0, 0), width=1)
        
        # 下胡须
        draw.line([
            (x - head_radius // 1.5, y - body_radius + nose_size * 2),
            (x - whisker_length, y - body_radius + nose_size * 2.5)
        ], fill=(0, 0, 0), width=1)
        draw.line([
            (x + head_radius // 1.5, y - body_radius + nose_size * 2),
            (x + whisker_length, y - body_radius + nose_size * 2.5)
        ], fill=(0, 0, 0), width=1)
        
        # 绘制腿
        leg_size = size // 8
        
        # 前左腿
        draw.ellipse([
            (x - body_radius * 0.8, y + body_radius // 2),
            (x - body_radius * 0.6, y + body_radius // 2 + leg_size * 2)
        ], fill=fur_color)
        
        # 前右腿
        draw.ellipse([
            (x - body_radius * 0.3, y + body_radius // 2),
            (x - body_radius * 0.1, y + body_radius // 2 + leg_size * 2)
        ], fill=fur_color)
        
        # 后左腿
        draw.ellipse([
            (x + body_radius * 0.2, y + body_radius // 2),
            (x + body_radius * 0.4, y + body_radius // 2 + leg_size * 2)
        ], fill=fur_color)
        
        # 后右腿
        draw.ellipse([
            (x + body_radius * 0.5, y + body_radius // 2),
            (x + body_radius * 0.7, y + body_radius // 2 + leg_size * 2)
        ], fill=fur_color)
        
        # 绘制尾巴
        tail_length = body_radius * 0.8
        tail_width = leg_size
        
        draw.ellipse([
            (x + body_radius * 0.8, y - body_radius // 4),
            (x + body_radius * 0.8 + tail_length, y - body_radius // 4 + tail_width)
        ], fill=fur_color)
    
    def _draw_dog(self, draw, x, y, size):
        """绘制一只狗
        
        参数:
            draw: ImageDraw对象
            x: 狗的中心x坐标
            y: 狗的中心y坐标
            size: 狗的大小
        """
        # 随机选择颜色
        fur_color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
        
        # 绘制身体
        body_radius = size // 2
        draw.ellipse([
            (x - body_radius * 1.2, y - body_radius // 3),
            (x + body_radius * 0.8, y + body_radius // 2)
        ], fill=fur_color)
        
        # 绘制头部
        head_radius = size // 3
        draw.ellipse([
            (x - head_radius, y - body_radius - head_radius),
            (x + head_radius, y - body_radius)
        ], fill=fur_color)
        
        # 绘制耳朵
        ear_height = head_radius // 1.5
        ear_width = head_radius // 3
        
        # 左耳朵
        draw.polygon([
            (x - head_radius, y - body_radius - head_radius // 2),
            (x - head_radius - ear_width, y - body_radius - head_radius // 2 - ear_height),
            (x - head_radius + ear_width, y - body_radius - head_radius // 2 - ear_height // 2)
        ], fill=fur_color)
        
        # 右耳朵
        draw.polygon([
            (x + head_radius, y - body_radius - head_radius // 2),
            (x + head_radius + ear_width, y - body_radius - head_radius // 2 - ear_height),
            (x + head_radius - ear_width, y - body_radius - head_radius // 2 - ear_height // 2)
        ], fill=fur_color)
        
        # 绘制眼睛
        eye_size = head_radius // 6
        eye_offset_x = head_radius // 2
        eye_offset_y = -head_radius // 6
        
        # 左眼
        draw.ellipse([
            (x - eye_offset_x - eye_size, y - body_radius + eye_offset_y - eye_size),
            (x - eye_offset_x + eye_size, y - body_radius + eye_offset_y + eye_size)
        ], fill=(255, 255, 255))
        draw.ellipse([
            (x - eye_offset_x - eye_size // 2, y - body_radius + eye_offset_y - eye_size // 2),
            (x - eye_offset_x + eye_size // 2, y - body_radius + eye_offset_y + eye_size // 2)
        ], fill=(0, 0, 0))
        
        # 右眼
        draw.ellipse([
            (x + eye_offset_x - eye_size, y - body_radius + eye_offset_y - eye_size),
            (x + eye_offset_x + eye_size, y - body_radius + eye_offset_y + eye_size)
        ], fill=(255, 255, 255))
        draw.ellipse([
            (x + eye_offset_x - eye_size // 2, y - body_radius + eye_offset_y - eye_size // 2),
            (x + eye_offset_x + eye_size // 2, y - body_radius + eye_offset_y + eye_size // 2)
        ], fill=(0, 0, 0))
        
        # 绘制鼻子
        nose_size = head_radius // 4
        draw.ellipse([
            (x - nose_size, y - body_radius + nose_size),
            (x + nose_size, y - body_radius + nose_size * 2)
        ], fill=(0, 0, 0))
        
        # 绘制嘴巴
        draw.arc([
            (x - nose_size * 2, y - body_radius + nose_size),
            (x + nose_size * 2, y - body_radius + nose_size * 3)
        ], start=0, end=180, fill=(0, 0, 0), width=1)
        
        # 绘制舌头
        draw.polygon([
            (x - nose_size // 2, y - body_radius + nose_size * 3),
            (x + nose_size // 2, y - body_radius + nose_size * 3),
            (x + nose_size // 3, y - body_radius + nose_size * 4),
            (x - nose_size // 3, y - body_radius + nose_size * 4)
        ], fill=(255, 182, 193))
        
        # 绘制胡须
        whisker_length = head_radius // 1.5
        
        # 上胡须
        draw.line([
            (x - head_radius // 1.5, y - body_radius + nose_size // 2),
            (x - whisker_length, y - body_radius)
        ], fill=(0, 0, 0), width=1)
        draw.line([
            (x + head_radius // 1.5, y - body_radius + nose_size // 2),
            (x + whisker_length, y - body_radius)
        ], fill=(0, 0, 0), width=1)
        
        # 下胡须
        draw.line([
            (x - head_radius // 1.5, y - body_radius + nose_size * 2),
            (x - whisker_length, y - body_radius + nose_size * 1.5)
        ], fill=(0, 0, 0), width=1)
        draw.line([
            (x + head_radius // 1.5, y - body_radius + nose_size * 2),
            (x + whisker_length, y - body_radius + nose_size * 1.5)
        ], fill=(0, 0, 0), width=1)
        
        # 绘制腿
        leg_size = size // 8
        
        # 前左腿
        draw.ellipse([
            (x - body_radius * 0.8, y + body_radius // 2),
            (x - body_radius * 0.6, y + body_radius // 2 + leg_size * 2)
        ], fill=fur_color)
        
        # 前右腿
        draw.ellipse([
            (x - body_radius * 0.3, y + body_radius // 2),
            (x - body_radius * 0.1, y + body_radius // 2 + leg_size * 2)
        ], fill=fur_color)
        
        # 后左腿
        draw.ellipse([
            (x + body_radius * 0.2, y + body_radius // 2),
            (x + body_radius * 0.4, y + body_radius // 2 + leg_size * 2)
        ], fill=fur_color)
        
        # 后右腿
        draw.ellipse([
            (x + body_radius * 0.5, y + body_radius // 2),
            (x + body_radius * 0.7, y + body_radius // 2 + leg_size * 2)
        ], fill=fur_color)
        
        # 绘制尾巴
        tail_length = body_radius * 1.2
        tail_width = leg_size
        
        # 绘制一个弯曲的尾巴
        for i in range(20):
            progress = i / 20
            tail_x = x + body_radius * 0.8 + tail_length * 0.5 * np.cos(progress * np.pi)
            tail_y = y - body_radius // 4 + tail_length * 0.3 * np.sin(progress * np.pi)
            
            draw.ellipse([
                (tail_x - tail_width // 2, tail_y - tail_width // 2),
                (tail_x + tail_width // 2, tail_y + tail_width // 2)
            ], fill=fur_color)
    
    def _draw_rabbit(self, draw, x, y, size):
        """绘制一只兔子
        
        参数:
            draw: ImageDraw对象
            x: 兔子的中心x坐标
            y: 兔子的中心y坐标
            size: 兔子的大小
        """
        # 随机选择颜色
        fur_color = (random.randint(200, 255), random.randint(200, 255), random.randint(200, 255))  # 通常是白色或浅灰色
        
        # 绘制身体
        body_radius = size // 2
        draw.ellipse([
            (x - body_radius, y - body_radius // 3),
            (x + body_radius, y + body_radius // 2)
        ], fill=fur_color)
        
        # 绘制头部
        head_radius = size // 3
        draw.ellipse([
            (x - head_radius, y - body_radius - head_radius),
            (x + head_radius, y - body_radius)
        ], fill=fur_color)
        
        # 绘制耳朵（兔子的耳朵很长）
        ear_height = head_radius * 1.5
        ear_width = head_radius // 4
        
        # 左耳朵
        draw.rectangle([
            (x - head_radius // 3, y - body_radius - head_radius - ear_height),
            (x - head_radius // 3 + ear_width, y - body_radius - head_radius)
        ], fill=fur_color)
        
        # 右耳朵
        draw.rectangle([
            (x + head_radius // 3 - ear_width, y - body_radius - head_radius - ear_height),
            (x + head_radius // 3, y - body_radius - head_radius)
        ], fill=fur_color)
        
        # 绘制眼睛
        eye_size = head_radius // 6
        eye_offset_x = head_radius // 2
        eye_offset_y = -head_radius // 6
        
        # 左眼
        draw.ellipse([
            (x - eye_offset_x - eye_size, y - body_radius + eye_offset_y - eye_size),
            (x - eye_offset_x + eye_size, y - body_radius + eye_offset_y + eye_size)
        ], fill=(255, 255, 255))
        draw.ellipse([
            (x - eye_offset_x - eye_size // 2, y - body_radius + eye_offset_y - eye_size // 2),
            (x - eye_offset_x + eye_size // 2, y - body_radius + eye_offset_y + eye_size // 2)
        ], fill=(0, 0, 0))
        
        # 右眼
        draw.ellipse([
            (x + eye_offset_x - eye_size, y - body_radius + eye_offset_y - eye_size),
            (x + eye_offset_x + eye_size, y - body_radius + eye_offset_y + eye_size)
        ], fill=(255, 255, 255))
        draw.ellipse([
            (x + eye_offset_x - eye_size // 2, y - body_radius + eye_offset_y - eye_size // 2),
            (x + eye_offset_x + eye_size // 2, y - body_radius + eye_offset_y + eye_size // 2)
        ], fill=(0, 0, 0))
        
        # 绘制鼻子
        nose_size = head_radius // 5
        draw.ellipse([
            (x - nose_size, y - body_radius + nose_size),
            (x + nose_size, y - body_radius + nose_size * 2)
        ], fill=(255, 182, 193))
        
        # 绘制嘴巴
        draw.line([
            (x, y - body_radius + nose_size * 2),
            (x, y - body_radius + nose_size * 3)
        ], fill=(0, 0, 0), width=1)
        draw.line([
            (x, y - body_radius + nose_size * 2),
            (x - nose_size, y - body_radius + nose_size * 3)
        ], fill=(0, 0, 0), width=1)
        draw.line([
            (x, y - body_radius + nose_size * 2),
            (x + nose_size, y - body_radius + nose_size * 3)
        ], fill=(0, 0, 0), width=1)
        
        # 绘制胡须
        whisker_length = head_radius
        
        # 上胡须
        draw.line([
            (x - head_radius // 1.5, y - body_radius + nose_size // 2),
            (x - whisker_length, y - body_radius)
        ], fill=(0, 0, 0), width=1)
        draw.line([
            (x + head_radius // 1.5, y - body_radius + nose_size // 2),
            (x + whisker_length, y - body_radius)
        ], fill=(0, 0, 0), width=1)
        
        # 下胡须
        draw.line([
            (x - head_radius // 1.5, y - body_radius + nose_size * 2),
            (x - whisker_length, y - body_radius + nose_size * 2.5)
        ], fill=(0, 0, 0), width=1)
        draw.line([
            (x + head_radius // 1.5, y - body_radius + nose_size * 2),
            (x + whisker_length, y - body_radius + nose_size * 2.5)
        ], fill=(0, 0, 0), width=1)
        
        # 绘制腿
        leg_size = size // 10
        
        # 前左腿
        draw.ellipse([
            (x - body_radius * 0.6, y + body_radius // 2),
            (x - body_radius * 0.5, y + body_radius // 2 + leg_size * 2)
        ], fill=fur_color)
        
        # 前右腿
        draw.ellipse([
            (x - body_radius * 0.2, y + body_radius // 2),
            (x - body_radius * 0.1, y + body_radius // 2 + leg_size * 2)
        ], fill=fur_color)
        
        # 后左腿
        draw.ellipse([
            (x + body_radius * 0.3, y + body_radius // 4),
            (x + body_radius * 0.4, y + body_radius // 2 + leg_size * 3)
        ], fill=fur_color)
        
        # 后右腿
        draw.ellipse([
            (x + body_radius * 0.6, y + body_radius // 4),
            (x + body_radius * 0.7, y + body_radius // 2 + leg_size * 3)
        ], fill=fur_color)
        
        # 绘制尾巴
        tail_size = head_radius // 4
        draw.ellipse([
            (x + body_radius * 0.8, y - body_radius // 3),
            (x + body_radius * 0.8 + tail_size, y - body_radius // 3 + tail_size)
        ], fill=fur_color)
    
    def generate_food_photo(self, width=600, height=600):
        """生成食物照片
        
        参数:
            width: 照片宽度
            height: 照片高度
        
        返回:
            PIL图像对象
        """
        # 创建空白图像
        image = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(image)
        
        # 绘制盘子
        plate_radius = min(width, height) // 3
        plate_center_x = width // 2
        plate_center_y = height // 2
        
        # 盘子阴影
        draw.ellipse([
            (plate_center_x - plate_radius, plate_center_y - plate_radius + 10),
            (plate_center_x + plate_radius, plate_center_y + plate_radius + 10)
        ], fill=(200, 200, 200))
        
        # 盘子本体
        draw.ellipse([
            (plate_center_x - plate_radius, plate_center_y - plate_radius),
            (plate_center_x + plate_radius, plate_center_y + plate_radius)
        ], fill=(255, 255, 255))
        draw.ellipse([
            (plate_center_x - plate_radius * 0.9, plate_center_y - plate_radius * 0.9),
            (plate_center_x + plate_radius * 0.9, plate_center_y + plate_radius * 0.9)
        ], fill=(240, 240, 240))
        
        # 随机选择食物类型
        food_type = random.choice(['pizza', 'sushi', 'fruit_salad'])
        
        # 绘制食物
        if food_type == 'pizza':
            self._draw_pizza(draw, plate_center_x, plate_center_y, plate_radius)
        elif food_type == 'sushi':
            self._draw_sushi(draw, plate_center_x, plate_center_y, plate_radius)
        else:  # fruit_salad
            self._draw_fruit_salad(draw, plate_center_x, plate_center_y, plate_radius)
        
        return image
    
    def _draw_pizza(self, draw, x, y, radius):
        """绘制一个披萨
        
        参数:
            draw: ImageDraw对象
            x: 披萨中心x坐标
            y: 披萨中心y坐标
            radius: 披萨半径
        """
        # 绘制披萨饼底
        draw.ellipse([
            (x - radius * 0.8, y - radius * 0.8),
            (x + radius * 0.8, y + radius * 0.8)
        ], fill=(255, 218, 185))
        
        # 绘制番茄酱
        draw.ellipse([
            (x - radius * 0.7, y - radius * 0.7),
            (x + radius * 0.7, y + radius * 0.7)
        ], fill=(220, 20, 60))
        
        # 绘制奶酪
        draw.ellipse([
            (x - radius * 0.65, y - radius * 0.65),
            (x + radius * 0.65, y + radius * 0.65)
        ], fill=(255, 255, 0))
        
        # 绘制点缀物（随机位置的圆形）
        toppings = [
            (255, 99, 71),  # 红色（番茄）
            (165, 42, 42),  # 棕色（肉）
            (50, 205, 50),  # 绿色（蔬菜）
            (255, 165, 0)   # 橙色（ peppers）
        ]
        
        for _ in range(20):
            topping_radius = random.randint(5, 15)
            angle = random.uniform(0, 2 * 3.14159)
            distance = random.uniform(radius * 0.3, radius * 0.6)
            
            topping_x = x + int(distance * np.cos(angle))
            topping_y = y + int(distance * np.sin(angle))
            
            # 随机选择点缀物颜色
            topping_color = random.choice(toppings)
            
            draw.ellipse([
                (topping_x - topping_radius, topping_y - topping_radius),
                (topping_x + topping_radius, topping_y + topping_radius)
            ], fill=topping_color)
    
    def _draw_sushi(self, draw, x, y, radius):
        """绘制寿司
        
        参数:
            draw: ImageDraw对象
            x: 盘子中心x坐标
            y: 盘子中心y坐标
            radius: 盘子半径
        """
        # 绘制几个寿司
        sushi_count = random.randint(4, 6)
        
        for i in range(sushi_count):
            # 计算每个寿司的位置（圆周分布）
            angle = 2 * 3.14159 * i / sushi_count
            sushi_x = x + int(radius * 0.5 * np.cos(angle))
            sushi_y = y + int(radius * 0.5 * np.sin(angle))
            sushi_size = random.randint(20, 30)
            
            # 随机选择寿司类型
            sushi_type = random.randint(0, 2)
            
            if sushi_type == 0:
                # 普通寿司（米饭+海苔）
                # 绘制米饭部分
                draw.rectangle([
                    (sushi_x - sushi_size, sushi_y - sushi_size // 2),
                    (sushi_x + sushi_size, sushi_y + sushi_size // 2)
                ], fill=(255, 255, 240))
                
                # 绘制海苔部分
                draw.rectangle([
                    (sushi_x - sushi_size, sushi_y + sushi_size // 4),
                    (sushi_x + sushi_size, sushi_y + sushi_size // 2)
                ], fill=(0, 0, 0))
                
                # 绘制顶部配料
                draw.rectangle([
                    (sushi_x - sushi_size + 2, sushi_y - sushi_size // 2),
                    (sushi_x + sushi_size - 2, sushi_y - sushi_size // 4)
                ], fill=(255, 105, 180))  # 粉色（鱼肉）
                
            elif sushi_type == 1:
                # 手握寿司
                # 绘制米饭部分（椭圆形）
                draw.ellipse([
                    (sushi_x - sushi_size, sushi_y - sushi_size // 2),
                    (sushi_x + sushi_size, sushi_y + sushi_size // 2)
                ], fill=(255, 255, 240))
                
                # 绘制顶部配料
                draw.ellipse([
                    (sushi_x - sushi_size + 2, sushi_y - sushi_size // 2 - 5),
                    (sushi_x + sushi_size - 2, sushi_y + sushi_size // 4)
                ], fill=(255, 105, 180))  # 粉色（鱼肉）
                
                # 绘制一些细节（如鱼皮）
                draw.line([
                    (sushi_x - sushi_size + 2, sushi_y - sushi_size // 4),
                    (sushi_x + sushi_size - 2, sushi_y - sushi_size // 4)
                ], fill=(0, 0, 0), width=1)
                
            else:
                # 卷寿司
                # 绘制卷（圆形）
                draw.ellipse([
                    (sushi_x - sushi_size, sushi_y - sushi_size),
                    (sushi_x + sushi_size, sushi_y + sushi_size)
                ], fill=(0, 0, 0))  # 海苔颜色
                
                # 绘制内部米饭
                draw.ellipse([
                    (sushi_x - sushi_size * 0.7, sushi_y - sushi_size * 0.7),
                    (sushi_x + sushi_size * 0.7, sushi_y + sushi_size * 0.7)
                ], fill=(255, 255, 240))
                
                # 绘制中心配料
                draw.ellipse([
                    (sushi_x - sushi_size * 0.3, sushi_y - sushi_size * 0.3),
                    (sushi_x + sushi_size * 0.3, sushi_y + sushi_size * 0.3)
                ], fill=(50, 205, 50))  # 绿色（蔬菜）
    
    def _draw_fruit_salad(self, draw, x, y, radius):
        """绘制水果沙拉
        
        参数:
            draw: ImageDraw对象
            x: 盘子中心x坐标
            y: 盘子中心y坐标
            radius: 盘子半径
        """
        # 绘制碗（椭圆）
        draw.ellipse([
            (x - radius * 0.8, y - radius * 0.5),
            (x + radius * 0.8, y + radius * 0.7)
        ], fill=(255, 255, 255))
        draw.ellipse([
            (x - radius * 0.75, y - radius * 0.45),
            (x + radius * 0.75, y + radius * 0.65)
        ], fill=(240, 240, 240))
        
        # 绘制一些水果块
        fruits = [
            ((255, 0, 0), 'circle'),  # 红色（草莓）
            ((255, 165, 0), 'circle'),  # 橙色（橙子）
            ((255, 255, 0), 'circle'),  # 黄色（香蕉）
            ((0, 255, 0), 'circle'),  # 绿色（猕猴桃）
            ((0, 0, 255), 'circle'),  # 蓝色（蓝莓）
            ((128, 0, 128), 'circle'),  # 紫色（葡萄）
        ]
        
        for _ in range(30):
            fruit_size = random.randint(10, 20)
            angle = random.uniform(0, 2 * 3.14159)
            distance = random.uniform(0, radius * 0.6)
            
            fruit_x = x + int(distance * np.cos(angle))
            fruit_y = y + int(distance * np.sin(angle))
            
            # 确保水果在碗内
            if (fruit_x - x) **2 / (radius * 0.75)**2 + (fruit_y - y)**2 / (radius * 0.65)** 2 > 1:
                continue
            
            # 随机选择水果
            fruit_color, fruit_shape = random.choice(fruits)
            
            if fruit_shape == 'circle':
                draw.ellipse([
                    (fruit_x - fruit_size, fruit_y - fruit_size),
                    (fruit_x + fruit_size, fruit_y + fruit_size)
                ], fill=fruit_color)
            elif fruit_shape == 'rect':
                draw.rectangle([
                    (fruit_x - fruit_size, fruit_y - fruit_size // 2),
                    (fruit_x + fruit_size, fruit_y + fruit_size // 2)
                ], fill=fruit_color)
        
        # 绘制一些酸奶或奶油
        for _ in range(5):
            blob_size = random.randint(15, 30)
            angle = random.uniform(0, 2 * 3.14159)
            distance = random.uniform(radius * 0.2, radius * 0.6)
            
            blob_x = x + int(distance * np.cos(angle))
            blob_y = y + int(distance * np.sin(angle))
            
            # 确保在碗内
            if (blob_x - x)**2 / (radius * 0.75)** 2 + (blob_y - y)**2 / (radius * 0.65)** 2 > 1:
                continue
            
            # 绘制奶油斑点（不规则圆形）
            draw.ellipse([
                (blob_x - blob_size, blob_y - blob_size // 2),
                (blob_x + blob_size, blob_y + blob_size // 2)
            ], fill=(255, 255, 255, 180))  # 半透明白色
    
    def add_text_to_image(self, image, text, position=None):
        """在图像上添加文本
        
        参数:
            image: PIL图像对象
            text: 要添加的文本
            position: 文本位置（x, y），默认为底部居中
        
        返回:
            添加了文本的PIL图像对象
        """
        draw = ImageDraw.Draw(image)
        width, height = image.size
        
        # 默认位置：底部居中
        if position is None:
            position = (width // 2, height - 30)
        
        # 尝试加载字体
        font = None
        try:
            if FONT_PATH and os.path.exists(FONT_PATH):
                font = ImageFont.truetype(FONT_PATH, 20)
        except:
            pass  # 如果加载失败，使用默认字体
        
        # 添加文本
        try:
            # 尝试计算文本宽度以居中显示
            if font:
                text_width = draw.textlength(text, font=font)
                text_x = position[0] - text_width // 2
                draw.text((text_x, position[1]), text, font=font, fill=(0, 0, 0))
            else:
                # 如果没有字体信息，直接使用默认位置
                draw.text(position, text, fill=(0, 0, 0))
        except:
            # 如果添加文本失败，忽略错误
            pass
        
        return image
    
    def generate_multiple_photos(self, count=10):
        """生成多张示例照片
        
        参数:
            count: 要生成的照片数量
        """
        # 定义照片类型和描述
        photo_types = [
            ('风景', self.generate_landscape_photo),
            ('人物', self.generate_portrait_photo),
            ('城市', self.generate_city_photo),
            ('动物', self.generate_animal_photo),
            ('食物', self.generate_food_photo)
        ]
        
        # 为了让示例数据更丰富，我们会创建不同日期的照片
        base_date = datetime.now() - timedelta(days=30)
        
        # 生成照片
        for i in range(count):
            # 随机选择照片类型
            photo_type, generate_func = random.choice(photo_types)
            
            # 生成照片
            image = generate_func()
            
            # 随机调整照片尺寸（增加多样性）
            width = random.randint(600, 1200)
            height = random.randint(400, 900)
            image = image.resize((width, height), Image.LANCZOS)
            
            # 随机旋转（增加多样性）
            rotation = random.choice([0, 90, 180, 270])
            if rotation != 0:
                image = image.rotate(rotation, expand=True)
            
            # 生成一个随机日期（过去30天内）
            random_days = random.randint(0, 30)
            photo_date = base_date + timedelta(days=random_days)
            
            # 生成文件名（包含日期信息）
            file_name = f"{photo_date.strftime('%Y%m%d')}_{photo_type}_{i+1:03d}.jpg"
            file_path = os.path.join(self.output_dir, file_name)
            
            # 添加描述性文本
            description = f"{photo_type}照片 - {photo_date.strftime('%Y年%m月%d日')}"
            image = self.add_text_to_image(image, description)
            
            # 保存照片
            image.save(file_path, 'JPEG', quality=95)
            
            print(f"已生成示例照片: {file_path}")
            
            # 模拟处理时间
            time.sleep(0.2)

if __name__ == "__main__":
    # 确保sample_photos目录存在
    sample_photos_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_photos")
    
    # 创建照片生成器
    generator = SamplePhotoGenerator(sample_photos_dir)
    
    # 生成10张示例照片
    print(f"开始生成示例照片到目录: {sample_photos_dir}")
    generator.generate_multiple_photos(count=10)
    print("示例照片生成完成！")