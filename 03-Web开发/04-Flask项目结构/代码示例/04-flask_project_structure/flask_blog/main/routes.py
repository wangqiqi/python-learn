#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主蓝图路由模块
包含博客系统的主要页面路由
"""

from flask import Blueprint, render_template, request
from flask_blog.models.post import Post, Category

# 创建蓝图对象
# 第一个参数是蓝图的名称，第二个参数是模块名称
# 蓝图用于组织相关的路由和视图函数
main = Blueprint('main', __name__)

@main.route('/')
@main.route('/home')
def home():
    """首页路由
    
    返回博客首页，显示最新发布的文章列表
    支持分页功能
    """
    # 获取请求中的页码参数，默认为1
    page = request.args.get('page', 1, type=int)
    
    # 查询数据库，获取已发布的文章，按创建时间降序排列
    # paginate方法实现分页，per_page参数指定每页显示的文章数量
    posts = Post.query.filter_by(published=True).order_by(
        Post.created_at.desc()).paginate(page=page, per_page=5)
    
    # 渲染首页模板，传递文章列表和标题参数
    # 模板文件位于templates/main/home.html
    return render_template('main/home.html', posts=posts, title='首页')

@main.route('/about')
def about():
    """关于页路由
    
    返回博客系统的关于页面
    """
    # 渲染关于页模板，传递标题参数
    # 模板文件位于templates/main/about.html
    return render_template('main/about.html', title='关于')

@main.route('/contact')
def contact():
    """联系页路由
    
    返回博客系统的联系页面
    """
    # 渲染联系页模板，传递标题参数
    # 模板文件位于templates/main/contact.html
    return render_template('main/contact.html', title='联系我们')

@main.route('/category/<int:category_id>')
def category(category_id):
    """分类页面路由
    
    根据分类ID显示该分类下的文章列表
    支持分页功能
    
    Args:
        category_id: 分类的ID
    """
    # 获取请求中的页码参数，默认为1
    page = request.args.get('page', 1, type=int)
    
    # 根据ID查询分类，如果不存在则返回404错误
    category = Category.query.get_or_404(category_id)
    
    # 查询该分类下已发布的文章，按创建时间降序排列
    posts = Post.query.filter_by(published=True, category_id=category_id).order_by(
        Post.created_at.desc()).paginate(page=page, per_page=5)
    
    # 渲染分类页面模板，传递文章列表和分类信息
    # 模板文件位于templates/main/category.html
    return render_template('main/category.html', posts=posts, category=category)