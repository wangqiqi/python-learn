#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask项目结构生成器
用于快速生成标准化的Flask项目结构
"""

import os
import sys
import shutil
from datetime import datetime
from content_templates import *

class FlaskProjectGenerator:
    """Flask项目结构生成器类"""
    
    def __init__(self, project_name, project_path):
        """初始化生成器"""
        self.project_name = project_name
        self.project_path = os.path.abspath(project_path)
        self.full_project_path = os.path.join(self.project_path, self.project_name)
        self.created_files = []
    
    def create_directory_structure(self):
        """创建项目目录结构"""
        # 定义目录结构
        directories = [
            '',  # 项目根目录
            'flask_blog',  # 主包
            'flask_blog/models',  # 数据模型
            'flask_blog/blueprints',  # 蓝图
            'flask_blog/forms',  # 表单
            'flask_blog/templates',  # 模板
            'flask_blog/templates/main',  # 主页面模板
            'flask_blog/templates/auth',  # 认证页面模板
            'flask_blog/templates/blog',  # 博客页面模板
            'flask_blog/templates/errors',  # 错误页面模板
            'flask_blog/static',  # 静态文件
            'flask_blog/static/css',  # CSS文件
            'flask_blog/static/js',  # JavaScript文件
            'flask_blog/static/img',  # 图片文件
            'migrations',  # 数据库迁移
        ]
        
        # 创建目录
        for directory in directories:
            full_path = os.path.join(self.full_project_path, directory)
            if not os.path.exists(full_path):
                os.makedirs(full_path)
                print(f"创建目录: {full_path}")
    
    def create_files(self):
        """创建项目文件"""
        # 定义文件结构和内容模板映射
        files = [
            # 项目根目录文件
            (f'{self.project_name}/run.py', get_run_script_content()),
            (f'{self.project_name}/requirements.txt', get_requirements_content()),
            (f'{self.project_name}/.gitignore', self._get_gitignore_content()),
            
            # 主包文件
            (f'{self.project_name}/flask_blog/__init__.py', get_app_init_content()),
            (f'{self.project_name}/flask_blog/config.py', get_config_content()),
            
            # 数据模型
            (f'{self.project_name}/flask_blog/models/__init__.py', ""),
            (f'{self.project_name}/flask_blog/models/user.py', get_user_model_content()),
            (f'{self.project_name}/flask_blog/models/post.py', get_post_model_content()),
            (f'{self.project_name}/flask_blog/models/comment.py', get_comment_model_content()),
            
            # 蓝图
            (f'{self.project_name}/flask_blog/blueprints/__init__.py', ""),
            (f'{self.project_name}/flask_blog/blueprints/main.py', get_main_blueprint_content()),
            (f'{self.project_name}/flask_blog/blueprints/auth.py', get_auth_blueprint_content()),
            (f'{self.project_name}/flask_blog/blueprints/blog.py', get_blog_blueprint_content()),
            
            # 表单
            (f'{self.project_name}/flask_blog/forms/__init__.py', ""),
            (f'{self.project_name}/flask_blog/forms/auth_forms.py', get_auth_forms_content()),
            (f'{self.project_name}/flask_blog/forms/blog_forms.py', get_blog_forms_content()),
            
            # 模板
            (f'{self.project_name}/flask_blog/templates/base.html', get_base_html_content()),
            (f'{self.project_name}/flask_blog/templates/main/home.html', get_home_html_content()),
            (f'{self.project_name}/flask_blog/templates/main/about.html', self._get_about_html_content()),
            (f'{self.project_name}/flask_blog/templates/main/contact.html', self._get_contact_html_content()),
            (f'{self.project_name}/flask_blog/templates/errors/404.html', self._get_404_html_content()),
            (f'{self.project_name}/flask_blog/templates/errors/500.html', self._get_500_html_content()),
            
            # 静态文件
            (f'{self.project_name}/flask_blog/static/css/style.css', get_css_styles_content()),
            (f'{self.project_name}/flask_blog/static/js/main.js', get_js_content()),
        ]
        
        # 创建文件
        for file_path, content in files:
            full_path = os.path.join(self.project_path, file_path)
            with open(full_path, 'w', encoding='utf-8') as f:
                f.write(content)
            self.created_files.append(full_path)
            print(f"创建文件: {full_path}")
    
    def create_test_data(self):
        """创建测试数据脚本"""
        test_data_script = f"""#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成测试数据的脚本
"""

import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask_blog import create_app, db
from flask_blog.models.user import User
from flask_blog.models.post import Post, Category, Tag
from flask_blog.models.comment import Comment
from datetime import datetime

# 创建应用实例
app = create_app()

with app.app_context():
    # 创建数据库表
    db.create_all()
    
    print("正在创建测试数据...")
    
    # 创建用户
    print("- 创建用户...")
    admin_user = User(username='admin', email='admin@example.com', is_admin=True)
    admin_user.password = 'admin123'
    
    user1 = User(username='user1', email='user1@example.com')
    user1.password = 'user123'
    
    db.session.add(admin_user)
    db.session.add(user1)
    db.session.commit()
    
    # 创建分类
    print("- 创建分类...")
    category1 = Category(name='技术教程', description='技术相关的教程文章')
    category2 = Category(name='数据分析', description='数据处理和分析相关文章')
    category3 = Category(name='性能优化', description='系统和应用性能优化相关文章')
    
    db.session.add_all([category1, category2, category3])
    db.session.commit()
    
    # 创建文章
    print("- 创建文章...")
    post1 = Post(
        title='Flask入门教程',
        content='''Flask是一个轻量级的Python Web框架，非常适合快速开发Web应用。在本教程中，我们将学习如何搭建一个简单的博客系统。\n\n## 什么是Flask\nFlask是一个使用Python编写的轻量级Web应用框架。其WSGI工具箱采用Werkzeug，模板引擎则使用Jinja2。Flask使用BSD授权。\n\n## 为什么选择Flask\n- 轻量级：Flask是一个微框架，它不依赖特定的工具或库\n- 灵活性：可以根据项目需求自由选择组件\n- 易于学习：入门门槛低，适合初学者\n- 社区活跃：有丰富的扩展和社区支持''',
        author=admin_user,
        category=category1,
        published=True
    )
    
    post2 = Post(
        title='Python数据可视化',
        content='''Python提供了丰富的数据可视化库，如Matplotlib、Seaborn和Plotly等，可以帮助我们更好地理解和展示数据。\n\n## 常用的数据可视化库\n- Matplotlib：最基础的Python可视化库\n- Seaborn：基于Matplotlib的高级可视化库\n- Plotly：交互式可视化库\n- Pandas：数据处理库，也提供简单的可视化功能''',
        author=user1,
        category=category2,
        published=True
    )
    
    post3 = Post(
        title='如何优化Flask应用性能',
        content='''在生产环境中，我们需要考虑Flask应用的性能优化。本文将介绍一些常见的优化技巧，如使用缓存、数据库索引和异步处理等。\n\n## 性能优化技巧\n- 使用缓存减少数据库查询\n- 为数据库添加适当的索引\n- 使用异步处理长时间运行的任务\n- 优化静态文件的加载''',
        author=admin_user,
        category=category3,
        published=True
    )
    
    db.session.add_all([post1, post2, post3])
    db.session.commit()
    
    # 添加标签
    print("- 添加标签...")
    tag1 = Tag(name='Flask')
    tag2 = Tag(name='Python')
    tag3 = Tag(name='Web开发')
    tag4 = Tag(name='数据可视化')
    tag5 = Tag(name='Matplotlib')
    tag6 = Tag(name='性能优化')
    
    post1.tags.extend([tag1, tag2, tag3])
    post2.tags.extend([tag2, tag4, tag5])
    post3.tags.extend([tag1, tag3, tag6])
    
    db.session.add_all([tag1, tag2, tag3, tag4, tag5, tag6])
    db.session.commit()
    
    # 添加评论
    print("- 添加评论...")
    comment1 = Comment(
        content='这篇教程非常有用，谢谢分享！',
        author=user1,
        post=post1,
        approved=True
    )
    
    comment2 = Comment(
        content='期待更多这样的教程！',
        author=admin_user,
        post=post1,
        approved=True
    )
    
    comment3 = Comment(
        content='数据可视化确实很重要，可以让数据更直观。',
        author=admin_user,
        post=post2,
        approved=True
    )
    
    db.session.add_all([comment1, comment2, comment3])
    db.session.commit()
    
    print("测试数据创建完成！")
    print("\n用户信息：")
    print(f"- 管理员账户: admin@example.com / admin123")
    print(f"- 普通用户账户: user1@example.com / user123")
"""
        full_path = os.path.join(self.full_project_path, 'create_test_data.py')
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(test_data_script)
        self.created_files.append(full_path)
        print(f"创建文件: {full_path}")
        
        # 设置脚本可执行权限
        if os.name != 'nt':  # 非Windows系统
            os.chmod(full_path, 0o755)
    
    def generate(self):
        """生成完整的项目结构"""
        print(f"开始生成Flask项目 '{self.project_name}'...")
        
        # 检查项目目录是否已存在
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
            self.create_directory_structure()
            
            # 创建文件
            self.create_files()
            
            # 创建测试数据脚本
            self.create_test_data()
            
            print(f"\nFlask项目 '{self.project_name}' 生成成功！")
            print(f"项目路径: {self.full_project_path}")
            print("\n下一步操作:")
            print(f"1. 进入项目目录: cd {self.full_project_path}")
            print("2. 安装依赖: pip install -r requirements.txt")
            print("3. 生成测试数据: python create_test_data.py")
            print("4. 运行项目: python run.py")
            
            return True
        except Exception as e:
            print(f"生成项目时出错: {e}")
            return False
    
    # 辅助方法：获取其他HTML模板内容
    def _get_about_html_content(self):
        """获取关于页面HTML内容"""
        return f"""{% extends "base.html" %}

{% block title %}关于我们 - Flask博客系统{% endblock %}

{% block content %}
    <div class="card">
        <h1>关于我们</h1>
        <p>欢迎访问Flask博客系统！这是一个使用Flask框架开发的博客平台。</p>
        <p>我们的系统提供以下功能：</p>
        <ul>
            <li>用户注册、登录和个人资料管理</li>
            <li>文章发布、编辑和删除</li>
            <li>文章分类和标签管理</li>
            <li>评论功能</li>
            <li>响应式设计，适配各种设备</li>
        </ul>
        <p>感谢您使用我们的系统！如果您有任何问题或建议，请随时联系我们。</p>
    </div>
{% endblock %}
"""
    
    def _get_contact_html_content(self):
        """获取联系页面HTML内容"""
        return f"""{% extends "base.html" %}

{% block title %}联系我们 - Flask博客系统{% endblock %}

{% block content %}
    <div class="card">
        <h1>联系我们</h1>
        <p>如果您有任何问题、建议或反馈，请通过以下方式联系我们：</p>
        <ul>
            <li>电子邮件：admin@example.com</li>
            <li>GitHub：<a href="https://github.com" target="_blank">https://github.com</a></li>
        </ul>
        <form method="POST">
            {{ form.hidden_tag() }}
            <div class="form-group">
                {{ form.name.label }}<br>
                {{ form.name(class="form-control") }}
            </div>
            <div class="form-group">
                {{ form.email.label }}<br>
                {{ form.email(class="form-control") }}
            </div>
            <div class="form-group">
                {{ form.subject.label }}<br>
                {{ form.subject(class="form-control") }}
            </div>
            <div class="form-group">
                {{ form.message.label }}<br>
                {{ form.message(class="form-control", rows=5) }}
            </div>
            <div class="form-group">
                {{ form.submit(class="btn btn-primary") }}
            </div>
        </form>
    </div>
{% endblock %}
"""
    
    def _get_404_html_content(self):
        """获取404页面HTML内容"""
        return f"""{% extends "base.html" %}

{% block title %}页面未找到 - 404{% endblock %}

{% block content %}
    <div class="card">
        <h1>404 - 页面未找到</h1>
        <p>抱歉，您请求的页面不存在或已被移除。</p>
        <a href="{{ url_for('main.home') }}" class="btn btn-primary">返回首页</a>
    </div>
{% endblock %}
"""
    
    def _get_500_html_content(self):
        """获取500页面HTML内容"""
        return f"""{% extends "base.html" %}

{% block title %}服务器错误 - 500{% endblock %}

{% block content %}
    <div class="card">
        <h1>500 - 服务器错误</h1>
        <p>抱歉，服务器发生了内部错误。请稍后再试。</p>
        <a href="{{ url_for('main.home') }}" class="btn btn-primary">返回首页</a>
    </div>
{% endblock %}
"""
    
    def _get_gitignore_content(self):
        """获取.gitignore文件内容"""
        return """# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so

# Distribution / packaging
dist/
build/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# PyInstaller
*.spec

# Installer logs
pip-log.txt
pip-delete-this-directory.txt

# Unit test / coverage reports
htmlcov/
.tox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
.hypothesis/

# Translations
*.mo
*.pot

# Django stuff:
*.log
local_settings.py

# Flask stuff:
instance/
.webassets-cache

# Scrapy stuff:
.scrapy

# Sphinx documentation
docs/_build/

# PyBuilder
Pipfile.lock
build/
dist/

# Jupyter Notebook
.ipynb_checkpoints

# virtualenv
venv/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS generated files
Thumbs.db
.DS_Store

# Database
*.db
*.sqlite3

# Secrets
.env
"""

def main():
    """主函数"""
    print("=== Flask项目结构生成器 ===")
    
    # 获取项目名称和路径
    project_name = input("请输入项目名称: ")
    if not project_name:
        print("错误: 项目名称不能为空")
        sys.exit(1)
    
    project_path = input("请输入项目路径 (默认为当前目录): ")
    if not project_path:
        project_path = os.getcwd()
    elif not os.path.exists(project_path):
        print(f"错误: 路径 '{project_path}' 不存在")
        sys.exit(1)
    
    # 创建生成器并生成项目
    generator = FlaskProjectGenerator(project_name, project_path)
    generator.generate()

if __name__ == '__main__':
    main()