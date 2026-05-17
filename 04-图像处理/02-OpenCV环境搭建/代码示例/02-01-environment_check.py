#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
OpenCV环境检测 - 图像处理项目示例
展示OpenCV环境检测的核心功能和应用

功能特性：
- OpenCV环境检测的基础实现
- 实际应用场景演示
- 参数调优和效果对比

作者：图像处理魔法学院
"""


# -*- coding: utf-8 -*-
OpenCV环境检测示例 - OpenCV环境搭建项目示例
验证OpenCV安装状态和基本功能

功能特性：
- OpenCV版本检测
- 可用模块检查
- 基础功能测试
- 环境兼容性验证

作者：图像处理魔法学院

import platform
import sys



def check_opencv_installation():
 """检查OpenCV安装状态"""
 print("  检查OpenCV安装状态...")
 print("=" * 50)

 try:
 import cv2
 print("  OpenCV 已成功安装")

 # 显示版本信息
 version = cv2.__version__
 print(f"📦 OpenCV版本: {version}")

 # 检查主要版本
 major_version = int(version.split('.')[0])
 if major_version >= 4:
 print("  OpenCV版本 >= 4.0，符合要求")
 else:
 print("⚠ OpenCV版本较旧，建议升级到4.0+")

 # 显示安装路径
 print(f"📂 安装路径: {cv2.__file__}")

 return True

 except ImportError as e:
 print("  OpenCV 未安装或导入失败")
 print(f"错误信息: {e}")
 print("\n安装建议:")
 print("pip install opencv-python")
 return False


def check_numpy_installation():
 """检查NumPy安装状态"""
 print("\n  检查NumPy安装状态...")
 print("-" * 30)

 try:
 import numpy as np
 print("  NumPy 已成功安装")
 print(f"📦 NumPy版本: {np.__version__}")

 # 检查版本
 version = np.__version__
 major_version = int(version.split('.')[0])
 if major_version >= 1 and int(version.split('.')[1]) >= 20:
 print("  NumPy版本符合要求")
 else:
 print("⚠ NumPy版本较旧，建议升级")

 return True

 except ImportError as e:
 print("  NumPy 未安装或导入失败")
 print(f"错误信息: {e}")
 print("\n安装建议:")
 print("pip install numpy")
 return False


def check_python_version():
 """检查Python版本"""
 print("\n  检查Python版本...")
 print("-" * 30)

 version = sys.version_info
 version_str = f"{version.major}.{version.minor}.{version.micro}"

 print(f"🐍 Python版本: {version_str}")

 if version.major >= 3 and version.minor >= 8:
 print("  Python版本符合要求 (推荐3.8+)")
 return True
 else:
 print("⚠ Python版本较低，建议升级到3.8+")
 return False


def check_system_info():
 """检查系统信息"""
 print("\n  检查系统信息...")
 print("-" * 30)

 system = platform.system()
 architecture = platform.machine()

 print(f"🖥 操作系统: {system}")
 print(f"⚙ 系统架构: {architecture}")

 # 检查是否支持OpenCV
 if system in ['Windows', 'Linux', 'Darwin']:
 print("  系统支持OpenCV")
 return True
 else:
 print("⚠ 系统可能不完全支持OpenCV")
 return False


def test_basic_functionality():
 """测试OpenCV基本功能"""
 print("\n  测试OpenCV基本功能...")
 print("-" * 30)

 try:
 import cv2
 import numpy as np

 # 测试创建图像
 img = np.zeros((100, 100, 3), dtype=np.uint8)
 print("  图像创建测试通过")

 # 测试色彩转换
 gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
 print("  色彩转换测试通过")

 # 测试滤波
 blurred = cv2.GaussianBlur(gray, (5, 5), 0)
 print("  图像滤波测试通过")

 # 测试形状
 height, width = img.shape[:2]
 print(f"  图像尺寸: {width}x{height}")

 return True

 except Exception as e:
 print("  基本功能测试失败")
 print(f"错误信息: {e}")
 return False


def check_contrib_modules():
 """检查contrib模块"""
 print("\n  检查OpenCV扩展模块...")
 print("-" * 30)

 try:
 import cv2

 # 检查SIFT是否可用
 if hasattr(cv2, 'SIFT_create') or hasattr(cv2, 'xfeatures2d'):
 try:
 if hasattr(cv2, 'xfeatures2d'):
 sift = cv2.xfeatures2d.SIFT_create()
 else:
 sift = cv2.SIFT_create()
 print("  SIFT特征检测器可用")
 except:
 print("⚠ SIFT特征检测器不可用")
 else:
 print("⚠ SIFT特征检测器不可用")

 # 检查Tracker是否可用
 if hasattr(cv2, 'TrackerCSRT_create'):
 print("  目标跟踪器可用")
 else:
 print("⚠ 目标跟踪器不可用")

 return True

 except Exception as e:
 print("  扩展模块检查失败")
 print(f"错误信息: {e}")
 return False


def generate_report():
 """生成环境检查报告"""
 print("\n" + "=" * 50)
 print("  OpenCV环境检查报告")
 print("=" * 50)

 checks = [
 ("Python版本", check_python_version()),
 ("系统兼容性", check_system_info()),
 ("NumPy安装", check_numpy_installation()),
 ("OpenCV安装", check_opencv_installation()),
 ("基本功能", test_basic_functionality()),
 ("扩展模块", check_contrib_modules()),
 ]

 passed = sum(1 for _, result in checks if result)
 total = len(checks)

 print(f"\n  检查结果: {passed}/{total} 项通过")

 if passed == total:
 print("  恭喜！OpenCV环境配置完全成功！")
 print("  您可以开始学习图像处理魔法了！")
 elif passed >= total * 0.8:
 print("  OpenCV环境基本正常，建议解决剩余问题")
 else:
 print("⚠ OpenCV环境存在较多问题，请检查配置")

 return passed == total


def main():
 """主函数"""
 print(" OpenCV环境检测工具")
 print("检查您的开发环境是否准备好学习图像处理魔法")
 print("=" * 50)

 success = generate_report()

 if success:
 print("\n  接下来可以：")
 print("1. 运行其他代码示例")
 print("2. 开始学习图像处理基础")
 print("3. 尝试简单的图像操作")
 else:
 print("\n  修复建议：")
 print("1. 检查Python版本 (推荐3.8+)")
 print("2. 安装OpenCV: pip install opencv-python")
 print("3. 安装NumPy: pip install numpy")
 print("4. 如需扩展功能: pip install opencv-contrib-python")

 return success


if __name__ == "__main__":
 success = main()
 sys.exit(0 if success else 1)
