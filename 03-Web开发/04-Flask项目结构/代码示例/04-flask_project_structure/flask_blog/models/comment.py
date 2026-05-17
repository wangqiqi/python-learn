#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
评论模型模块
"""

from datetime import datetime
from flask_blog import db

# 评论模型类
class Comment(db.Model):
    """博客评论模型类"""
    # 表名
    __tablename__ = 'comments'
    
    # 主键字段
    id = db.Column(db.Integer, primary_key=True)
    
    # 评论内容
    content = db.Column(db.Text, nullable=False)
    
    # 创建时间
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # 是否批准显示
    # 默认设置为False，需要管理员审核后才显示
    approved = db.Column(db.Boolean, default=False)
    
    # 外键字段，关联到用户表
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # 外键字段，关联到文章表
    post_id = db.Column(db.Integer, db.ForeignKey('posts.id'), nullable=False)
    
    # 外键字段，用于支持多级评论（回复功能）
    # 可以为空，表示顶级评论
    parent_id = db.Column(db.Integer, db.ForeignKey('comments.id'), nullable=True)
    
    # 自引用关系，用于获取评论的回复
    # remote_side参数指定外键对应的字段
    # cascade='all, delete-orphan'表示删除父评论时，同时删除所有子评论
    replies = db.relationship('Comment', backref=db.backref('parent', remote_side=[id]), lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        """返回评论对象的字符串表示"""
        return f"Comment('{self.content[:50]}...', '{self.created_at}')"
    
    def is_reply(self):
        """判断是否为回复评论
        
        Returns:
            bool: 如果是回复评论则返回True，否则返回False
        """
        return self.parent_id is not None
    
    def get_depth(self):
        """获取评论的层级深度（用于嵌套显示）
        
        Returns:
            int: 评论的层级深度
        """
        depth = 0
        current = self.parent
        while current:
            depth += 1
            current = current.parent
        return depth