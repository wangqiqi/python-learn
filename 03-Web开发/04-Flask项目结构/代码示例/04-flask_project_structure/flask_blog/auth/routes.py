#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
认证蓝图路由模块
包含用户注册、登录、登出和账户管理等功能
"""

from flask import Blueprint, render_template, url_for, flash, redirect, request
from flask_login import login_user, current_user, logout_user, login_required
from flask_blog import db, bcrypt
from flask_blog.models.user import User
from flask_blog.forms.auth_forms import RegistrationForm, LoginForm, RequestResetForm, ResetPasswordForm
from flask_blog.forms.auth_forms import UpdateAccountForm

# 创建认证蓝图对象
auth = Blueprint('auth', __name__)

@auth.route('/register', methods=['GET', 'POST'])
def register():
    """用户注册路由
    
    处理用户注册请求，包括表单验证和用户创建
    """
    # 如果用户已登录，重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    # 创建注册表单实例
    form = RegistrationForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 哈希密码，使用bcrypt进行加密
        # decode('utf-8')将字节字符串转换为普通字符串
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        
        # 创建用户对象
        user = User(username=form.username.data, email=form.email.data, password=hashed_password)
        
        # 添加到数据库会话
        db.session.add(user)
        # 提交到数据库
        db.session.commit()
        
        # 显示成功消息，'success'是消息的类别
        flash('您的账户已成功创建！现在您可以登录了', 'success')
        # 重定向到登录页面
        return redirect(url_for('auth.login'))
    
    # 渲染注册页面模板，传递表单对象
    # 模板文件位于templates/auth/register.html
    return render_template('auth/register.html', title='注册', form=form)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    """用户登录路由
    
    处理用户登录请求，包括身份验证和会话管理
    """
    # 如果用户已登录，重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    # 创建登录表单实例
    form = LoginForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 根据邮箱查询用户
        user = User.query.filter_by(email=form.email.data).first()
        
        # 验证用户是否存在且密码正确
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            # 登录用户，remember参数控制是否记住用户
            login_user(user, remember=form.remember.data)
            
            # 处理重定向参数，用于登录后返回之前尝试访问的页面
            next_page = request.args.get('next')
            # 如果有next参数，则重定向到该页面，否则重定向到首页
            return redirect(next_page) if next_page else redirect(url_for('main.home'))
        else:
            # 登录失败，显示错误消息
            flash('登录失败，请检查邮箱和密码', 'danger')
    
    # 渲染登录页面模板，传递表单对象
    # 模板文件位于templates/auth/login.html
    return render_template('auth/login.html', title='登录', form=form)

@auth.route('/logout')
def logout():
    """用户登出路由
    
    处理用户登出请求，清除用户会话
    """
    # 调用Flask-Login的登出函数
    logout_user()
    # 重定向到首页
    return redirect(url_for('main.home'))

@auth.route('/account', methods=['GET', 'POST'])
@login_required  # 要求用户登录才能访问
def account():
    """用户账户页面路由
    
    处理用户账户信息的查看和更新
    """
    # 创建账户更新表单实例
    form = UpdateAccountForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 更新用户信息
        current_user.username = form.username.data
        current_user.email = form.email.data
        
        # 提交到数据库
        db.session.commit()
        
        # 显示成功消息
        flash('您的账户信息已更新！', 'success')
        # 重定向到账户页面（避免表单重复提交）
        return redirect(url_for('auth.account'))
    elif request.method == 'GET':
        # 如果是GET请求，预填充表单
        form.username.data = current_user.username
        form.email.data = current_user.email
    
    # 渲染账户页面模板，传递表单对象
    # 模板文件位于templates/auth/account.html
    return render_template('auth/account.html', title='账户', form=form)

@auth.route('/reset_password', methods=['GET', 'POST'])
def reset_request():
    """重置密码请求路由
    
    处理用户的密码重置请求
    """
    # 如果用户已登录，重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    # 创建重置密码请求表单实例
    form = RequestResetForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 根据邮箱查询用户
        user = User.query.filter_by(email=form.email.data).first()
        
        # TODO: 发送重置密码邮件
        # 在实际应用中，这里应该调用邮件发送函数
        flash('重置密码的邮件已发送，请查收！', 'info')
        # 重定向到登录页面
        return redirect(url_for('auth.login'))
    
    # 渲染重置密码请求页面模板
    # 模板文件位于templates/auth/reset_request.html
    return render_template('auth/reset_request.html', title='重置密码', form=form)

@auth.route('/reset_password/<token>', methods=['GET', 'POST'])
def reset_token(token):
    """重置密码路由
    
    根据令牌处理用户的密码重置
    
    Args:
        token: 密码重置令牌
    """
    # 如果用户已登录，重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    # 验证令牌
    user = User.verify_reset_token(token)
    
    # 如果令牌无效或已过期
    if user is None:
        flash('令牌无效或已过期', 'warning')
        return redirect(url_for('auth.reset_request'))
    
    # 创建重置密码表单实例
    form = ResetPasswordForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 哈希新密码
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        
        # 更新用户密码
        user.password = hashed_password
        
        # 提交到数据库
        db.session.commit()
        
        # 显示成功消息
        flash('您的密码已重置！现在您可以登录了', 'success')
        # 重定向到登录页面
        return redirect(url_for('auth.login'))
    
    # 渲染重置密码页面模板
    # 模板文件位于templates/auth/reset_token.html
    return render_template('auth/reset_token.html', title='重置密码', form=form)