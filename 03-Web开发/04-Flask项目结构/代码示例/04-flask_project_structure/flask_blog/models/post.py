#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
博客文章模型模块
"""

from datetime import datetime
from flask_blog import db

# 文章和标签的关联表
# 由于Post和Tag是多对多关系，需要一个关联表来存储它们之间的关系
# 这个表只包含两个外键字段，没有额外的数据，所以可以用db.Table直接定义
# 不需要创建单独的模型类
post_tags = db.Table('post_tags',
    db.Column('post_id', db.Integer, db.ForeignKey('posts.id'), primary_key=True),
    db.Column('tag_id', db.Integer, db.ForeignKey('tags.id'), primary_key=True)
)

# 分类模型类
class Category(db.Model):
    """文章分类模型类"""
    # 表名
    __tablename__ = 'categories'
    
    # 主键字段
    id = db.Column(db.Integer, primary_key=True)
    
    # 分类名称，唯一且不为空
    name = db.Column(db.String(50), unique=True, nullable=False)
    
    # 分类描述
    description = db.Column(db.Text)
    
    # 关系字段，与Post模型建立一对多关系
    # backref为Post模型添加category属性
    posts = db.relationship('Post', backref='category', lazy=True)
    
    def __repr__(self):
        """返回分类对象的字符串表示"""
        return f"Category('{self.name}')"

# 标签模型类
class Tag(db.Model):
    """文章标签模型类"""
    # 表名
    __tablename__ = 'tags'
    
    # 主键字段
    id = db.Column(db.Integer, primary_key=True)
    
    # 标签名称，唯一且不为空
    name = db.Column(db.String(30), unique=True, nullable=False)
    
    # 关系字段，与Post模型建立多对多关系
    # secondary参数指定使用的关联表
    # 注意这里的关系是双向的，Post模型中也会有一个tags属性
    posts = db.relationship('Post', secondary=post_tags, backref=db.backref('tags', lazy='dynamic'))
    
    def __repr__(self):
        """返回标签对象的字符串表示"""
        return f"Tag('{self.name}')"

# 文章模型类
class Post(db.Model):
    """博客文章模型类"""
    # 表名
    __tablename__ = 'posts'
    
    # 主键字段
    id = db.Column(db.Integer, primary_key=True)
    
    # 文章标题
    title = db.Column(db.String(100), nullable=False)
    
    # 文章内容
    content = db.Column(db.Text, nullable=False)
    
    # 创建时间
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # 更新时间
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # 是否发布
    published = db.Column(db.Boolean, default=False)
    
    # 阅读次数
    views = db.Column(db.Integer, default=0)
    
    # 外键字段，关联到用户表
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # 外键字段，关联到分类表
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=True)
    
    # 关系字段，与Comment模型建立一对多关系
    comments = db.relationship('Comment', backref='post', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        """返回文章对象的字符串表示"""
        return f"Post('{self.title}', '{self.created_at}')"
    
    def update_timestamp(self):
        """更新文章的更新时间为当前时间"""
        self.updated_at = datetime.utcnow()