#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask博客系统主应用模块
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail
from flask_blog.config import Config

# 初始化扩展
# 数据库扩展
# SQLAlchemy提供了ORM功能，可以通过Python类来操作数据库
# 它将自动处理表的创建、修改和数据的增删改查
# 支持多种数据库后端，如SQLite、MySQL、PostgreSQL等
# 提供了丰富的查询API和事务管理
# 具体用法：https://flask-sqlalchemy.palletsprojects.com/
db = SQLAlchemy()

# 密码加密扩展
# Bcrypt提供了密码的哈希和验证功能
# 它会自动处理盐值(salt)，使密码更安全
# 支持配置工作因子(work factor)，影响哈希计算的复杂度
# 具体用法：https://flask-bcrypt.readthedocs.io/
bcrypt = Bcrypt()

# 用户登录管理扩展
# LoginManager管理用户会话，提供登录、登出和记住用户功能
# 支持登录保护装饰器(@login_required)
# 提供用户加载回调机制
# 支持自定义登录视图和消息
# 具体用法：https://flask-login.readthedocs.io/
login_manager = LoginManager()
# 设置登录视图，未登录用户访问需要登录的页面时会重定向到这里
login_manager.login_view = 'auth.login'
# 设置登录消息的分类，用于前端显示
login_manager.login_message_category = 'info'

# 邮件发送扩展
# Mail提供了发送电子邮件的功能
# 支持HTML邮件、附件等
# 可以通过配置使用不同的邮件服务器
# 具体用法：https://pythonhosted.org/Flask-Mail/
mail = Mail()

# 应用工厂函数
# 使用工厂模式创建Flask应用实例
# 支持不同的配置环境（开发、测试、生产）
# 方便进行测试和部署
# 解决了循环导入问题
# 参考：https://flask.palletsprojects.com/en/2.0.x/patterns/appfactories/
def create_app(config_class=Config):
    """\创建Flask应用实例的工厂函数"""
    # 创建Flask应用实例
    app = Flask(__name__)
    
    # 加载配置
    # 从配置类中加载配置
    # 配置包括数据库连接、密钥、邮件设置等
    app.config.from_object(config_class)
    
    # 初始化扩展
    # 将扩展与应用实例绑定
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)
    
    # 导入并注册蓝图
    # 蓝图用于组织路由和视图函数
    # 每个蓝图对应一个功能模块
    # 导入语句放在这里可以避免循环导入
    # 主模块蓝图
    from flask_blog.main.routes import main
    app.register_blueprint(main)
    
    # 认证模块蓝图
    from flask_blog.auth.routes import auth
    app.register_blueprint(auth)
    
    # 博客模块蓝图
    from flask_blog.blog.routes import blog
    app.register_blueprint(blog)
    
    # 返回配置好的应用实例
    return app