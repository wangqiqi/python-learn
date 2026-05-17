#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AI图像分析平台 - 综合项目实战示例
整合计算机视觉全栈技术：目标检测 → 特征提取 → 图像分割 → 智能分析

功能特性：
- 多目标检测和识别
- 图像内容特征分析
- 智能图像分割
- 综合分析报告生成

作者：图像处理魔法学院
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage import feature, segmentation, color
import json
from datetime import datetime

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


class AIImageAnalyzer:
    """AI图像分析平台"""

    def __init__(self):
        self.image = None
        self.analysis_results = {}
        self.timestamp = datetime.now().isoformat()

    def load_image(self, image_path):
        """加载分析图像"""
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise FileNotFoundError(f"无法加载图像: {image_path}")

        print(f"✅ 图像加载成功: {self.image.shape}")
        return self.image

    def detect_faces(self, image):
        """人脸检测"""
        # 加载人脸检测器
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)

        face_results = []
        for (x, y, w, h) in faces:
            face_info = {
                'position': (int(x), int(y), int(w), int(h)),
                'center': (int(x + w/2), int(y + h/2)),
                'area': int(w * h)
            }
            face_results.append(face_info)

        self.analysis_results['faces'] = face_results
        print(f"✅ 检测到 {len(face_results)} 个人脸")
        return face_results

    def extract_features(self, image):
        """特征提取分析"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # Harris角点检测
        harris_corners = cv2.cornerHarris(gray, 2, 3, 0.04)
        harris_corners = cv2.dilate(harris_corners, None)
        corner_threshold = 0.01 * harris_corners.max()
        corners = np.where(harris_corners > corner_threshold)

        # SIFT特征检测
        sift = cv2.SIFT_create()
        keypoints, descriptors = sift.detectAndCompute(gray, None)

        # 颜色直方图分析
        hist_b = cv2.calcHist([image], [0], None, [256], [0, 256])
        hist_g = cv2.calcHist([image], [1], None, [256], [0, 256])
        hist_r = cv2.calcHist([image], [2], None, [256], [0, 256])

        feature_results = {
            'harris_corners': len(corners[0]),
            'sift_keypoints': len(keypoints) if keypoints else 0,
            'color_histogram': {
                'blue': hist_b.flatten().tolist()[:10],  # 只保存前10个bin
                'green': hist_g.flatten().tolist()[:10],
                'red': hist_r.flatten().tolist()[:10]
            },
            'image_stats': {
                'brightness': float(np.mean(gray)),
                'contrast': float(np.std(gray)),
                'entropy': float(self._calculate_entropy(gray))
            }
        }

        self.analysis_results['features'] = feature_results
        print("✅ 特征提取完成")
        return feature_results

    def _calculate_entropy(self, image):
        """计算图像熵"""
        hist = cv2.calcHist([image], [0], None, [256], [0, 256])
        hist = hist / hist.sum()
        hist = hist[hist > 0]
        entropy = -np.sum(hist * np.log2(hist))
        return entropy

    def segment_image(self, image):
        """智能图像分割"""
        # 转换为LAB色彩空间
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

        # K-means聚类分割
        pixels = lab.reshape((-1, 3))
        pixels = np.float32(pixels)

        # 定义K-means参数
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 0.2)
        k = 3  # 聚类数
        _, labels, centers = cv2.kmeans(pixels, k, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)

        centers = np.uint8(centers)
        segmented = centers[labels.flatten()]
        segmented = segmented.reshape(lab.shape)

        # 转换为RGB用于显示
        segmented_rgb = cv2.cvtColor(segmented, cv2.COLOR_LAB2RGB)

        segmentation_results = {
            'segments': k,
            'segmented_image': segmented_rgb,
            'cluster_centers': centers.tolist()
        }

        self.analysis_results['segmentation'] = segmentation_results
        print(f"✅ 图像分割完成，发现 {k} 个主要区域")
        return segmentation_results

    def analyze_motion(self, video_path=None):
        """运动分析（如果有视频）"""
        if video_path and video_path.endswith(('.mp4', '.avi', '.mov')):
            cap = cv2.VideoCapture(video_path)

            # 背景减除
            fgbg = cv2.createBackgroundSubtractorMOG2()

            motion_frames = []
            frame_count = 0

            while frame_count < 10:  # 只分析前10帧
                ret, frame = cap.read()
                if not ret:
                    break

                fgmask = fgbg.apply(frame)
                motion_frames.append(fgmask)
                frame_count += 1

            cap.release()

            motion_results = {
                'frames_analyzed': len(motion_frames),
                'motion_detected': any(np.sum(frame > 0) > 100 for frame in motion_frames)
            }

            self.analysis_results['motion'] = motion_results
            print("✅ 运动分析完成")
            return motion_results

        return None

    def generate_report(self):
        """生成综合分析报告"""
        report = {
            'timestamp': self.timestamp,
            'image_info': {
                'shape': self.image.shape if self.image is not None else None,
                'channels': self.image.shape[2] if self.image is not None and len(self.image.shape) > 2 else 1
            },
            'analysis_results': self.analysis_results,
            'summary': self._generate_summary()
        }

        # 保存JSON报告
        with open('ai_analysis_report.json', 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)

        print("✅ 分析报告已生成: ai_analysis_report.json")
        return report

    def _generate_summary(self):
        """生成分析摘要"""
        summary = {
            'total_faces': len(self.analysis_results.get('faces', [])),
            'total_features': self.analysis_results.get('features', {}).get('sift_keypoints', 0),
            'segments_found': self.analysis_results.get('segmentation', {}).get('segments', 0),
            'image_quality': self._assess_image_quality()
        }
        return summary

    def _assess_image_quality(self):
        """评估图像质量"""
        if 'features' not in self.analysis_results:
            return "unknown"

        brightness = self.analysis_results['features']['image_stats']['brightness']
        contrast = self.analysis_results['features']['image_stats']['contrast']

        if brightness < 50:
            quality = "too_dark"
        elif brightness > 200:
            quality = "too_bright"
        elif contrast < 20:
            quality = "low_contrast"
        else:
            quality = "good"

        return quality

    def visualize_analysis(self):
        """可视化分析结果"""
        if self.image is None:
            print("❌ 请先加载图像")
            return

        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('AI图像分析结果可视化', fontsize=16)

        # 原图
        axes[0, 0].imshow(cv2.cvtColor(self.image, cv2.COLOR_BGR2RGB))
        axes[0, 0].set_title('原图')
        axes[0, 0].axis('off')

        # 人脸检测结果
        face_image = self.image.copy()
        for face in self.analysis_results.get('faces', []):
            x, y, w, h = face['position']
            cv2.rectangle(face_image, (x, y), (x+w, y+h), (0, 255, 0), 2)
        axes[0, 1].imshow(cv2.cvtColor(face_image, cv2.COLOR_BGR2RGB))
        axes[0, 1].set_title(f'人脸检测 ({len(self.analysis_results.get("faces", []))}张)')
        axes[0, 1].axis('off')

        # 分割结果
        if 'segmentation' in self.analysis_results:
            axes[0, 2].imshow(self.analysis_results['segmentation']['segmented_image'])
            axes[0, 2].set_title(f'图像分割 ({self.analysis_results["segmentation"]["segments"]}个区域)')
            axes[0, 2].axis('off')

        # 特征点可视化
        if 'features' in self.analysis_results:
            gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
            sift = cv2.SIFT_create()
            keypoints, _ = sift.detectAndCompute(gray, None)
            kp_image = cv2.drawKeypoints(self.image, keypoints, None, color=(0, 255, 0))
            axes[1, 0].imshow(cv2.cvtColor(kp_image, cv2.COLOR_BGR2RGB))
            axes[1, 0].set_title(f'SIFT特征点 ({len(keypoints)}个)')
            axes[1, 0].axis('off')

        # 颜色直方图
        if 'features' in self.analysis_results:
            colors = ['blue', 'green', 'red']
            for i, color in enumerate(colors):
                hist_data = self.analysis_results['features']['color_histogram'][color][:50]  # 只显示前50个bin
                axes[1, 1].plot(hist_data, color=color, alpha=0.7, label=color.capitalize())
            axes[1, 1].set_title('颜色直方图')
            axes[1, 1].legend()
            axes[1, 1].set_xlabel('颜色强度')
            axes[1, 1].set_ylabel('像素数')

        # 分析摘要
        axes[1, 2].axis('off')
        summary_text = "分析摘要:\n\n"
        summary_text += f"人脸数量: {len(self.analysis_results.get('faces', []))}\n"
        summary_text += f"SIFT特征: {self.analysis_results.get('features', {}).get('sift_keypoints', 0)}\n"
        summary_text += f"分割区域: {self.analysis_results.get('segmentation', {}).get('segments', 0)}\n"
        summary_text += f"图像质量: {self._assess_image_quality()}"
        axes[1, 2].text(0.1, 0.5, summary_text, transform=axes[1, 2].transAxes,
                       fontsize=12, verticalalignment='center')

        plt.tight_layout()
        plt.savefig('ai_analysis_visualization.jpg', dpi=300, bbox_inches='tight')
        plt.show()

        print("✅ 分析结果可视化已保存为 ai_analysis_visualization.jpg")

    def comprehensive_analysis(self, image_path, video_path=None):
        """执行完整的AI图像分析"""
        print("🤖 开始AI图像分析...")
        print("=" * 50)

        try:
            # 1. 加载图像
            image = self.load_image(image_path)

            # 2. 人脸检测
            faces = self.detect_faces(image)

            # 3. 特征提取
            features = self.extract_features(image)

            # 4. 图像分割
            segmentation = self.segment_image(image)

            # 5. 运动分析（如果有视频）
            motion = self.analyze_motion(video_path)

            # 6. 生成报告
            report = self.generate_report()

            # 7. 可视化结果
            self.visualize_analysis()

            print("\n🎉 AI图像分析完成！")
            print("生成的文件：")
            print("- ai_analysis_report.json: 详细分析报告")
            print("- ai_analysis_visualization.jpg: 结果可视化")

            return report

        except Exception as e:
            print(f"❌ 分析过程中出现错误: {e}")
            return None


def main():
    """主函数"""
    print("🎨 AI图像分析平台启动！")
    print("=" * 50)

    # 创建分析器实例
    analyzer = AIImageAnalyzer()

    try:
        # 执行综合分析
        result = analyzer.comprehensive_analysis('analysis_image.jpg')  # 替换为实际图像

        if result:
            print("\n📊 分析完成摘要：")
            summary = result['summary']
            print(f"- 检测到人脸: {summary['total_faces']} 张")
            print(f"- 提取特征点: {summary['total_features']} 个")
            print(f"- 图像分割: {summary['segments_found']} 个区域")
            print(f"- 图像质量: {summary['image_quality']}")

    except FileNotFoundError:
        print("❌ 未找到分析图像文件")
        print("请准备一张图像文件并命名为 'analysis_image.jpg'")
    except Exception as e:
        print(f"❌ 分析失败: {e}")


if __name__ == "__main__":
    main()
