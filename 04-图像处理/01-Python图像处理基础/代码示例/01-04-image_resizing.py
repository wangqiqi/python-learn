#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
图像缩放与几何变换 - 图像处理项目示例
展示图像缩放与几何变换的核心功能和应用

功能特性：
- 图像缩放与几何变换的基础实现
- 实际应用场景演示
- 参数调优和效果对比

学习目标：
- 掌握图像缩放的基本方法
- 理解不同插值算法的特点
- 学会保持宽高比的缩放技巧

魔法学徒注意事项：
- 缩放会影响图像质量，选择合适的插值算法
- 缩小图像通常比放大图像效果好
- 保持宽高比可以避免图像变形

作者：图像处理魔法学院
"""

import cv2
import numpy as np


def basic_resize_magic():
    """基础图像缩放魔法"""
    print("📏 基础图像缩放魔法")
    print("=" * 40)

    # 创建测试图像
    test_img = np.zeros((400, 400, 3), dtype=np.uint8)

    # 绘制一个彩色方块图案
    test_img[100:300, 100:300] = [255, 255, 255]  # 白色方块
    test_img[150:250, 150:250] = [0, 255, 0]      # 绿色内方块
    test_img[175:225, 175:225] = [255, 0, 0]      # 蓝色内方块

    print(f"原始图像尺寸: {test_img.shape[1]}x{test_img.shape[0]}")

    # 1. 等比例缩放魔法
    scale_factors = [0.5, 0.25, 2.0, 3.0]
    for scale in scale_factors:
        resized = cv2.resize(test_img, None, fx=scale, fy=scale)
        print(f"缩放比例 {scale}: {resized.shape[1]}x{resized.shape[0]}")
        cv2.imwrite(f'resize_scale_{scale}.jpg', resized)

    # 2. 指定尺寸缩放魔法
    target_sizes = [(200, 200), (800, 600), (100, 100)]
    for width, height in target_sizes:
        resized = cv2.resize(test_img, (width, height))
        print(f"指定尺寸 {width}x{height}: {resized.shape[1]}x{resized.shape[0]}")
        cv2.imwrite(f'resize_size_{width}x{height}.jpg', resized)

def interpolation_magic():
    """插值算法魔法"""
    print("\n🔍 插值算法魔法")
    print("=" * 40)

    # 创建一个简单的测试图案
    pattern = np.zeros((200, 200, 3), dtype=np.uint8)

    # 绘制网格线
    for i in range(0, 200, 20):
        cv2.line(pattern, (i, 0), (i, 199), (255, 255, 255), 1)
        cv2.line(pattern, (0, i), (199, i), (255, 255, 255), 1)

    # 在交叉点绘制彩色圆点
    for i in range(10, 190, 20):
        for j in range(10, 190, 20):
            color = [np.random.randint(100, 255) for _ in range(3)]
            cv2.circle(pattern, (i, j), 3, color, -1)

    # 放大图像，使用不同的插值算法
    scale_factor = 3.0
    enlarged_size = (int(200 * scale_factor), int(200 * scale_factor))

    # 不同的插值算法
    interpolations = [
        ('INTER_NEAREST', cv2.INTER_NEAREST),
        ('INTER_LINEAR', cv2.INTER_LINEAR),
        ('INTER_CUBIC', cv2.INTER_CUBIC),
        ('INTER_LANCZOS4', cv2.INTER_LANCZOS4)
    ]

    for name, method in interpolations:
        enlarged = cv2.resize(pattern, enlarged_size, interpolation=method)
        cv2.imwrite(f'interpolation_{name.lower()}.jpg', enlarged)
        print(f"{name}插值算法放大完成")

def aspect_ratio_magic():
    """宽高比保持魔法"""
    print("\n📐 宽高比保持魔法")
    print("=" * 40)

    # 创建一个非正方形的测试图像
    rect_img = np.zeros((300, 500, 3), dtype=np.uint8)

    # 绘制一些几何图形
    cv2.rectangle(rect_img, (50, 50), (450, 250), (255, 255, 255), 2)
    cv2.circle(rect_img, (150, 150), 50, (0, 255, 0), -1)
    cv2.circle(rect_img, (350, 150), 50, (255, 0, 0), -1)

    print(f"原始图像尺寸: {rect_img.shape[1]}x{rect_img.shape[0]}")
    print(f"{some_value:.2f}")

    # 1. 保持宽高比的缩放
    target_sizes = [200, 400, 600]

    for target_size in target_sizes:
        # 计算缩放比例
        original_width, original_height = rect_img.shape[1], rect_img.shape[0]
        ratio = target_size / max(original_width, original_height)

        new_width = int(original_width * ratio)
        new_height = int(original_height * ratio)

        resized = cv2.resize(rect_img, (new_width, new_height))
        print(f"保持比例缩放至{max(new_width, new_height)}: {new_width}x{new_height}")

        # 创建白色背景画布
        canvas = np.ones((target_size, target_size, 3), dtype=np.uint8) * 255

        # 将缩放后的图像居中放置
        x_offset = (target_size - new_width) // 2
        y_offset = (target_size - new_height) // 2

        canvas[y_offset:y_offset+new_height, x_offset:x_offset+new_width] = resized
        cv2.imwrite(f'aspect_ratio_{target_size}.jpg', canvas)

def batch_resize_magic():
    """批量缩放魔法"""
    print("\n📦 批量缩放魔法")
    print("=" * 40)

    # 模拟批量处理多个图像
    image_sizes = [
        (800, 600, "landscape_800x600"),
        (600, 800, "portrait_600x800"),
        (1024, 768, "wide_1024x768"),
        (400, 400, "square_400x400")
    ]

    target_width = 300

    for width, height, name in image_sizes:
        # 创建模拟图像
        img = np.random.randint(50, 200, (height, width, 3), dtype=np.uint8)

        # 添加一些特征
        cv2.putText(img, f"{width}x{height}", (50, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        # 计算保持宽高比的新尺寸
        ratio = target_width / width
        new_height = int(height * ratio)

        resized = cv2.resize(img, (target_width, new_height))
        cv2.imwrite(f'batch_resize_{name}.jpg', resized)

        print(f"批量处理 {name}: {width}x{height} -> {target_width}x{new_height}")

def smart_resize_magic():
    """智能缩放魔法"""
    print("\n🧠 智能缩放魔法")
    print("=" * 40)

    # 创建一个复杂的测试图像
    smart_img = np.zeros((600, 800, 3), dtype=np.uint8)

    # 绘制复杂的图案
    for i in range(0, 800, 50):
        cv2.line(smart_img, (i, 0), (i, 599), (255, 255, 255), 1)

    for i in range(0, 600, 50):
        cv2.line(smart_img, (0, i), (799, i), (255, 255, 255), 1)

    # 添加文字
    cv2.putText(smart_img, "SMART RESIZE TEST", (200, 300),
               cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)

    # 智能缩放策略
    strategies = [
        ("快速缩放", cv2.INTER_NEAREST, 0.3),
        ("质量优先", cv2.INTER_CUBIC, 0.3),
        ("平衡选择", cv2.INTER_LINEAR, 0.3),
        ("超高质量", cv2.INTER_LANCZOS4, 0.3)
    ]

    for strategy_name, interpolation, scale in strategies:
        resized = cv2.resize(smart_img, None, fx=scale, fy=scale,
                           interpolation=interpolation)
        cv2.imwrite(f'smart_resize_{strategy_name.lower().replace(" ", "_")}.jpg', resized)
        print(f"{strategy_name}策略缩放完成: {resized.shape[1]}x{resized.shape[0]}")

if __name__ == "__main__":
    print("📏 欢迎来到图像缩放魔法世界！")
    print("让我们探索图像尺寸变化的奥秘...\n")

    basic_resize_magic()
    interpolation_magic()
    aspect_ratio_magic()
    batch_resize_magic()
    smart_resize_magic()

    print("\n🎊 图像缩放魔法学习完成！")
    print("你现在已经掌握了图像缩放的核心魔法技巧。")
