#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
噪声去除技术 - 图像处理项目示例
展示噪声去除技术的核心功能和应用

功能特性：
- 噪声去除技术的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


学习目标：
- 掌握不同滤波器的噪声去除特性
- 理解各种滤波算法的优缺点
- 学会根据噪声类型选择合适的滤波方法

魔法学徒注意事项：
- 高斯噪声：高斯滤波效果最好
- 椒盐噪声：中值滤波效果最好
- 运动模糊：维纳滤波或 Lucy-Richardson 算法
- 滤波强度过大会损失图像细节

import cv2
import numpy as np


def add_different_noise_types():
 """添加不同类型的噪声"""
 print("🎭 噪声类型生成魔法")
 print("=" * 40)

 # 读取或创建干净的测试图像
 try:
 clean_img = cv2.imread('clean_image.jpg', cv2.IMREAD_GRAYSCALE)
 if clean_img is None:
 raise FileNotFoundError
 except:
 # 创建一个简单的测试图案
 clean_img = np.zeros((300, 300), dtype=np.uint8)
 cv2.rectangle(clean_img, (50, 50), (250, 250), 255, -1)
 cv2.circle(clean_img, (150, 150), 50, 128, -1)

 # 1. 高斯噪声
 gaussian_noise = np.random.normal(0, 25, clean_img.shape).astype(np.uint8)
 gaussian_noisy = cv2.add(clean_img.astype(np.int16), gaussian_noise.astype(np.int16))
 gaussian_noisy = np.clip(gaussian_noisy, 0, 255).astype(np.uint8)

 # 2. 椒盐噪声
 salt_pepper = clean_img.copy()
 # 添加盐噪声（白色）
 salt_coords = np.random.randint(0, clean_img.shape[0], (1000, 2))
 salt_pepper[salt_coords[:, 0], salt_coords[:, 1]] = 255
 # 添加椒噪声（黑色）
 pepper_coords = np.random.randint(0, clean_img.shape[0], (1000, 2))
 salt_pepper[pepper_coords[:, 0], pepper_coords[:, 1]] = 0

 # 3. 斑点噪声（脉冲噪声）
 impulse_noise = clean_img.copy()
 impulse_coords = np.random.randint(0, clean_img.shape[0], (500, 2))
 impulse_noise[impulse_coords[:, 0], impulse_coords[:, 1]] = np.random.choice([0, 255], 500)

 # 保存各种噪声图像
 cv2.imwrite('clean_original.jpg', clean_img)
 cv2.imwrite('gaussian_noise.jpg', gaussian_noisy)
 cv2.imwrite('salt_pepper_noise.jpg', salt_pepper)
 cv2.imwrite('impulse_noise.jpg', impulse_noise)

 print("不同类型噪声图像已生成!")

 return clean_img, gaussian_noisy, salt_pepper, impulse_noise

def filter_comparison_gaussian():
 """高斯噪声的滤波器对比"""
 print("\n  高斯噪声滤波对比")
 print("=" * 40)

 clean, gaussian_noisy, _, _ = add_different_noise_types()

 # 应用不同滤波器
 filters = {
 '原图': clean,
 '噪声图': gaussian_noisy,
 '均值滤波3x3': cv2.blur(gaussian_noisy, (3, 3)),
 '均值滤波5x5': cv2.blur(gaussian_noisy, (5, 5)),
 '高斯滤波3x3': cv2.GaussianBlur(gaussian_noisy, (3, 3), 0),
 '高斯滤波5x5': cv2.GaussianBlur(gaussian_noisy, (5, 5), 0),
 '中值滤波3x3': cv2.medianBlur(gaussian_noisy, 3),
 '中值滤波5x5': cv2.medianBlur(gaussian_noisy, 5),
 '双边滤波': cv2.bilateralFilter(gaussian_noisy, 9, 75, 75)
 }

 # 计算每种滤波的PSNR（峰值信噪比）
 def calculate_psnr(original, filtered):
 mse = np.mean((original.astype(np.float32) - filtered.astype(np.float32)) ** 2)
 if mse == 0:
 return float('inf')
 max_pixel = 255.0
 psnr = 20 * np.log10(max_pixel / np.sqrt(mse))
 return psnr

 print("高斯噪声滤波效果对比 (PSNR值):")
 print("-" * 50)

 results = []
 for name, filtered in filters.items():
 if name == '噪声图':
 # 计算噪声图像的PSNR
 psnr = calculate_psnr(clean, gaussian_noisy)
 print("<15")
 elif name != '原图':
 psnr = calculate_psnr(clean, filtered)
 print("<15")
 else:
 print("<15")

 results.append(filtered)

 # 保存对比结果
 # 将所有结果水平拼接
 comparison = np.hstack(results)
 cv2.imwrite('gaussian_noise_filter_comparison.jpg', comparison)

 print("\n高斯噪声滤波对比图已保存!")

def filter_comparison_salt_pepper():
 """椒盐噪声的滤波器对比"""
 print("\n🌶  椒盐噪声滤波对比")
 print("=" * 40)

 clean, _, salt_pepper, _ = add_different_noise_types()

 # 应用不同滤波器
 filters = {
 '原图': clean,
 '噪声图': salt_pepper,
 '均值滤波3x3': cv2.blur(salt_pepper, (3, 3)),
 '均值滤波5x5': cv2.blur(salt_pepper, (5, 5)),
 '高斯滤波3x3': cv2.GaussianBlur(salt_pepper, (3, 3), 0),
 '高斯滤波5x5': cv2.GaussianBlur(salt_pepper, (5, 5), 0),
 '中值滤波3x3': cv2.medianBlur(salt_pepper, 3),
 '中值滤波5x5': cv2.medianBlur(salt_pepper, 5),
 '中值滤波7x7': cv2.medianBlur(salt_pepper, 7)
 }

 # 计算每种滤波的PSNR
 def calculate_psnr(original, filtered):
 mse = np.mean((original.astype(np.float32) - filtered.astype(np.float32)) ** 2)
 if mse == 0:
 return float('inf')
 max_pixel = 255.0
 psnr = 20 * np.log10(max_pixel / np.sqrt(mse))
 return psnr

 print("椒盐噪声滤波效果对比 (PSNR值):")
 print("-" * 50)

 results = []
 for name, filtered in filters.items():
 if name == '噪声图':
 psnr = calculate_psnr(clean, salt_pepper)
 print("<15")
 elif name != '原图':
 psnr = calculate_psnr(clean, filtered)
 print("<15")
 else:
 print("<15")

 results.append(filtered)

 # 保存对比结果
 comparison = np.hstack(results)
 cv2.imwrite('salt_pepper_filter_comparison.jpg', comparison)

 print("\n椒盐噪声滤波对比图已保存!")
 print("可以看到中值滤波对椒盐噪声的去除效果最好!")

def advanced_filtering_techniques():
 """高级滤波技术"""
 print("\n  高级滤波技术")
 print("=" * 40)

 # 创建一个包含多种噪声的复杂图像
 clean_img = cv2.imread('test_image.jpg', cv2.IMREAD_GRAYSCALE)
 if clean_img is None:
 clean_img = np.random.randint(100, 200, (400, 400), dtype=np.uint8)

 # 添加多种噪声
 noisy_img = clean_img.copy().astype(np.float32)

 # 高斯噪声
 gaussian_noise = np.random.normal(0, 10, clean_img.shape)
 noisy_img += gaussian_noise

 # 椒盐噪声
 salt_pepper_coords = np.random.randint(0, clean_img.shape[0], (200, 2))
 noisy_img[salt_pepper_coords[:, 0], salt_pepper_coords[:, 1]] = np.random.choice([0, 255], 200)

 noisy_img = np.clip(noisy_img, 0, 255).astype(np.uint8)

 # 1. 非局部均值去噪 (NL-Means)
 nl_means_denoised = cv2.fastNlMeansDenoising(noisy_img, None, 10, 7, 21)

 # 2. 联合双边滤波
 bilateral = cv2.bilateralFilter(noisy_img, 9, 75, 75)

 # 3. 导向滤波（需要OpenCV contrib）
 try:
 guided = cv2.ximgproc.guidedFilter(noisy_img.astype(np.float32),
 noisy_img.astype(np.float32), 4, 0.01)
 guided = guided.astype(np.uint8)
 except:
 guided = bilateral  # 如果没有contrib，使用双边滤波代替

 # 保存高级滤波结果
 cv2.imwrite('complex_noise.jpg', noisy_img)
 cv2.imwrite('nl_means_denoised.jpg', nl_means_denoised)
 cv2.imwrite('bilateral_filtered.jpg', bilateral)
 cv2.imwrite('guided_filtered.jpg', guided)

 print("高级滤波技术结果已保存!")

def real_world_filtering_scenario():
 """实际场景的滤波应用"""
 print("\n🌍 实际场景滤波应用")
 print("=" * 40)

 # 模拟真实世界的图像处理场景

 # 1. 老照片修复场景
 old_photo = np.random.randint(50, 200, (300, 300), dtype=np.uint8)
 # 添加划痕（模拟老照片损伤）
 for _ in range(20):
 x1, y1 = np.random.randint(0, 300, 2)
 x2, y2 = np.random.randint(0, 300, 2)
 cv2.line(old_photo, (x1, y1), (x2, y2), 255, 1)

 # 使用中值滤波修复划痕
 repaired_photo = cv2.medianBlur(old_photo, 3)

 # 2. 低光照片增强场景
 low_light = np.random.randint(10, 80, (300, 300), dtype=np.uint8)
 # 添加噪点
 noise_coords = np.random.randint(0, 300, (1000, 2))
 low_light[noise_coords[:, 0], noise_coords[:, 1]] += np.random.randint(-20, 20, 1000)

 # 使用高斯滤波降噪，然后增强对比度
 denoised = cv2.GaussianBlur(low_light, (3, 3), 0)
 enhanced = cv2.convertScaleAbs(denoised, alpha=1.5, beta=30)

 # 保存实际应用结果
 cv2.imwrite('old_photo_damaged.jpg', old_photo)
 cv2.imwrite('old_photo_repaired.jpg', repaired_photo)
 cv2.imwrite('low_light_noisy.jpg', low_light)
 cv2.imwrite('low_light_enhanced.jpg', enhanced)

 print("实际场景滤波应用结果已保存!")

def filtering_pipeline_demo():
 """滤波处理流水线演示"""
 print("\n  滤波处理流水线")
 print("=" * 40)

 # 创建一个需要多步处理的复杂图像
 img = cv2.imread('test_image.jpg')
 if img is None:
 img = np.random.randint(0, 256, (400, 400, 3), dtype=np.uint8)

 # 模拟完整的图像预处理流水线
 pipeline_steps = []

 # 原始图像
 pipeline_steps.append(("1.原始图像", img.copy()))

 # 1. 降噪预处理
 denoised = cv2.bilateralFilter(img, 9, 75, 75)
 pipeline_steps.append(("2.双边降噪", denoised))

 # 2. 锐化增强
 kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
 sharpened = cv2.filter2D(denoised, -1, kernel)
 pipeline_steps.append(("3.锐化增强", sharpened))

 # 3. 对比度增强
 lab = cv2.cvtColor(sharpened, cv2.COLOR_BGR2LAB)
 clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
 lab[:, :, 0] = clahe.apply(lab[:, :, 0])
 enhanced = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
 pipeline_steps.append(("4.对比度增强", enhanced))

 # 4. 最终降噪
 final = cv2.GaussianBlur(enhanced, (3, 3), 0)
 pipeline_steps.append(("5.最终优化", final))

 # 保存流水线结果
 for step_name, step_img in pipeline_steps:
 filename = step_name.replace(".", "").replace(" ", "_") + ".jpg"
 cv2.imwrite(filename, step_img)

 # 创建对比图
 thumbnails = []
 for _, step_img in pipeline_steps:
 # 缩放为统一尺寸
 thumb = cv2.resize(step_img, (150, 150))
 thumbnails.append(thumb)

 comparison = np.hstack(thumbnails)
 cv2.imwrite('filtering_pipeline.jpg', comparison)

 print("滤波处理流水线结果已保存!")
 print("从左到右展示了完整的图像处理流程。")

if __name__ == "__main__":
 print("🎪 欢迎来到噪声去除魔法世界！")
 print("让我们探索各种滤波魔法的奥秘...\n")

 filter_comparison_gaussian()
 filter_comparison_salt_pepper()
 advanced_filtering_techniques()
 real_world_filtering_scenario()
 filtering_pipeline_demo()

 print("\n  噪声去除魔法学习完成！")
 print("你现在已经掌握了图像滤波降噪的核心魔法技巧。")
