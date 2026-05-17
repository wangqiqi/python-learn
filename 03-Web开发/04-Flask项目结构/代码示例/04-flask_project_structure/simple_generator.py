# -*- coding: utf-8 -*-
"""
简易Flask项目结构生成器
"""

import os
import sys
import shutil

class SimpleFlaskGenerator:
    
    def __init__(self, project_name, project_path):
        self.project_name = project_name
        self.project_path = os.path.abspath(project_path)
        self.full_project_path = os.path.join(self.project_path, self.project_name)
    
    def create_directories(self):
        # 创建基本目录结构
        directories = [
            '',  # 项目根目录
            'flask_blog',
            'flask_blog/models',
            'flask_blog/blueprints',
            'flask_blog/forms',
            'flask_blog/templates',
            'flask_blog/static',
            'migrations'
        ]
        
        for dir_path in directories:
            full_dir = os.path.join(self.full_project_path, dir_path)
            if not os.path.exists(full_dir):
                os.makedirs(full_dir)
                print(f"创建目录: {full_dir}")
    
    def create_run_file(self):
        # 创建run.py文件
        run_content = """# -*- coding: utf-8 -*-
from flask_blog import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
"""
        
        file_path = os.path.join(self.full_project_path, 'run.py')
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(run_content)
        print(f"创建文件: {file_path}")
    
    def create_init_file(self):
        # 创建__init__.py文件
        init_content = """# -*- coding: utf-8 -*-
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_blog.config import Config

# 初始化扩展
 db = SQLAlchemy()
 migrate = Migrate()
 login_manager = LoginManager()
 login_manager.login_view = 'auth.login'

 def create_app(config_class=Config):
    # 创建Flask应用
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # 初始化扩展
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    # 注册蓝图
    from flask_blog.blueprints.main import main_bp
    from flask_blog.blueprints.auth import auth_bp
    from flask_blog.blueprints.blog import blog_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(blog_bp)
    
    return app
"""
        
        file_path = os.path.join(self.full_project_path, 'flask_blog', '__init__.py')
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(init_content)
        print(f"创建文件: {file_path}")
    
    def create_config_file(self):
        # 创建config.py文件
        config_content = """# -*- coding: utf-8 -*-
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'hard-to-guess-string'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(os.path.abspath(os.path.dirname(__file__)), '..', 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
"""
        
        file_path = os.path.join(self.full_project_path, 'flask_blog', 'config.py')
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(config_content)
        print(f"创建文件: {file_path}")
    
    def generate(self):
        print(f"开始生成Flask项目 '{self.project_name}'...")
        
        # 检查目录是否存在
        if os.path.exists(self.full_project_path):
            print(f"警告: 目录 '{self.full_project_path}' 已存在")
            response = input("是否覆盖现有目录？(y/n): ")
            if response.lower() != 'y':
                print("取消生成项目")
                return False
            
            # 删除现有目录
            try:
                shutil.rmtree(self.full_project_path)
                print(f"已删除现有目录: {self.full_project_path}")
            except Exception as e:
                print(f"删除目录时出错: {e}")
                return False
        
        try:
            # 创建目录结构
            self.create_directories()
            
            # 创建基本文件
            self.create_run_file()
            self.create_init_file()
            self.create_config_file()
            
            # 创建空的__init__.py文件
            for module in ['models', 'blueprints', 'forms']:
                init_path = os.path.join(self.full_project_path, 'flask_blog', module, '__init__.py')
                with open(init_path, 'w', encoding='utf-8') as f:
                    f.write("")
                print(f"创建文件: {init_path}")
            
            # 创建requirements.txt
            requirements = """Flask>=2.0
Flask-SQLAlchemy
Flask-Migrate
Flask-Login
"""
            req_path = os.path.join(self.full_project_path, 'requirements.txt')
            with open(req_path, 'w', encoding='utf-8') as f:
                f.write(requirements)
            print(f"创建文件: {req_path}")
            
            print(f"\nFlask项目 '{self.project_name}' 生成成功！")
            print(f"项目路径: {self.full_project_path}")
            return True
        except Exception as e:
            print(f"生成项目时出错: {e}")
            return False

def main():
    print("=== 简易Flask项目生成器 ===")
    
    # 获取项目名称
    project_name = input("请输入项目名称: ")
    if not project_name:
        print("错误: 项目名称不能为空")
        sys.exit(1)
    
    # 获取项目路径
    project_path = input("请输入项目路径 (默认为当前目录): ")
    if not project_path:
        project_path = os.getcwd()
    elif not os.path.exists(project_path):
        print(f"错误: 路径 '{project_path}' 不存在")
        sys.exit(1)
    
    # 创建生成器并生成项目
    generator = SimpleFlaskGenerator(project_name, project_path)
    generator.generate()

if __name__ == '__main__':
    main()