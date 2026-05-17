#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask博客系统配置文件
"""

import os
from datetime import timedelta

# 基础配置类
# 包含所有环境共享的配置
# 其他环境配置类继承此类并覆盖特定配置
class Config:
    """基础配置类"""
    # 密钥配置
    # 用于会话加密和CSRF保护
    # 在生产环境中应该使用安全的随机值并通过环境变量设置
    # 生成安全密钥的方法：import secrets; secrets.token_hex(16)
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'a-hard-to-guess-string-for-development-only'
    
    # 数据库配置
    # SQLAlchemy连接字符串
    # 默认使用SQLite数据库，便于开发和测试
    # SQLite数据库文件路径：项目根目录下的site.db
    # 在生产环境中可以配置为MySQL或PostgreSQL等
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///' + os.path.join(os.path.abspath(os.path.dirname(__file__)), 'site.db')
    
    # SQLAlchemy配置
    # 是否追踪修改，False可以减少内存使用
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # 邮件服务器配置
    # 用于发送重置密码邮件等
    # 这里使用Gmail作为例子，实际使用时应配置为自己的邮件服务器
    # 邮件服务器地址
    MAIL_SERVER = 'smtp.googlemail.com'
    # 邮件服务器端口
    MAIL_PORT = 587
    # 是否启用TLS加密
    MAIL_USE_TLS = True
    # 邮件服务器用户名
    MAIL_USERNAME = os.environ.get('EMAIL_USER')
    # 邮件服务器密码或应用专用密码
    MAIL_PASSWORD = os.environ.get('EMAIL_PASS')
    
    # 会话配置
    # 会话 cookie 的过期时间
    PERMANENT_SESSION_LIFETIME = timedelta(days=1)
    
    # 缓存配置
    # 是否启用缓存
    CACHE_TYPE = 'simple'  # 使用简单内存缓存
    CACHE_DEFAULT_TIMEOUT = 300  # 缓存默认过期时间（秒）

# 开发环境配置
# 开发环境通常启用调试模式
# 使用本地数据库
# 配置适合开发的日志级别
class DevelopmentConfig(Config):
    """开发环境配置"""
    # 调试模式
    # 启用后，当代码修改时服务器会自动重启
    # 显示详细的错误页面，便于调试
    DEBUG = True
    
    # SQLAlchemy配置
    # 启用查询记录，可以看到执行的SQL语句
    SQLALCHEMY_ECHO = True

# 测试环境配置
# 测试环境使用独立的测试数据库
# 禁用调试模式以获得更真实的环境
class TestingConfig(Config):
    """测试环境配置"""
    # 测试模式
    TESTING = True
    
    # 测试数据库
    # 使用内存中的SQLite数据库，测试结束后自动销毁
    SQLALCHEMY_DATABASE_URI = 'sqlite://'
    
    # 禁用CSRF保护，便于测试表单提交
    WTF_CSRF_ENABLED = False

# 生产环境配置
# 生产环境禁用调试模式，使用更安全的设置
# 从环境变量加载敏感配置
class ProductionConfig(Config):
    """生产环境配置"""
    # 禁用调试模式
    DEBUG = False
    
    # 生产环境日志级别
    LOG_LEVEL = 'WARNING'

# 配置映射字典
# 用于根据环境变量选择对应的配置类
# 默认使用开发环境配置
config_by_name = {
    'dev': DevelopmentConfig,
    'testing': TestingConfig,
    'prod': ProductionConfig
}