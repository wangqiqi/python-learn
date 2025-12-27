#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
魔法主题标题：magic_tools.py - Python魔法学院的工具模块

学习目标：
- 了解Python中常用的工具函数编写方法
- 掌握文件和目录操作的基本技能
- 学习如何创建可复用的辅助函数

学徒注意事项：
- 重点关注函数的参数设计和错误处理
- 练习时注意文件路径的处理和权限问题
- 可尝试扩展此工具模块添加自己需要的功能
"""

import time
import os

def print_with_delay(text, delay=0.5):
    """添加延迟的打印函数，使输出更有节奏感"""
    print(text)
    time.sleep(delay)

def create_mock_file(filename, content):
    """创建模拟文件，用于演示模块和包"""
    try:
        # 确保目录存在
        dirname = os.path.dirname(filename)
        if dirname and not os.path.exists(dirname):
            os.makedirs(dirname)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"⚠️ 创建文件失败: {e}")
        return False

def remove_mock_file(filename):
    """移除模拟文件"""
    try:
        if os.path.exists(filename):
            os.remove(filename)
        return True
    except Exception as e:
        print(f"⚠️ 移除文件失败: {e}")
        return False

def create_mock_directory(dirname):
    """创建模拟目录，用于演示包结构"""
    try:
        if not os.path.exists(dirname):
            os.makedirs(dirname)
        return True
    except Exception as e:
        print(f"⚠️ 创建目录失败: {e}")
        return False

def run_magic_scroll(script_content):
    """模拟运行魔法卷轴内容"""
    local_vars = {}
    try:
        exec(script_content, {}, local_vars)
        return True, local_vars
    except Exception as e:
        print(f"❌ 魔法卷轴运行失败: {e}")
        return False, {}