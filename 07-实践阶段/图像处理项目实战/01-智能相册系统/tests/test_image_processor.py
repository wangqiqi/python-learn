#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""ImageProcessor模块测试

该模块包含对ImageProcessor类的单元测试。
"""

import os
import sys
import unittest
import tempfile
import shutil
import numpy as np
from PIL import Image

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 导入要测试的模块
from image_processor import ImageProcessor

class TestImageProcessor(unittest.TestCase):
    """ImageProcessor类的单元测试"""
    
    def setUp(self):
        """测试前的准备工作"""
        # 创建临时目录用于测试文件
        self.test_dir = tempfile.mkdtemp()
        
        # 创建一个测试图像
        self.test_image_path = os.path.join(self.test_dir, "test_image.png")
        self._create_test_image()
        
        # 初始化ImageProcessor
        self.image_processor = ImageProcessor()
    
    def tearDown(self):
        """测试后的清理工作"""
        # 删除临时目录及其内容
        shutil.rmtree(self.test_dir)
    
    def _create_test_image(self):
        """创建一个用于测试的图像文件"""
        # 创建一个RGB图像 (200x200)
        image = Image.new("RGB", (200, 200), color="white")
        
        # 在图像上绘制一些内容
        pixels = image.load()
        for i in range(50, 150):
            for j in range(50, 150):
                pixels[i, j] = (0, 0, 255)  # 蓝色方块
        
        # 保存图像
        image.save(self.test_image_path)
    
    def test_load_image(self):
        """测试加载图像功能"""
        # 测试成功加载
        image = self.image_processor.load_image(self.test_image_path)
        self.assertIsNotNone(image)
        self.assertEqual(image.shape, (200, 200, 3))  # 检查图像尺寸
        
        # 测试加载不存在的图像
        non_existent_path = os.path.join(self.test_dir, "non_existent.png")
        image = self.image_processor.load_image(non_existent_path)
        self.assertIsNone(image)
    
    def test_save_image(self):
        """测试保存图像功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 保存图像
        output_path = os.path.join(self.test_dir, "saved_image.png")
        success = self.image_processor.save_image(image, output_path)
        self.assertTrue(success)
        self.assertTrue(os.path.exists(output_path))
        
        # 测试保存到无效路径
        invalid_path = os.path.join(self.test_dir, "invalid", "image.png")
        success = self.image_processor.save_image(image, invalid_path)
        self.assertFalse(success)
    
    def test_resize_image(self):
        """测试调整图像大小功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 调整大小
        resized_image = self.image_processor.resize_image(image, 100, 100)
        self.assertIsNotNone(resized_image)
        self.assertEqual(resized_image.shape, (100, 100, 3))
        
        # 测试保持宽高比
        resized_image = self.image_processor.resize_image(image, 150, 150, keep_aspect_ratio=True)
        self.assertIsNotNone(resized_image)
        self.assertEqual(resized_image.shape, (150, 150, 3))
    
    def test_crop_image(self):
        """测试裁剪图像功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 裁剪图像
        cropped_image = self.image_processor.crop_image(image, 50, 50, 150, 150)
        self.assertIsNotNone(cropped_image)
        self.assertEqual(cropped_image.shape, (100, 100, 3))
        
        # 测试无效的裁剪参数
        invalid_cropped = self.image_processor.crop_image(image, 250, 250, 350, 350)
        self.assertIsNone(invalid_cropped)
    
    def test_rotate_image(self):
        """测试旋转图像功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 旋转图像
        rotated_image = self.image_processor.rotate_image(image, 90)
        self.assertIsNotNone(rotated_image)
        self.assertEqual(rotated_image.shape, (200, 200, 3))  # 旋转90度后尺寸不变
        
        # 测试不同角度旋转
        rotated_image = self.image_processor.rotate_image(image, 45)
        self.assertIsNotNone(rotated_image)
        # 旋转45度后尺寸会变大
        self.assertTrue(rotated_image.shape[0] > 200)
        self.assertTrue(rotated_image.shape[1] > 200)
    
    def test_flip_image(self):
        """测试翻转图像功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 水平翻转
        flipped_image = self.image_processor.flip_image(image, horizontal=True, vertical=False)
        self.assertIsNotNone(flipped_image)
        self.assertEqual(flipped_image.shape, (200, 200, 3))
        
        # 垂直翻转
        flipped_image = self.image_processor.flip_image(image, horizontal=False, vertical=True)
        self.assertIsNotNone(flipped_image)
        self.assertEqual(flipped_image.shape, (200, 200, 3))
        
        # 同时水平和垂直翻转
        flipped_image = self.image_processor.flip_image(image, horizontal=True, vertical=True)
        self.assertIsNotNone(flipped_image)
        self.assertEqual(flipped_image.shape, (200, 200, 3))
    
    def test_adjust_brightness(self):
        """测试调整亮度功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 增加亮度
        bright_image = self.image_processor.adjust_brightness(image, 50)
        self.assertIsNotNone(bright_image)
        self.assertEqual(bright_image.shape, (200, 200, 3))
        
        # 降低亮度
        dark_image = self.image_processor.adjust_brightness(image, -50)
        self.assertIsNotNone(dark_image)
        self.assertEqual(dark_image.shape, (200, 200, 3))
        
        # 测试边界值
        max_bright = self.image_processor.adjust_brightness(image, 100)
        self.assertIsNotNone(max_bright)
        min_bright = self.image_processor.adjust_brightness(image, -100)
        self.assertIsNotNone(min_bright)
    
    def test_adjust_contrast(self):
        """测试调整对比度功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 增加对比度
        high_contrast = self.image_processor.adjust_contrast(image, 50)
        self.assertIsNotNone(high_contrast)
        self.assertEqual(high_contrast.shape, (200, 200, 3))
        
        # 降低对比度
        low_contrast = self.image_processor.adjust_contrast(image, -50)
        self.assertIsNotNone(low_contrast)
        self.assertEqual(low_contrast.shape, (200, 200, 3))
    
    def test_adjust_saturation(self):
        """测试调整饱和度功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 增加饱和度
        high_saturation = self.image_processor.adjust_saturation(image, 50)
        self.assertIsNotNone(high_saturation)
        self.assertEqual(high_saturation.shape, (200, 200, 3))
        
        # 降低饱和度
        low_saturation = self.image_processor.adjust_saturation(image, -50)
        self.assertIsNotNone(low_saturation)
        self.assertEqual(low_saturation.shape, (200, 200, 3))
        
        # 完全去饱和（灰度）
        grayscale = self.image_processor.adjust_saturation(image, -100)
        self.assertIsNotNone(grayscale)
        self.assertEqual(grayscale.shape, (200, 200, 3))
    
    def test_convert_to_grayscale(self):
        """测试转换为灰度图像功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 转换为灰度
        grayscale_image = self.image_processor.convert_to_grayscale(image)
        self.assertIsNotNone(grayscale_image)
        # 检查是否为单通道
        if len(grayscale_image.shape) == 2:
            self.assertEqual(grayscale_image.shape, (200, 200))
        else:
            self.assertEqual(grayscale_image.shape, (200, 200, 1))
    
    def test_apply_sepia(self):
        """测试应用棕褐色调功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 应用棕褐色调
        sepia_image = self.image_processor.apply_sepia(image)
        self.assertIsNotNone(sepia_image)
        self.assertEqual(sepia_image.shape, (200, 200, 3))
    
    def test_apply_blur(self):
        """测试应用模糊滤镜功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 应用模糊
        blurred_image = self.image_processor.apply_blur(image, 5)
        self.assertIsNotNone(blurred_image)
        self.assertEqual(blurred_image.shape, (200, 200, 3))
    
    def test_apply_sharpen(self):
        """测试应用锐化滤镜功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 应用锐化
        sharpened_image = self.image_processor.apply_sharpen(image)
        self.assertIsNotNone(sharpened_image)
        self.assertEqual(sharpened_image.shape, (200, 200, 3))
    
    def test_detect_edges(self):
        """测试边缘检测功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 检测边缘
        edges_image = self.image_processor.detect_edges(image)
        self.assertIsNotNone(edges_image)
        # 检查是否为单通道
        if len(edges_image.shape) == 2:
            self.assertEqual(edges_image.shape, (200, 200))
        else:
            self.assertEqual(edges_image.shape, (200, 200, 1))
    
    def test_apply_threshold(self):
        """测试阈值处理功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 应用阈值处理
        threshold_image = self.image_processor.apply_threshold(image, 128)
        self.assertIsNotNone(threshold_image)
        # 检查是否为单通道
        if len(threshold_image.shape) == 2:
            self.assertEqual(threshold_image.shape, (200, 200))
        else:
            self.assertEqual(threshold_image.shape, (200, 200, 1))
    
    def test_adjust_color_channels(self):
        """测试调整颜色通道功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 调整颜色通道
        adjusted_image = self.image_processor.adjust_color_channels(image, red=10, green=-10, blue=0)
        self.assertIsNotNone(adjusted_image)
        self.assertEqual(adjusted_image.shape, (200, 200, 3))
    
    def test_add_text(self):
        """测试添加文本功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 添加文本
        text_image = self.image_processor.add_text(image, "Test Text", 50, 50)
        self.assertIsNotNone(text_image)
        self.assertEqual(text_image.shape, (200, 200, 3))
        
        # 测试带样式的文本
        styled_text_image = self.image_processor.add_text(
            image, "Styled Text", 50, 100, font_scale=1.5, color=(255, 0, 0), thickness=2
        )
        self.assertIsNotNone(styled_text_image)
        self.assertEqual(styled_text_image.shape, (200, 200, 3))
    
    def test_create_collage(self):
        """测试创建拼贴画功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 创建拼贴画（使用相同图像4次）
        images = [image, image, image, image]
        collage = self.image_processor.create_collage(images, rows=2, cols=2)
        self.assertIsNotNone(collage)
        # 拼贴画应该是原来的两倍大
        self.assertEqual(collage.shape, (400, 400, 3))
    
    def test_create_slideshow(self):
        """测试创建幻灯片功能"""
        # 加载图像
        image = self.image_processor.load_image(self.test_image_path)
        
        # 创建幻灯片（使用相同图像3次）
        images = [image, image, image]
        output_path = os.path.join(self.test_dir, "slideshow.mp4")
        success = self.image_processor.create_slideshow(images, output_path, duration=1)
        
        # 注意：这个测试可能需要安装额外的依赖（如ffmpeg）
        # 如果依赖未安装，测试可能会失败
        # 这里我们仅检查函数是否能正常调用，不验证输出文件
        if success:
            self.assertTrue(os.path.exists(output_path))

if __name__ == "__main__":
    unittest.main()