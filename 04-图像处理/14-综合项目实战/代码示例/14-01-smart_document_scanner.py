#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
智能文档扫描仪 - 综合项目实战示例
整合图像处理全流程：预处理 → 边缘检测 → 透视变换 → 增强 → OCR准备

功能特性：
- 文档边缘自动检测
- 透视矫正和几何变换
- 图像增强和降噪
- 文字区域优化

作者：图像处理魔法学院
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage.filters import threshold_local

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class SmartDocumentScanner:
    """智能文档扫描仪"""

    def __init__(self):
        self.original_image = None
        self.processed_image = None
        self.scanned_document = None

    def load_image(self, image_path):
        """加载图像"""
        self.original_image = cv2.imread(image_path)
        if self.original_image is None:
            raise FileNotFoundError(f"无法加载图像: {image_path}")

        print(f"✅ 图像加载成功: {self.original_image.shape}")
        return self.original_image

    def preprocess_image(self, image):
        """图像预处理：降噪、灰度化、滤波"""
        # 转换为灰度图
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # 高斯模糊去噪
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)

        # 边缘增强
        kernel = np.array([[-1,-1,-1],
                          [-1, 9,-1],
                          [-1,-1,-1]])
        sharpened = cv2.filter2D(blurred, -1, kernel)

        return sharpened

    def detect_document_edges(self, image):
        """检测文档边缘"""
        # Canny边缘检测
        edges = cv2.Canny(image, 50, 150)

        # 形态学操作：闭运算连接边缘
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
        closed = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)

        # 寻找轮廓
        contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if not contours:
            raise ValueError("未检测到文档边缘")

        # 找到最大的轮廓（文档边界）
        document_contour = max(contours, key=cv2.contourArea)

        # 近似多边形
        peri = cv2.arcLength(document_contour, True)
        approx = cv2.approxPolyDP(document_contour, 0.02 * peri, True)

        return approx

    def order_points(self, pts):
        """对角点进行排序：左上、右上、右下、左下"""
        rect = np.zeros((4, 2), dtype="float32")

        # 计算重心
        s = pts.sum(axis=1)
        rect[0] = pts[np.argmin(s)]  # 左上
        rect[2] = pts[np.argmax(s)]  # 右下

        diff = np.diff(pts, axis=1)
        rect[1] = pts[np.argmin(diff)]  # 右上
        rect[3] = pts[np.argmax(diff)]  # 左下

        return rect

    def four_point_transform(self, image, pts):
        """四点透视变换"""
        # 获取输入坐标
        rect = self.order_points(pts)
        (tl, tr, br, bl) = rect

        # 计算新图像的宽度
        widthA = np.sqrt(((br[0] - bl[0]) ** 2) + ((br[1] - bl[1]) ** 2))
        widthB = np.sqrt(((tr[0] - tl[0]) ** 2) + ((tr[1] - tl[1]) ** 2))
        maxWidth = max(int(widthA), int(widthB))

        # 计算新图像的高度
        heightA = np.sqrt(((tr[0] - br[0]) ** 2) + ((tr[1] - br[1]) ** 2))
        heightB = np.sqrt(((tl[0] - bl[0]) ** 2) + ((tl[1] - bl[1]) ** 2))
        maxHeight = max(int(heightA), int(heightB))

        # 构建目标坐标
        dst = np.array([
            [0, 0],
            [maxWidth - 1, 0],
            [maxWidth - 1, maxHeight - 1],
            [0, maxHeight - 1]], dtype="float32")

        # 计算透视变换矩阵
        M = cv2.getPerspectiveTransform(rect, dst)

        # 应用透视变换
        warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))

        return warped

    def enhance_document(self, image):
        """文档图像增强"""
        # 自适应阈值分割
        T = threshold_local(image, 11, offset=10, method="gaussian")
        binary = (image > T).astype("uint8") * 255

        # 形态学去噪
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
        cleaned = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)

        return cleaned

    def scan_document(self, image_path):
        """完整的文档扫描流程"""
        print("📄 开始智能文档扫描...")

        # 1. 加载图像
        original = self.load_image(image_path)

        # 2. 预处理
        processed = self.preprocess_image(original)
        self.processed_image = processed

        # 3. 检测文档边缘
        try:
            approx = self.detect_document_edges(processed)
            if len(approx) != 4:
                raise ValueError(f"检测到 {len(approx)} 个角点，需要4个角点")
        except Exception as e:
            print(f"❌ 边缘检测失败: {e}")
            print("尝试使用整个图像作为文档...")
            # 如果检测失败，使用整个图像
            self.scanned_document = self.enhance_document(processed)
            return self.scanned_document

        # 4. 透视变换
        warped = self.four_point_transform(original, approx.reshape(4, 2))

        # 5. 转换为灰度图
        if len(warped.shape) == 3:
            warped_gray = cv2.cvtColor(warped, cv2.COLOR_BGR2GRAY)
        else:
            warped_gray = warped

        # 6. 增强处理
        enhanced = self.enhance_document(warped_gray)
        self.scanned_document = enhanced

        print("✅ 文档扫描完成！")
        return enhanced

    def save_result(self, output_path):
        """保存扫描结果"""
        if self.scanned_document is not None:
            cv2.imwrite(output_path, self.scanned_document)
            print(f"✅ 扫描结果已保存: {output_path}")
        else:
            print("❌ 没有可保存的扫描结果")

    def visualize_process(self):
        """可视化处理过程"""
        if self.original_image is None or self.processed_image is None:
            print("❌ 请先执行文档扫描")
            return

        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        fig.suptitle('智能文档扫描处理流程', fontsize=16)

        # 显示原图
        axes[0, 0].imshow(cv2.cvtColor(self.original_image, cv2.COLOR_BGR2RGB))
        axes[0, 0].set_title('原图')
        axes[0, 0].axis('off')

        # 显示预处理结果
        axes[0, 1].imshow(self.processed_image, cmap='gray')
        axes[0, 1].set_title('预处理')
        axes[0, 1].axis('off')

        # 显示边缘检测
        edges = cv2.Canny(self.processed_image, 50, 150)
        axes[0, 2].imshow(edges, cmap='gray')
        axes[0, 2].set_title('边缘检测')
        axes[0, 2].axis('off')

        # 显示透视变换
        axes[1, 0].imshow(self.scanned_document, cmap='gray')
        axes[1, 0].set_title('透视矫正')
        axes[1, 0].axis('off')

        # 显示二值化结果
        axes[1, 1].imshow(self.scanned_document, cmap='gray')
        axes[1, 1].set_title('二值化增强')
        axes[1, 1].axis('off')

        # 显示直方图
        if len(self.scanned_document.shape) == 2:
            axes[1, 2].hist(self.scanned_document.ravel(), 256, [0, 256])
            axes[1, 2].set_title('灰度直方图')
            axes[1, 2].set_xlabel('灰度值')
            axes[1, 2].set_ylabel('像素数')

        plt.tight_layout()
        plt.savefig('document_scan_process.jpg', dpi=300, bbox_inches='tight')
        plt.show()

        print("✅ 处理流程可视化已保存为 document_scan_process.jpg")


def main():
    """主函数"""
    print("🪄 欢迎使用智能文档扫描仪！")
    print("=" * 50)

    # 创建扫描仪实例
    scanner = SmartDocumentScanner()

    try:
        # 扫描文档
        result = scanner.scan_document('document.jpg')  # 可以替换为实际的文档图像

        # 保存结果
        scanner.save_result('scanned_document.jpg')

        # 可视化处理过程
        scanner.visualize_process()

        print("\n🎉 文档扫描任务完成！")
        print("生成的文件：")
        print("- scanned_document.jpg: 扫描结果")
        print("- document_scan_process.jpg: 处理流程可视化")

    except FileNotFoundError:
        print("❌ 未找到文档图像文件，请准备一个文档照片")
        print("提示：将文档照片命名为 'document.jpg' 放置在当前目录")
    except Exception as e:
        print(f"❌ 扫描过程中出现错误: {e}")


if __name__ == "__main__":
    main()
