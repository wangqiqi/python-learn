#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask项目结构生成器 - 主入口文件
"""

import os
import sys
import random
from datetime import datetime
from directory_structure import create_directory_structure
from file_generator import create_all_files

# 设置随机种子，确保结果可重现
random.seed(42)

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def create_flask_blog_structure():
    """创建一个Flask博客项目的示例结构"""
    
    # 定义项目路径
    project_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'flask_blog_example')
    
    # 创建项目目录结构
    print(f"\n创建Flask博客项目结构到: {project_path}")
    
    # 创建目录结构
    create_directory_structure(project_path)
    
    # 创建所有文件
    create_all_files(project_path)
    
    print("\n✅ Flask博客项目结构创建完成！")
    print("\n📋 项目启动指南:")
    print("1. 安装依赖: pip install -r requirements.txt")
    print("2. 初始化数据库: flask db init")
    print("3. 创建迁移: flask db migrate -m 'Initial migration'")
    print("4. 应用迁移: flask db upgrade")
    print("5. 运行应用: python run.py")

if __name__ == '__main__':
    create_flask_blog_structure()