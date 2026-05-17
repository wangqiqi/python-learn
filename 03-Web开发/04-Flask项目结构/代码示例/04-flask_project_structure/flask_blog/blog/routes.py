#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
博客蓝图路由模块
包含文章发布、编辑、删除、评论等功能
"""

from flask import Blueprint, render_template, url_for, flash, redirect, request
from flask_login import current_user, login_required
from flask_blog import db
from flask_blog.models.post import Post, Tag, Category
from flask_blog.models.comment import Comment
from flask_blog.forms.post_forms import PostForm, CommentForm
from datetime import datetime

# 创建博客蓝图对象
blog = Blueprint('blog', __name__)

@blog.route('/new_post', methods=['GET', 'POST'])
@login_required  # 要求用户登录才能访问
def new_post():
    """创建新文章路由
    
    处理用户创建新文章的请求
    """
    # 创建文章表单实例
    form = PostForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 创建文章对象
        post = Post(title=form.title.data,
                   content=form.content.data,
                   author=current_user,
                   category_id=form.category.data)
        
        # 添加到数据库会话
        db.session.add(post)
        db.session.commit()
        
        # 处理标签
        if form.tags.data:
            # 按逗号分割标签字符串
            tag_names = [tag.strip() for tag in form.tags.data.split(',') if tag.strip()]
            for tag_name in tag_names:
                # 查找标签，如果不存在则创建
                tag = Tag.query.filter_by(name=tag_name).first()
                if not tag:
                    tag = Tag(name=tag_name)
                    db.session.add(tag)
                    db.session.commit()
                # 添加标签到文章
                post.tags.append(tag)
        
        # 提交到数据库
        db.session.commit()
        
        # 显示成功消息
        flash('您的文章已创建！', 'success')
        # 重定向到文章详情页
        return redirect(url_for('blog.post', post_id=post.id))
    
    # 渲染创建文章页面模板
    # 模板文件位于templates/blog/create_post.html
    return render_template('blog/create_post.html', title='创建文章',
                          form=form, legend='创建新文章')

@blog.route('/post/<int:post_id>', methods=['GET', 'POST'])
def post(post_id):
    """文章详情页路由
    
    显示文章详情，并提供评论功能
    
    Args:
        post_id: 文章的ID
    """
    # 根据ID查询文章，如果不存在则返回404错误
    post = Post.query.get_or_404(post_id)
    
    # 创建评论表单实例
    form = CommentForm()
    
    # 处理评论提交
    if form.validate_on_submit() and current_user.is_authenticated:
        # 创建评论对象
        comment = Comment(content=form.content.data, post_id=post.id, author_id=current_user.id)
        
        # 添加到数据库会话并提交
        db.session.add(comment)
        db.session.commit()
        
        # 显示成功消息
        flash('您的评论已提交，等待审核！', 'success')
        # 重定向到文章详情页（避免表单重复提交）
        return redirect(url_for('blog.post', post_id=post_id))
    
    # 查询已批准的评论
    comments = Comment.query.filter_by(post_id=post_id, approved=True).order_by(Comment.created_at.asc()).all()
    
    # 渲染文章详情页模板
    # 模板文件位于templates/blog/post.html
    return render_template('blog/post.html', title=post.title, post=post, form=form, comments=comments)

@blog.route('/post/<int:post_id>/update', methods=['GET', 'POST'])
@login_required  # 要求用户登录才能访问
def update_post(post_id):
    """更新文章路由
    
    处理用户更新文章的请求
    
    Args:
        post_id: 文章的ID
    """
    # 根据ID查询文章，如果不存在则返回404错误
    post = Post.query.get_or_404(post_id)
    
    # 检查用户是否有权限更新文章
    if post.author != current_user:
        # 没有权限，显示错误消息并重定向到首页
        flash('您没有权限编辑这篇文章', 'danger')
        return redirect(url_for('main.home'))
    
    # 创建文章表单实例
    form = PostForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 更新文章信息
        post.title = form.title.data
        post.content = form.content.data
        post.category_id = form.category.data
        post.updated_at = datetime.utcnow()
        
        # 处理标签
        if form.tags.data:
            # 清空现有标签
            post.tags = []
            
            # 按逗号分割标签字符串
            tag_names = [tag.strip() for tag in form.tags.data.split(',') if tag.strip()]
            for tag_name in tag_names:
                # 查找标签，如果不存在则创建
                tag = Tag.query.filter_by(name=tag_name).first()
                if not tag:
                    tag = Tag(name=tag_name)
                    db.session.add(tag)
                    db.session.commit()
                # 添加标签到文章
                post.tags.append(tag)
        else:
            # 如果没有标签，则清空现有标签
            post.tags = []
        
        # 提交到数据库
        db.session.commit()
        
        # 显示成功消息
        flash('您的文章已更新！', 'success')
        # 重定向到文章详情页
        return redirect(url_for('blog.post', post_id=post.id))
    elif request.method == 'GET':
        # 如果是GET请求，预填充表单
        form.title.data = post.title
        form.content.data = post.content
        form.category.data = post.category_id
        # 将标签列表转换为逗号分隔的字符串
        form.tags.data = ', '.join([tag.name for tag in post.tags])
    
    # 渲染更新文章页面模板
    # 模板文件位于templates/blog/create_post.html
    return render_template('blog/create_post.html', title='更新文章',
                          form=form, legend='更新文章')

@blog.route('/post/<int:post_id>/delete', methods=['POST'])
@login_required  # 要求用户登录才能访问
def delete_post(post_id):
    """删除文章路由
    
    处理用户删除文章的请求
    
    Args:
        post_id: 文章的ID
    """
    # 根据ID查询文章，如果不存在则返回404错误
    post = Post.query.get_or_404(post_id)
    
    # 检查用户是否有权限删除文章
    if post.author != current_user:
        # 没有权限，显示错误消息并重定向到首页
        flash('您没有权限删除这篇文章', 'danger')
        return redirect(url_for('main.home'))
    
    # 删除文章
    db.session.delete(post)
    db.session.commit()
    
    # 显示成功消息
    flash('您的文章已删除！', 'success')
    # 重定向到首页
    return redirect(url_for('main.home'))

@blog.route('/post/<int:post_id>/comment', methods=['POST'])
@login_required  # 要求用户登录才能访问
def add_comment(post_id):
    """添加评论路由
    
    处理用户添加评论的请求
    
    Args:
        post_id: 文章的ID
    """
    # 根据ID查询文章，如果不存在则返回404错误
    post = Post.query.get_or_404(post_id)
    
    # 创建评论表单实例
    form = CommentForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 创建评论对象
        comment = Comment(content=form.content.data, post_id=post.id, author_id=current_user.id)
        
        # 添加到数据库会话并提交
        db.session.add(comment)
        db.session.commit()
        
        # 显示成功消息
        flash('您的评论已提交，等待审核！', 'success')
    
    # 重定向到文章详情页
    return redirect(url_for('blog.post', post_id=post_id))

@blog.route('/tag/<int:tag_id>')
def tag(tag_id):
    """标签页面路由
    
    根据标签ID显示该标签下的文章列表
    
    Args:
        tag_id: 标签的ID
    """
    # 根据ID查询标签，如果不存在则返回404错误
    tag = Tag.query.get_or_404(tag_id)
    
    # 查询该标签下已发布的文章
    # 通过tags关联表查询
    posts = Post.query.filter_by(published=True).join(Post.tags).filter(Tag.id == tag_id).order_by(Post.created_at.desc()).all()
    
    # 渲染标签页面模板
    # 模板文件位于templates/blog/tag.html
    return render_template('blog/tag.html', tag=tag, posts=posts)