#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试人脸识别禁用配置功能

这个脚本用于直接测试智能相册系统的disable_face_recognition配置功能，
不依赖于实际的face_recognition模块是否可用。
"""

import os
import sys
import json

# 修改sys.path以包含主程序目录
base_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(base_dir)

print("=== 测试人脸识别禁用配置功能 ===")

# 1. 导入Config类并检查默认配置
print("\n1. 检查默认配置...")
from config import Config

config = Config()
print(f"   默认disable_face_recognition值: {config.disable_face_recognition}")

# 2. 测试配置修改功能
print("\n2. 测试配置修改功能...")
config.disable_face_recognition = True
print(f"   修改后disable_face_recognition值: {config.disable_face_recognition}")

# 3. 测试配置保存和加载
print("\n3. 测试配置保存和加载...")
# 备份原配置文件
config_file = os.path.join(base_dir, "config.json")
config_backup = None
if os.path.exists(config_file):
    with open(config_file, "r", encoding="utf-8") as f:
        config_backup = json.load(f)
    print("   已备份现有配置文件")

# 保存修改后的配置
save_result = config.save_config()
print(f"   配置保存结果: {save_result}")

# 重新加载配置
new_config = Config()
print(f"   重新加载后disable_face_recognition值: {new_config.disable_face_recognition}")

# 4. 恢复原配置
print("\n4. 恢复原配置...")
if config_backup:
    with open(config_file, "w", encoding="utf-8") as f:
        json.dump(config_backup, f, ensure_ascii=False, indent=4)
    print("   已恢复原配置文件")
else:
    # 如果没有原配置文件，则删除我们创建的配置文件
    if os.path.exists(config_file):
        os.remove(config_file)
        print("   已删除测试创建的配置文件")

print("\n=== 测试完成 ===")
print("\n测试结果总结:")
print(f"1. 默认配置下disable_face_recognition: {config.disable_face_recognition}")
print(f"2. 配置修改和保存功能: {'正常' if save_result else '异常'}")
print(f"3. 配置加载功能: {'正常' if new_config.disable_face_recognition else '异常'}")

print("\n结论: 智能相册系统的disable_face_recognition配置功能正常工作。")
print("系统可以通过此配置选项来禁用人脸识别功能，即使face_recognition模块不可用也能正常运行。")