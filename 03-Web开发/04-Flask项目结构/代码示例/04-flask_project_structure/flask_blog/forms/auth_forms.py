#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
认证表单模块
包含用户注册、登录、账户更新和密码重置等表单定义
"""

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError
from flask_login import current_user
from flask_blog.models.user import User


class RegistrationForm(FlaskForm):
    """用户注册表单
    
    用于新用户注册时收集必要信息，包括用户名、邮箱和密码
    """
    username = StringField('用户名',
                           validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('邮箱',
                        validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    confirm_password = PasswordField('确认密码',
                                     validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('注册')
    
    def validate_username(self, username):
        """验证用户名是否已存在
        
        Args:
            username: 用户提交的用户名
        
        Raises:
            ValidationError: 如果用户名已被使用
        """
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('该用户名已被使用，请选择其他用户名。')
    
    def validate_email(self, email):
        """验证邮箱是否已存在
        
        Args:
            email: 用户提交的邮箱
        
        Raises:
            ValidationError: 如果邮箱已被注册
        """
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('该邮箱已被注册，请使用其他邮箱。')


class LoginForm(FlaskForm):
    """用户登录表单
    
    用于用户登录认证
    """
    email = StringField('邮箱',
                        validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    remember = BooleanField('记住我')
    submit = SubmitField('登录')


class UpdateAccountForm(FlaskForm):
    """用户账户更新表单
    
    用于用户更新个人信息
    """
    username = StringField('用户名',
                           validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('邮箱',
                        validators=[DataRequired(), Email()])
    submit = SubmitField('更新')
    
    def validate_username(self, username):
        """验证用户名是否已存在（排除当前用户）
        
        Args:
            username: 用户提交的新用户名
        
        Raises:
            ValidationError: 如果用户名已被使用（当前用户除外）
        """
        if username.data != current_user.username:
            user = User.query.filter_by(username=username.data).first()
            if user:
                raise ValidationError('该用户名已被使用，请选择其他用户名。')
    
    def validate_email(self, email):
        """验证邮箱是否已存在（排除当前用户）
        
        Args:
            email: 用户提交的新邮箱
        
        Raises:
            ValidationError: 如果邮箱已被注册（当前用户除外）
        """
        if email.data != current_user.email:
            user = User.query.filter_by(email=email.data).first()
            if user:
                raise ValidationError('该邮箱已被注册，请使用其他邮箱。')


class RequestResetForm(FlaskForm):
    """请求重置密码表单
    
    用于用户请求重置密码时验证邮箱
    """
    email = StringField('邮箱',
                        validators=[DataRequired(), Email()])
    submit = SubmitField('请求重置密码')
    
    def validate_email(self, email):
        """验证邮箱是否存在
        
        Args:
            email: 用户提交的邮箱
        
        Raises:
            ValidationError: 如果邮箱未注册账号
        """
        user = User.query.filter_by(email=email.data).first()
        if user is None:
            raise ValidationError('该邮箱未注册账号。请先注册。')


class ResetPasswordForm(FlaskForm):
    """重置密码表单
    
    用于用户重置密码时输入新密码
    """
    password = PasswordField('新密码', validators=[DataRequired()])
    confirm_password = PasswordField('确认新密码',
                                     validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('重置密码')