#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
高级图像分割 - 分水岭与GrabCut算法
展示真正高级的图像分割技术：分水岭算法和GrabCut算法

功能特性：
- 分水岭算法：基于距离变换的分割
- GrabCut算法：基于图割的交互式分割
- 高级分割效果对比

作者：图像处理魔法学院
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage import data
from skimage.segmentation import watershed
from skimage.feature import peak_local_max
from scipy import ndimage

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


def watershed_segmentation_advanced():
    """高级分水岭分割演示"""
    print("🏔️ 高级分水岭分割魔法")

    # 加载测试图像
    coins = data.coins()
    coins = cv2.medianBlur(coins, 3)  # 中值滤波去噪

    # 创建二值图像
    ret, thresh = cv2.threshold(coins, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # 形态学操作
    kernel = np.ones((3,3), np.uint8)
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
    sure_bg = cv2.dilate(opening, kernel, iterations=3)

    # 寻找前景区域
    dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
    ret, sure_fg = cv2.threshold(dist_transform, 0.7*dist_transform.max(), 255, 0)

    # 寻找未知区域
    sure_fg = np.uint8(sure_fg)
    unknown = cv2.subtract(sure_bg, sure_fg)

    # 标记标签
    ret, markers = cv2.connectedComponents(sure_fg)
    markers = markers + 1
    markers[unknown==255] = 0

    # 应用分水岭
    markers = cv2.watershed(coins, markers)
    coins[markers == -1] = [255,0,0]  # 边界标记为红色

    # 显示结果
    plt.figure(figsize=(12, 8))

    plt.subplot(231), plt.imshow(coins, 'gray'), plt.title('原图')
    plt.subplot(232), plt.imshow(thresh, 'gray'), plt.title('二值化')
    plt.subplot(233), plt.imshow(sure_bg, 'gray'), plt.title('背景')
    plt.subplot(234), plt.imshow(dist_transform, 'gray'), plt.title('距离变换')
    plt.subplot(235), plt.imshow(sure_fg, 'gray'), plt.title('前景')
    plt.subplot(236), plt.imshow(coins), plt.title('分水岭分割结果')

    plt.tight_layout()
    plt.savefig('watershed_advanced_result.jpg', dpi=300, bbox_inches='tight')
    plt.show()

    print("高级分水岭分割结果已保存为 watershed_advanced_result.jpg")


def grabcut_segmentation_demo():
    """GrabCut交互式分割演示"""
    print("\n✂️ GrabCut交互式分割魔法")

    # 加载图像
    img = cv2.imread('coins.png')  # 或者使用其他测试图像
    if img is None:
        # 创建测试图像
        img = np.zeros((300, 400, 3), dtype=np.uint8)
        cv2.rectangle(img, (50, 50), (350, 250), (100, 150, 200), -1)
        cv2.circle(img, (200, 150), 80, (200, 100, 50), -1)
        cv2.ellipse(img, (200, 150), (60, 40), 30, 0, 360, (150, 200, 100), -1)

    # 创建mask
    mask = np.zeros(img.shape[:2], np.uint8)

    # 创建背景和前景模型
    bgdModel = np.zeros((1,65), np.float64)
    fgdModel = np.zeros((1,65), np.float64)

    # 定义感兴趣区域 (ROI)
    rect = (50, 50, 300, 200)  # (x, y, w, h)

    # 应用GrabCut
    cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)

    # 创建mask，只保留可能的和确定的前景
    mask2 = np.where((mask==2)|(mask==0), 0, 1).astype('uint8')

    # 应用mask
    img_grabcut = img * mask2[:,:,np.newaxis]

    # 显示结果
    plt.figure(figsize=(12, 4))

    plt.subplot(131), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), plt.title('原图')
    plt.subplot(132), plt.imshow(mask, 'gray'), plt.title('Mask')
    plt.subplot(133), plt.imshow(cv2.cvtColor(img_grabcut, cv2.COLOR_BGR2RGB)), plt.title('GrabCut结果')

    plt.tight_layout()
    plt.savefig('grabcut_result.jpg', dpi=300, bbox_inches='tight')
    plt.show()

    print("GrabCut分割结果已保存为 grabcut_result.jpg")


def interactive_grabcut_segmentation():
    """交互式GrabCut分割"""
    print("\n🎮 交互式GrabCut分割")

    # 加载图像
    img = cv2.imread('coins.png')
    if img is None:
        img = np.zeros((300, 400, 3), dtype=np.uint8)
        cv2.rectangle(img, (50, 50), (350, 250), (100, 150, 200), -1)
        cv2.circle(img, (200, 150), 80, (200, 100, 50), -1)

    # 转换为RGB用于matplotlib
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # 初始化mask
    mask = np.zeros(img.shape[:2], dtype=np.uint8)
    bgdModel = np.zeros((1,65), np.float64)
    fgdModel = np.zeros((1,65), np.float64)

    # 创建交互式界面
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle('交互式GrabCut分割 - 点击选择前景和背景区域')

    # 显示原图
    axes[0].imshow(img_rgb)
    axes[0].set_title('原图 (点击选择矩形区域)')
    axes[0].axis('off')

    # 显示当前mask
    mask_display = axes[1].imshow(mask, 'gray', vmin=0, vmax=3)
    axes[1].set_title('分割Mask')
    axes[1].axis('off')

    # 显示分割结果
    result_display = axes[2].imshow(img_rgb)
    axes[2].set_title('分割结果')
    axes[2].axis('off')

    rect = None
    selecting = False
    start_point = None

    def on_click(event):
        nonlocal rect, selecting, start_point

        if event.inaxes == axes[0]:
            if event.button == 1:  # 左键开始选择
                start_point = (int(event.xdata), int(event.ydata))
                selecting = True
            elif event.button == 3 and start_point:  # 右键完成选择
                end_point = (int(event.xdata), int(event.ydata))
                rect = (min(start_point[0], end_point[0]),
                       min(start_point[1], end_point[1]),
                       abs(end_point[0] - start_point[0]),
                       abs(end_point[1] - start_point[1]))

                # 应用GrabCut
                mask.fill(0)  # 重置mask
                cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)

                # 更新显示
                mask2 = np.where((mask==2)|(mask==0), 0, 1).astype('uint8')
                result = img * mask2[:,:,np.newaxis]
                result_rgb = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)

                mask_display.set_data(mask)
                result_display.set_data(result_rgb)

                fig.canvas.draw()
                print(f"矩形区域: {rect}")
                print("GrabCut分割完成！")

    fig.canvas.mpl_connect('button_press_event', on_click)
    plt.tight_layout()
    plt.show()


def compare_advanced_segmentation():
    """比较高级分割算法"""
    print("\n⚖️ 高级分割算法对比")

    # 创建测试图像
    img = np.zeros((200, 300, 3), dtype=np.uint8)
    cv2.rectangle(img, (20, 20), (280, 180), (150, 150, 150), -1)
    cv2.circle(img, (100, 100), 40, (200, 100, 50), -1)
    cv2.circle(img, (200, 120), 35, (100, 200, 100), -1)
    cv2.ellipse(img, (150, 80), (25, 40), 45, 0, 360, (50, 100, 200), -1)

    plt.figure(figsize=(15, 5))

    # 原图
    plt.subplot(131), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), plt.title('原图')

    # GrabCut
    mask = np.zeros(img.shape[:2], np.uint8)
    rect = (30, 30, 240, 120)
    bgdModel = np.zeros((1,65), np.float64)
    fgdModel = np.zeros((1,65), np.float64)
    cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)
    mask_gc = np.where((mask==2)|(mask==0), 0, 1).astype('uint8')
    result_gc = img * mask_gc[:,:,np.newaxis]

    plt.subplot(132), plt.imshow(cv2.cvtColor(result_gc, cv2.COLOR_BGR2RGB)), plt.title('GrabCut分割')

    # 分水岭预处理版本（简化的）
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # 距离变换
    dist = cv2.distanceTransform(thresh, cv2.DIST_L2, 5)
    ret, sure_fg = cv2.threshold(dist, 0.5*dist.max(), 255, 0)

    # 寻找未知区域
    sure_fg = np.uint8(sure_fg)
    unknown = cv2.subtract(thresh, sure_fg)

    # 标记
    ret, markers = cv2.connectedComponents(sure_fg)
    markers = markers + 1
    markers[unknown==255] = 0

    # 分水岭
    markers = cv2.watershed(img, markers)
    img_ws = img.copy()
    img_ws[markers == -1] = [255, 0, 0]  # 边界为红色

    plt.subplot(133), plt.imshow(cv2.cvtColor(img_ws, cv2.COLOR_BGR2RGB)), plt.title('分水岭分割')

    plt.tight_layout()
    plt.savefig('advanced_segmentation_comparison.jpg', dpi=300, bbox_inches='tight')
    plt.show()

    print("高级分割算法对比结果已保存为 advanced_segmentation_comparison.jpg")


def main():
    """主函数"""
    print("🎨 欢迎来到高级图像分割魔法世界！")
    print("=" * 50)

    try:
        watershed_segmentation_advanced()
        grabcut_segmentation_demo()
        compare_advanced_segmentation()

        print("\n✨ 高级图像分割魔法学习完成！")
        print("掌握的魔法技能：")
        print("- 分水岭算法分割")
        print("- GrabCut交互式分割")
        print("- 高级分割算法对比")

    except Exception as e:
        print(f"魔法出现异常: {e}")
        print("请检查图像文件是否存在或OpenCV是否正确安装")


if __name__ == "__main__":
    main()
