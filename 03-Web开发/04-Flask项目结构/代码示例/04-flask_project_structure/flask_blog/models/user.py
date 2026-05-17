#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
用户模型模块
"""

from datetime import datetime
import jwt
from flask import current_app
from flask_blog import db, login_manager
from flask_login import UserMixin

# 登录管理器的用户加载器回调函数
# 用于根据用户ID加载用户对象
# 这是Flask-Login扩展的要求
@login_manager.user_loader
def load_user(user_id):
    """根据用户ID加载用户对象"""
    return User.query.get(int(user_id))

# 用户模型类
# 继承自db.Model和UserMixin
# db.Model是SQLAlchemy的模型基类
# UserMixin提供了用户认证所需的基本方法（如is_authenticated, is_active等）
class User(db.Model, UserMixin):
    """用户模型类，用于表示系统中的用户"""
    # 表名（可选，如果不指定，SQLAlchemy会自动生成）
    __tablename__ = 'users'
    
    # 主键字段，自动递增
    id = db.Column(db.Integer, primary_key=True)
    
    # 用户名，唯一且不为空
    # index=True会在该字段上创建索引，提高查询效率
    username = db.Column(db.String(20), unique=True, nullable=False, index=True)
    
    # 邮箱，唯一且不为空
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    
    # 个人资料图片路径
    # 默认使用default.jpg作为占位图
    image_file = db.Column(db.String(20), nullable=False, default='default.jpg')
    
    # 密码哈希值
    # 存储的是通过bcrypt加密后的密码
    # nullable=False确保用户必须设置密码
    password = db.Column(db.String(60), nullable=False)
    
    # 创建时间
    # default参数设置默认值，使用datetime.utcnow函数
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # 布尔字段，表示用户是否是管理员
    is_admin = db.Column(db.Boolean, default=False)
    
    # 关系字段，用于建立与Post模型的一对多关系
    # backref参数为Post模型添加一个author属性，指向对应的User对象
    # lazy=True表示关系数据会在访问时才加载（懒加载）
    posts = db.relationship('Post', backref='author', lazy=True)
    
    # 关系字段，用于建立与Comment模型的一对多关系
    comments = db.relationship('Comment', backref='author', lazy=True)
    
    def __repr__(self):
        """返回用户对象的字符串表示"""
        return f"User('{self.username}', '{self.email}', '{self.image_file}')"
    
    def get_reset_token(self, expires_sec=1800):
        """生成密码重置令牌
        
        Args:
            expires_sec: 令牌过期时间（秒），默认为1800秒（30分钟）
        
        Returns:
            str: 生成的JWT令牌
        """
        # 创建payload，包含用户ID和过期时间
        payload = {
            'user_id': self.id,
            'exp': datetime.utcnow() + timedelta(seconds=expires_sec)
        }
        
        # 使用应用的密钥签名JWT令牌
        # algorithm指定使用的加密算法
        token = jwt.encode(payload, current_app.config['SECRET_KEY'], algorithm='HS256')
        
        # 返回令牌字符串
        return token
    
    @staticmethod
    def verify_reset_token(token):
        """验证密码重置令牌并返回对应的用户对象
        
        Args:
            token: 要验证的JWT令牌
        
        Returns:
            User: 如果令牌有效，返回对应的用户对象；否则返回None
        """
        try:
            # 解码令牌
            # 如果令牌已过期或签名无效，会抛出异常
            payload = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=['HS256'])
            
            # 从payload中获取用户ID
            user_id = payload.get('user_id')
        except:
            # 令牌无效，返回None
            return None
        
        # 返回对应的用户对象
        return User.query.get(user_id)