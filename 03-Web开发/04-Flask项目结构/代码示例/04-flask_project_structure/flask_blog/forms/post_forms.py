#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
博客表单模块
包含文章创建、编辑和评论等表单定义
"""

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, SelectField
from wtforms.validators import DataRequired, Length
from flask_blog.models.post import Category


class PostForm(FlaskForm):
    """文章表单
    
    用于创建和编辑文章时收集必要信息
    """
    title = StringField('标题', validators=[DataRequired(), Length(min=2, max=100)])
    content = TextAreaField('内容', validators=[DataRequired()])
    category = SelectField('分类', coerce=int, validators=[DataRequired()])
    tags = StringField('标签（用逗号分隔）', validators=[Length(max=200)])
    submit = SubmitField('提交')
    
    def __init__(self, *args, **kwargs):
        """初始化表单，加载分类选项
        
        重写父类的__init__方法，以便在表单初始化时加载数据库中的分类选项
        """
        super(PostForm, self).__init__(*args, **kwargs)
        # 加载分类选项，格式为：(分类ID, 分类名称)
        # 查询所有分类，并按名称排序
        self.category.choices = [(category.id, category.name) for category in Category.query.order_by('name')]


class CommentForm(FlaskForm):
    """评论表单
    
    用于用户发表评论
    """
    content = TextAreaField('评论内容', validators=[DataRequired(), Length(min=1, max=500)])
    submit = SubmitField('评论')