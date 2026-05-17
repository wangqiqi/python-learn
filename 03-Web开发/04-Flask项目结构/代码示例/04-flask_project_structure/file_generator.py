#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask项目结构生成器 - 文件生成模块
"""

import os
import sys
from datetime import datetime
from directory_structure import create_file
from content_templates import (
    get_app_init_content,
    get_config_content,
    get_user_model_content,
    get_post_model_content,
    get_comment_model_content,
    get_main_blueprint_content,
    get_auth_blueprint_content,
    get_blog_blueprint_content,
    get_auth_forms_content,
    get_blog_forms_content,
    get_css_styles_content,
    get_js_content,
    get_base_html_content,
    get_home_html_content,
    get_run_script_content,
    get_requirements_content,
    EXAMPLE_USERS,
    EXAMPLE_POSTS
)

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def create_app_init_files(project_path):
    """创建Flask应用初始化文件"""
    app_package = os.path.join(project_path, 'flask_blog')
    
    # 创建__init__.py文件
    init_content = get_app_init_content()
    create_file(app_package, '__init__.py', init_content)
    
    # 创建配置文件
    config_content = get_config_content()
    create_file(app_package, 'config.py', config_content)
    
    # 创建空的__init__.py文件在各个子目录中
    sub_dirs = ['models', 'blueprints', 'forms', 'templates', 'static', 'utils']
    for sub_dir in sub_dirs:
        sub_dir_path = os.path.join(app_package, sub_dir)
        create_file(sub_dir_path, '__init__.py', '')
    
    # 创建templates/auth和templates/blog子目录的__init__.py文件
    create_file(os.path.join(app_package, 'templates', 'auth'), '__init__.py', '')
    create_file(os.path.join(app_package, 'templates', 'blog'), '__init__.py', '')

    # 创建static子目录的__init__.py文件
    static_sub_dirs = ['css', 'js', 'images']
    for sub_dir in static_sub_dirs:
        sub_dir_path = os.path.join(app_package, 'static', sub_dir)
        create_file(sub_dir_path, '__init__.py', '')

def create_model_files(project_path):
    """创建数据模型文件"""
    models_dir = os.path.join(project_path, 'flask_blog', 'models')
    
    # 创建用户模型文件
    user_content = get_user_model_content()
    create_file(models_dir, 'user.py', user_content)
    
    # 创建文章模型文件
    post_content = get_post_model_content()
    create_file(models_dir, 'post.py', post_content)
    
    # 创建评论模型文件
    comment_content = get_comment_model_content()
    create_file(models_dir, 'comment.py', comment_content)

def create_blueprint_files(project_path):
    """创建蓝图文件"""
    blueprints_dir = os.path.join(project_path, 'flask_blog', 'blueprints')
    
    # 创建主蓝图文件
    main_content = get_main_blueprint_content()
    create_file(blueprints_dir, 'main.py', main_content)
    
    # 创建认证蓝图文件
    auth_content = get_auth_blueprint_content()
    create_file(blueprints_dir, 'auth.py', auth_content)
    
    # 创建博客蓝图文件
    blog_content = get_blog_blueprint_content()
    create_file(blueprints_dir, 'blog.py', blog_content)

def create_form_files(project_path):
    """创建表单文件"""
    forms_dir = os.path.join(project_path, 'flask_blog', 'forms')
    
    # 创建认证表单文件
    auth_forms_content = get_auth_forms_content()
    create_file(forms_dir, 'auth_forms.py', auth_forms_content)
    
    # 创建博客表单文件
    blog_forms_content = get_blog_forms_content()
    create_file(forms_dir, 'blog_forms.py', blog_forms_content)

def create_static_files(project_path):
    """创建静态文件"""
    static_dir = os.path.join(project_path, 'flask_blog', 'static')
    
    # 创建CSS文件
    css_content = get_css_styles_content()
    create_file(os.path.join(static_dir, 'css'), 'style.css', css_content)
    
    # 创建JavaScript文件
    js_content = get_js_content()
    create_file(os.path.join(static_dir, 'js'), 'main.js', js_content)

def create_template_files(project_path):
    """创建模板文件"""
    templates_dir = os.path.join(project_path, 'flask_blog', 'templates')
    
    # 创建基础模板
    base_content = get_base_html_content()
    create_file(templates_dir, 'base.html', base_content)
    
    # 创建主页模板
    home_content = get_home_html_content()
    create_file(os.path.join(templates_dir, 'main'), 'home.html', home_content)
    
    # 创建其他必要的HTML模板文件
    # 1. 创建about.html
    about_content = """{% extends "base.html" %}

{% block title %}关于我们 - Flask博客系统{% endblock %}

{% block content %}
    <div class="card">
        <h1>关于我们</h1>
        <p>欢迎访问Flask博客系统！这是一个基于Flask框架开发的简单博客平台。</p>
        <p>我们的目标是提供一个易于使用、功能完善的博客系统，帮助用户分享知识和想法。</p>
    </div>
{% endblock %}
"""
    create_file(os.path.join(templates_dir, 'main'), 'about.html', about_content)
    
    # 2. 创建contact.html
    contact_content = """{% extends "base.html" %}

{% block title %}联系我们 - Flask博客系统{% endblock %}

{% block content %}
    <div class="card">
        <h1>联系我们</h1>
        <p>如有任何问题或建议，请随时联系我们。</p>
        <p>邮箱: contact@flaskblog.com</p>
    </div>
{% endblock %}
"""
    create_file(os.path.join(templates_dir, 'main'), 'contact.html', contact_content)
    
    # 3. 创建登录和注册模板
    login_content = """{% extends "base.html" %}

{% block title %}登录 - Flask博客系统{% endblock %}

{% block content %}
    <div class="card">
        <h1>用户登录</h1>
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <div class="form-group">
                {{ form.email.label }}<br>
                {{ form.email(class="form-control") }}
                {% for error in form.email.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.password.label }}<br>
                {{ form.password(class="form-control") }}
                {% for error in form.password.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.remember }}
                {{ form.remember.label }}
            </div>
            <div class="form-group">
                {{ form.submit(class="btn btn-primary") }}
            </div>
        </form>
        <p>还没有账号？<a href="{{ url_for('auth.register') }}">立即注册</a></p>
    </div>
{% endblock %}
"""
    create_file(os.path.join(templates_dir, 'auth'), 'login.html', login_content)
    
    register_content = """{% extends "base.html" %}

{% block title %}注册 - Flask博客系统{% endblock %}

{% block content %}
    <div class="card">
        <h1>用户注册</h1>
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <div class="form-group">
                {{ form.username.label }}<br>
                {{ form.username(class="form-control") }}
                {% for error in form.username.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.email.label }}<br>
                {{ form.email(class="form-control") }}
                {% for error in form.email.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.password.label }}<br>
                {{ form.password(class="form-control") }}
                {% for error in form.password.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.confirm_password.label }}<br>
                {{ form.confirm_password(class="form-control") }}
                {% for error in form.confirm_password.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.submit(class="btn btn-primary") }}
            </div>
        </form>
        <p>已有账号？<a href="{{ url_for('auth.login') }}">立即登录</a></p>
    </div>
{% endblock %}
"""
    create_file(os.path.join(templates_dir, 'auth'), 'register.html', register_content)
    
    # 4. 创建个人资料模板
    profile_content = """{% extends "base.html" %}

{% block title %}个人资料 - Flask博客系统{% endblock %}

{% block content %}
    <div class="card">
        <h1>个人资料</h1>
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <div class="form-group">
                {{ form.username.label }}<br>
                {{ form.username(class="form-control") }}
                {% for error in form.username.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.email.label }}<br>
                {{ form.email(class="form-control") }}
                {% for error in form.email.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.submit(class="btn btn-primary") }}
            </div>
        </form>
    </div>
{% endblock %}
"""
    create_file(os.path.join(templates_dir, 'auth'), 'profile.html', profile_content)
    
    # 5. 创建文章列表和详情模板
    posts_content = """{% extends "base.html" %}

{% block title %}{{ title }} - Flask博客系统{% endblock %}

{% block content %}
    <div class="card">
        <h1>{{ title }}</h1>
        {% if posts %}
            {% for post in posts %}
                <div class="post">
                    <h2 class="post-title"><a href="{{ url_for('blog.post_detail', post_id=post.id) }}">{{ post.title }}</a></h2>
                    <div class="post-meta">
                        <span>作者: {{ post.author.username }}</span>
                        <span>·</span>
                        <span>发布时间: {{ post.created_at.strftime('%Y-%m-%d %H:%M') }}</span>
                        <span>·</span>
                        <span><a href="{{ url_for('blog.category_posts', category_id=post.category.id) }}">{{ post.category.name }}</a></span>
                    </div>
                    <div class="post-content">
                        {{ post.content[:200] | safe }}{% if post.content|length > 200 %}...{% endif %}
                    </div>
                    <div class="post-tags">
                        {% for tag in post.tags %}
                            <a href="{{ url_for('blog.tag_posts', tag_id=tag.id) }}" class="tag">{{ tag.name }}</a>
                        {% endfor %}
                    </div>
                </div>
            {% endfor %}
            
            <!-- 分页 -->
            {% if pagination %}
                <div class="pagination">
                    {% for page_num in pagination.iter_pages(left_edge=1, right_edge=1, left_current=1, right_current=2) %}
                        {% if page_num %}
                            {% if pagination.page == page_num %}
                                <a href="{{ url_for('blog.posts', page=page_num) }}" class="btn btn-primary">
                                    {{ page_num }}
                                </a>
                            {% else %}
                                <a href="{{ url_for('blog.posts', page=page_num) }}" class="btn btn-outline-primary">
                                    {{ page_num }}
                                </a>
                            {% endif %}
                        {% else %}
                            ...
                        {% endif %}
                    {% endfor %}
                </div>
            {% endif %}
        {% else %}
            <p>暂无文章</p>
        {% endif %}
    </div>
{% endblock %}
"""
    create_file(os.path.join(templates_dir, 'blog'), 'posts.html', posts_content)
    
    post_detail_content = """{% extends "base.html" %}

{% block title %}{{ post.title }} - Flask博客系统{% endblock %}

{% block content %}
    <div class="card">
        <h1>{{ post.title }}</h1>
        <div class="post-meta">
            <span>作者: {{ post.author.username }}</span>
            <span>·</span>
            <span>发布时间: {{ post.created_at.strftime('%Y-%m-%d %H:%M') }}</span>
            <span>·</span>
            <span>更新时间: {{ post.updated_at.strftime('%Y-%m-%d %H:%M') }}</span>
        </div>
        <div class="post-category">
            <a href="{{ url_for('blog.category_posts', category_id=post.category.id) }}" class="category">{{ post.category.name }}</a>
        </div>
        <div class="post-tags">
            {% for tag in post.tags %}
                <a href="{{ url_for('blog.tag_posts', tag_id=tag.id) }}" class="tag">{{ tag.name }}</a>
            {% endfor %}
        </div>
        <div class="post-content">
            {{ post.content | safe }}
        </div>
        
        <!-- 文章操作 -->
        {% if current_user == post.author %}
            <div class="post-actions">
                <a href="{{ url_for('blog.edit_post', post_id=post.id) }}" class="btn btn-primary">编辑</a>
                <form action="{{ url_for('blog.delete_post', post_id=post.id) }}" method="POST" style="display: inline;">
                    <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                    <button type="submit" class="btn btn-danger" onclick="return confirm('确定要删除这篇文章吗？')">删除</button>
                </form>
            </div>
        {% endif %}
    </div>
    
    <!-- 评论区 -->
    <div class="card">
        <h2>评论 ({{ comments|length }})</h2>
        
        <!-- 添加评论 -->
        {% if current_user.is_authenticated %}
            <form method="POST" action="{{ url_for('blog.add_comment', post_id=post.id) }}">
                {{ form.hidden_tag() }}
                <div class="form-group">
                    {{ form.content.label }}<br>
                    {{ form.content(class="form-control", rows=4) }}
                </div>
                <div class="form-group">
                    {{ form.submit(class="btn btn-primary") }}
                </div>
            </form>
        {% else %}
            <p>请先<a href="{{ url_for('auth.login') }}">登录</a>后评论</p>
        {% endif %}
        
        <!-- 评论列表 -->
        {% if comments %}
            {% for comment in comments %}
                <div class="comment">
                    <div class="comment-meta">
                        <span>评论者: {{ comment.author.username }}</span>
                        <span>·</span>
                        <span>评论时间: {{ comment.created_at.strftime('%Y-%m-%d %H:%M') }}</span>
                    </div>
                    <div class="comment-content">
                        {{ comment.content }}
                    </div>
                </div>
            {% endfor %}
        {% else %}
            <p>暂无评论</p>
        {% endif %}
    </div>
{% endblock %}
"""
    create_file(os.path.join(templates_dir, 'blog'), 'post_detail.html', post_detail_content)
    
    # 6. 创建文章编辑模板
    edit_post_content = """{% extends "base.html" %}

{% block title %}{{ title }} - Flask博客系统{% endblock %}

{% block content %}
    <div class="card">
        <h1>{{ legend }}</h1>
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <div class="form-group">
                {{ form.title.label }}<br>
                {{ form.title(class="form-control") }}
                {% for error in form.title.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.content.label }}<br>
                {{ form.content(class="form-control", rows=10) }}
                {% for error in form.content.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.category.label }}<br>
                {{ form.category(class="form-control") }}
                {% for error in form.category.errors %}
                    <span style="color: red;">{{ error }}</span><br>
                {% endfor %}
            </div>
            <div class="form-group">
                {{ form.tags.label }}<br>
                {{ form.tags(class="form-control") }}
                <small class="form-text text-muted">多个标签用逗号分隔</small>
            </div>
            <div class="form-group">
                {{ form.publish }}
                {{ form.publish.label }}
            </div>
            <div class="form-group">
                {{ form.submit(class="btn btn-primary") }}
            </div>
        </form>
    </div>
{% endblock %}
"""
    create_file(os.path.join(templates_dir, 'blog'), 'edit_post.html', edit_post_content)
    
    # 7. 创建错误页面模板
    error_dir = os.path.join(templates_dir, 'errors')
    os.makedirs(error_dir, exist_ok=True)
    create_file(error_dir, '__init__.py', '')
    
    error_404_content = """{% extends "base.html" %}

{% block title %}页面未找到 - 404{% endblock %}

{% block content %}
    <div class="card">
        <h1>404 - 页面未找到</h1>
        <p>抱歉，您访问的页面不存在或已被移除。</p>
        <a href="{{ url_for('main.home') }}" class="btn btn-primary">返回首页</a>
    </div>
{% endblock %}
"""
    create_file(error_dir, '404.html', error_404_content)
    
    error_500_content = """{% extends "base.html" %}

{% block title %}服务器错误 - 500{% endblock %}

{% block content %}
    <div class="card">
        <h1>500 - 服务器错误</h1>
        <p>抱歉，服务器出现了错误。请稍后再试。</p>
        <a href="{{ url_for('main.home') }}" class="btn btn-primary">返回首页</a>
    </div>
{% endblock %}
"""
    create_file(error_dir, '500.html', error_500_content)

def create_project_root_files(project_path):
    """创建项目根目录下的文件"""
    # 创建运行脚本
    run_script_content = get_run_script_content()
    create_file(project_path, 'run.py', run_script_content)
    
    # 创建requirements.txt
    requirements_content = get_requirements_content()
    create_file(project_path, 'requirements.txt', requirements_content)
    
    # 创建.gitignore文件
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class

# Virtual environments
venv/
.env
.env.local
.env.development.local
.env.test.local
.env.production.local

# IDEs and editors
.vscode/
.idea/
*.swp
*.swo
*\~

# OS generated files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# Logs
logs/
*.log

# Runtime data
pids
*.pid
*.seed
*.pid.lock

# Coverage directory
coverage/

# Dependency directories
node_modules/

# Database
*.sqlite
*.db

# Backup files
*.bak
*.backup
"""
    create_file(project_path, '.gitignore', gitignore_content)

def create_all_files(project_path):
    """创建所有项目文件"""
    print(f"\n创建Flask博客项目文件...")
    
    # 创建应用初始化文件
    print("\n1. 创建应用初始化文件...")
    create_app_init_files(project_path)
    
    # 创建数据模型文件
    print("\n2. 创建数据模型文件...")
    create_model_files(project_path)
    
    # 创建蓝图文件
    print("\n3. 创建蓝图文件...")
    create_blueprint_files(project_path)
    
    # 创建表单文件
    print("\n4. 创建表单文件...")
    create_form_files(project_path)
    
    # 创建静态文件
    print("\n5. 创建静态文件...")
    create_static_files(project_path)
    
    # 创建模板文件
    print("\n6. 创建模板文件...")
    create_template_files(project_path)
    
    # 创建项目根目录文件
    print("\n7. 创建项目根目录文件...")
    create_project_root_files(project_path)
    
    print("\n✅ 所有文件创建完成！")