#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
基础特征提取 - 图像处理项目示例
展示基础特征提取的核心功能和应用

功能特性：
- 基础特征提取的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
图像特征提取与描述符示例代码
本文件包含了角点检测、SIFT、SURF、ORB特征提取以及特征匹配的示例代码

import cv2
import matplotlib.pyplot as plt
import numpy as np


# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


def harris_corner_detection():
 """Harris角点检测示例"""
 print("运行Harris角点检测示例...")
 
 # 创建一个简单的测试图像（棋盘格）
 img = np.zeros((300, 300), dtype=np.uint8)
 for i in range(0, 300, 30):
 img[i:i+10, :] = 255
 for j in range(0, 300, 30):
 img[:, j:j+10] = 255
 
 # 应用Harris角点检测
 gray = np.float32(img)
 dst = cv2.cornerHarris(gray, 2, 3, 0.04)

 # 结果用于标记，扩大角点标记
 dst = cv2.dilate(dst, None)

 # 阈值化，标记角点
 img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
 img_color[dst > 0.01 * dst.max()] = [0, 0, 255]
 
 # 显示结果
 plt.figure(figsize=(10, 8))
 plt.imshow(cv2.cvtColor(img_color, cv2.COLOR_BGR2RGB))
 plt.title('Harris角点检测结果')
 plt.axis('off')
 plt.show()


def shi_tomasi_corner_detection():
 """Shi-Tomasi角点检测示例"""
 print("运行Shi-Tomasi角点检测示例...")
 
 # 创建一个简单的测试图像（棋盘格）
 img = np.zeros((300, 300), dtype=np.uint8)
 for i in range(0, 300, 30):
 img[i:i+10, :] = 255
 for j in range(0, 300, 30):
 img[:, j:j+10] = 255
 
 # 应用Shi-Tomasi角点检测
 corners = cv2.goodFeaturesToTrack(img, 25, 0.01, 10)
 corners = np.int0(corners)
 
 # 绘制检测到的角点
 img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
 for i in corners:
 x, y = i.ravel()
 cv2.circle(img_color, (x, y), 3, (0, 0, 255), -1)
 
 # 显示结果
 plt.figure(figsize=(10, 8))
 plt.imshow(cv2.cvtColor(img_color, cv2.COLOR_BGR2RGB))
 plt.title('Shi-Tomasi角点检测结果')
 plt.axis('off')
 plt.show()


def sift_feature_extraction():
 """SIFT特征提取示例"""
 print("运行SIFT特征提取示例...")
 
 # 创建一个简单的测试图像
 img = np.zeros((300, 300, 3), dtype=np.uint8)
 cv2.rectangle(img, (50, 50), (150, 150), (255, 0, 0), -1)
 cv2.circle(img, (200, 200), 50, (0, 255, 0), -1)
 
 # 转换为灰度图
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
 
 # 创建SIFT对象
sift = cv2.SIFT_create()
 
 # 检测关键点和计算描述符
 keypoints, descriptors = sift.detectAndCompute(gray, None)
 
 # 在图像上绘制关键点
 img_with_keypoints = cv2.drawKeypoints(
 gray, keypoints, None, flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS
 )
 
 # 显示结果
 plt.figure(figsize=(12, 10))
 plt.subplot(121), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), plt.title('原始图像')
 plt.axis('off')
 plt.subplot(122), plt.imshow(img_with_keypoints, cmap='gray'), plt.title('SIFT特征点')
 plt.axis('off')
 plt.show()


def orb_feature_extraction():
 """ORB特征提取示例"""
 print("运行ORB特征提取示例...")
 
 # 创建一个简单的测试图像
 img = np.zeros((300, 300, 3), dtype=np.uint8)
 cv2.rectangle(img, (50, 50), (150, 150), (255, 0, 0), -1)
 cv2.circle(img, (200, 200), 50, (0, 255, 0), -1)
 
 # 转换为灰度图
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
 
 # 创建ORB对象
 orb = cv2.ORB_create()
 
 # 检测关键点和计算描述符
 keypoints, descriptors = orb.detectAndCompute(gray, None)
 
 # 在图像上绘制关键点
 img_with_keypoints = cv2.drawKeypoints(
 gray, keypoints, None, color=(0, 255, 0), flags=0
 )
 
 # 显示结果
 plt.figure(figsize=(12, 10))
 plt.subplot(121), plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), plt.title('原始图像')
 plt.axis('off')
 plt.subplot(122), plt.imshow(cv2.cvtColor(img_with_keypoints, cv2.COLOR_BGR2RGB)), plt.title('ORB特征点')
 plt.axis('off')
 plt.show()


def feature_matching():
 """特征匹配示例"""
 print("运行特征匹配示例...")
 
 # 创建第一张图像（对象）
 img1 = np.zeros((200, 200, 3), dtype=np.uint8)
 cv2.rectangle(img1, (50, 50), (150, 150), (255, 0, 0), -1)
 cv2.circle(img1, (100, 100), 30, (0, 255, 0), -1)
 
 # 创建第二张图像（场景）
 img2 = np.zeros((300, 300, 3), dtype=np.uint8)
 # 将第一张图像旋转并放置在第二张图像中
 M = cv2.getRotationMatrix2D((100, 100), 30, 0.8)
 rotated = cv2.warpAffine(img1, M, (200, 200))
 img2[50:250, 50:250] = rotated
 
 # 添加一些其他元素
 cv2.circle(img2, (250, 100), 40, (0, 0, 255), -1)
 cv2.line(img2, (0, 250), (300, 250), (255, 255, 255), 5)
 
 # 转换为灰度图
gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
 
 # 创建SIFT对象
sift = cv2.SIFT_create()
 
 # 检测关键点和计算描述符
 kp1, des1 = sift.detectAndCompute(gray1, None)
kp2, des2 = sift.detectAndCompute(gray2, None)
 
 # 创建暴力匹配器
bf = cv2.BFMatcher()
 matches = bf.knnMatch(des1, des2, k=2)
 
 # 应用比率测试
good_matches = []
 for m, n in matches:
 if m.distance < 0.75 * n.distance:
 good_matches.append([m])
 
 # 绘制匹配结果
 img_matches = cv2.drawMatchesKnn(img1, kp1, img2, kp2, good_matches, None, flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
 
 # 显示结果
 plt.figure(figsize=(15, 10))
 plt.imshow(cv2.cvtColor(img_matches, cv2.COLOR_BGR2RGB))
 plt.title('SIFT特征匹配结果')
 plt.axis('off')
 plt.show()


def image_stitching():
 """图像拼接示例"""
 print("运行图像拼接示例...")
 
 # 创建左侧图像
 left_img = np.zeros((300, 300, 3), dtype=np.uint8)
 cv2.rectangle(left_img, (50, 50), (150, 150), (255, 0, 0), -1)
 cv2.circle(left_img, (200, 200), 50, (0, 255, 0), -1)
 
 # 创建右侧图像（与左侧图像有重叠）
 right_img = np.zeros((300, 300, 3), dtype=np.uint8)
 # 从左侧图像复制一部分
 right_img[:, :150] = left_img[:, 150:]
 # 添加新元素
 cv2.ellipse(right_img, (220, 100), (80, 50), 0, 0, 360, (0, 0, 255), -1)
 
 # 转换为灰度图
gray1 = cv2.cvtColor(left_img, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(right_img, cv2.COLOR_BGR2GRAY)
 
 # 创建SIFT对象
sift = cv2.SIFT_create()
 
 # 检测关键点和计算描述符
 kp1, des1 = sift.detectAndCompute(gray1, None)
kp2, des2 = sift.detectAndCompute(gray2, None)
 
 # 创建FLANN匹配器
 FLANN_INDEX_KDTREE = 1
 index_params = dict(algorithm=FLANN_INDEX_KDTREE, trees=5)
 search_params = dict(checks=50)
 flann = cv2.FlannBasedMatcher(index_params, search_params)
 matches = flann.knnMatch(des1, des2, k=2)
 
 # 应用比率测试
good = []
 for m, n in matches:
 if m.distance < 0.7 * n.distance:
 good.append(m)
 
 # 确保至少有10个匹配点以进行拼接
 if len(good) > 10:
 # 获取匹配点的坐标
 src_pts = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1, 1, 2)
 dst_pts = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1, 1, 2)
 
 # 计算单应性矩阵
 M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
 
 # 使用单应性矩阵进行透视变换
 h, w = left_img.shape[:2]
 pts = np.float32([[0, 0], [0, h-1], [w-1, h-1], [w-1, 0]]).reshape(-1, 1, 2)
 dst = cv2.perspectiveTransform(pts, M)
 
 # 计算拼接后的图像尺寸
 points = np.concatenate((dst, np.float32([[0, 0], [0, right_img.shape[0]-1], [right_img.shape[1]-1, right_img.shape[0]-1], [right_img.shape[1]-1, 0]]).reshape(-1, 1, 2)), axis=0)
 [x_min, y_min] = np.int32(points.min(axis=0).ravel() - 0.5)
 [x_max, y_max] = np.int32(points.max(axis=0).ravel() + 0.5)
 
 # 创建平移矩阵以避免图像重叠部分被截断
 translation = [-x_min, -y_min]
 H_translation = np.array([[1, 0, translation[0]], [0, 1, translation[1]], [0, 0, 1]])
 
 # 执行拼接
 result = cv2.warpPerspective(left_img, H_translation.dot(M), (x_max - x_min, y_max - y_min))
 result[translation[1]:translation[1]+right_img.shape[0], translation[0]:translation[0]+right_img.shape[1]] = right_img
 
 # 显示结果
 plt.figure(figsize=(20, 10))
 plt.subplot(131), plt.imshow(cv2.cvtColor(left_img, cv2.COLOR_BGR2RGB)), plt.title('左侧图像')
 plt.axis('off')
 plt.subplot(132), plt.imshow(cv2.cvtColor(right_img, cv2.COLOR_BGR2RGB)), plt.title('右侧图像')
 plt.axis('off')
 plt.subplot(133), plt.imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB)), plt.title('拼接结果')
 plt.axis('off')
 plt.tight_layout()
 plt.show()
 else:
 print("匹配点不足，无法完成拼接")


def main():
 """主函数，运行所有示例"""
 print("=== 图像特征提取与描述符示例 ===")
 
 # 运行各个示例
 harris_corner_detection()
 shi_tomasi_corner_detection()
 sift_feature_extraction()
 orb_feature_extraction()
 feature_matching()
 image_stitching()
 
 print("所有示例运行完毕！")


if __name__ == "__main__":
 main()
