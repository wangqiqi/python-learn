#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask项目结构生成器 - 目录结构模块
"""

import os

def create_file(path, filename, content):
    """创建文件并写入内容"""
    file_path = os.path.join(path, filename)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"  创建文件: {file_path}")

def create_directory_structure(project_path):
    """创建Flask项目的目录结构"""
    # 创建项目根目录
    os.makedirs(project_path, exist_ok=True)
    
    # 创建主应用包目录
    app_package = os.path.join(project_path, 'flask_blog')
    os.makedirs(app_package, exist_ok=True)
    
    # 创建各功能目录
    directories = [
        os.path.join(app_package, 'models'),
        os.path.join(app_package, 'blueprints'),
        os.path.join(app_package, 'forms'),
        os.path.join(app_package, 'templates'),
        os.path.join(app_package, 'templates', 'auth'),
        os.path.join(app_package, 'templates', 'blog'),
        os.path.join(app_package, 'static'),
        os.path.join(app_package, 'static', 'css'),
        os.path.join(app_package, 'static', 'js'),
        os.path.join(app_package, 'static', 'images'),
        os.path.join(app_package, 'utils'),
        os.path.join(project_path, 'migrations'),
        os.path.join(project_path, 'tests'),
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"  创建目录: {directory}")