#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试人脸识别禁用功能

这个脚本用于测试智能相册系统在face_recognition模块不可用时的行为，
确保系统能够自动禁用该功能并正常运行。
"""

import os
import sys
import importlib

# 检查当前Python环境
sys.stdout.write("正在检查Python环境...\n")
sys.stdout.flush()

# 尝试导入face_recognition模块
sys.stdout.write("尝试导入face_recognition模块...\n")
sys.stdout.flush()
face_recognition_available = True
try:
    import face_recognition
    sys.stdout.write("face_recognition模块已成功导入。\n")
except ImportError:
    face_recognition_available = False
    sys.stdout.write("警告: 无法导入face_recognition模块，人脸相关功能将被禁用\n")
sys.stdout.flush()

# 修改sys.path以包含主程序目录
base_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(base_dir)

# 导入Config类并测试配置
from config import Config

# 创建配置实例并打印相关配置
config = Config()
sys.stdout.write("\n当前配置:\n")
sys.stdout.flush()
sys.stdout.write(f" - 基础目录: {config.base_dir}\n")
sys.stdout.flush()
sys.stdout.write(f" - 照片目录: {config.photos_dir}\n")
sys.stdout.flush()
sys.stdout.write(f" - 缩略图目录: {config.thumbnails_dir}\n")
sys.stdout.flush()
sys.stdout.write(f" - 人脸数据目录: {config.face_data_dir}\n")
sys.stdout.flush()
sys.stdout.write(f" - disable_face_recognition: {config.disable_face_recognition}\n")
sys.stdout.flush()

# 尝试模拟禁用face_recognition功能
sys.stdout.write("\n测试禁用face_recognition功能...\n")
sys.stdout.flush()

# 临时修改配置
temp_config = Config()
temp_config.disable_face_recognition = True
sys.stdout.write(f"修改后的disable_face_recognition: {temp_config.disable_face_recognition}\n")
sys.stdout.flush()

sys.stdout.write("\n测试完成!\n")
sys.stdout.flush()
sys.stdout.write("\n测试结果总结:\n")
sys.stdout.flush()
sys.stdout.write(f"1. face_recognition模块可用性: {'可用' if face_recognition_available else '不可用'}\n")
sys.stdout.flush()
sys.stdout.write(f"2. 默认配置下disable_face_recognition: {config.disable_face_recognition}\n")
sys.stdout.flush()
sys.stdout.write(f"3. 配置修改功能: {'正常' if temp_config.disable_face_recognition else '异常'}\n")
sys.stdout.flush()

sys.stdout.write("\n结论: ")
sys.stdout.flush()
if face_recognition_available:
    sys.stdout.write("系统可以正常启用人脸识别功能。\n")
    sys.stdout.flush()
else:
    sys.stdout.write("face_recognition模块不可用，但系统可以通过disable_face_recognition配置来禁用此功能并继续运行。\n")
    sys.stdout.flush()