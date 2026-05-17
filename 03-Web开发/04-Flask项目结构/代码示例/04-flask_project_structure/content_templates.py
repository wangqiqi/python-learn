#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask项目模板文件内容生成模块
用于生成Flask项目所需的各种文件内容
"""

# 获取应用初始化文件内容
def get_app_init_content():
    """获取Flask应用初始化文件内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask博客系统主应用模块
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_mail import Mail
from flask_blog.config import Config

# 初始化扩展

db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'
migrate = Migrate()
mail = Mail()


def create_app(config_class=Config):
    """Flask应用工厂函数"""
    # 创建Flask应用实例
    app = Flask(__name__)
    # 加载配置
    app.config.from_object(config_class)
    
    # 初始化扩展
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    mail.init_app(app)
    
    # 注册蓝图
    from flask_blog.blueprints.main import main
    from flask_blog.blueprints.auth import auth
    from flask_blog.blueprints.blog import blog
    
    app.register_blueprint(main)
    app.register_blueprint(auth)
    app.register_blueprint(blog)
    
    return app
"""
    return content

# 获取配置文件内容
def get_config_content():
    """获取Flask应用配置文件内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask博客系统配置模块
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


class Config:
    """Flask应用基础配置类"""
    # 密钥配置
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'hard-to-guess-string'
    
    # 数据库配置
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///site.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # 邮件配置
    MAIL_SERVER = os.environ.get('MAIL_SERVER')
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 25)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS') is not None
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    
    # 博客设置
    POSTS_PER_PAGE = 5
    
    # 调试设置
    DEBUG_TB_INTERCEPT_REDIRECTS = False
    

class DevelopmentConfig(Config):
    """开发环境配置"""
    DEBUG = True
    


class TestingConfig(Config):
    """测试环境配置"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///test.db'
    WTF_CSRF_ENABLED = False
    


class ProductionConfig(Config):
    """生产环境配置"""
    pass
    


# 配置映射字典
config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
"""
    return content

# 获取用户模型文件内容
def get_user_model_content():
    """获取用户模型文件内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
用户模型模块
"""

from datetime import datetime
from flask import current_app
from flask_login import UserMixin
from itsdangerous import TimedJSONWebSignatureSerializer as Serializer
from flask_blog import db, login_manager


@login_manager.user_loader
def load_user(user_id):
    """根据用户ID加载用户对象"""
    return User.query.get(int(user_id))


class User(db.Model, UserMixin):
    """用户模型类"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    image_file = db.Column(db.String(20), nullable=False, default='default.jpg')
    password = db.Column(db.String(60), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # 建立关系：一个用户可以有多篇文章
    posts = db.relationship('Post', backref='author', lazy=True)
    # 建立关系：一个用户可以有多条评论
    comments = db.relationship('Comment', backref='author', lazy=True)
    
    def __repr__(self):
        """定义对象的字符串表示"""
        return f"<User('{self.username}', '{self.email}')>"
    
    def get_reset_token(self, expires_sec=1800):
        """生成重置密码令牌"""
        s = Serializer(current_app.config['SECRET_KEY'], expires_sec)
        return s.dumps({'user_id': self.id}).decode('utf-8')
    
    @staticmethod
    def verify_reset_token(token):
        """验证重置密码令牌"""
        s = Serializer(current_app.config['SECRET_KEY'])
        try:
            user_id = s.loads(token)['user_id']
        except:
            return None
        return User.query.get(user_id)
"""
    return content

# 获取文章模型文件内容
def get_post_model_content():
    """获取文章模型文件内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文章模型模块
"""

from datetime import datetime
from flask_blog import db


# 文章和标签的多对多关系表
post_tags = db.Table('post_tags',
    db.Column('post_id', db.Integer, db.ForeignKey('post.id'), primary_key=True),
    db.Column('tag_id', db.Integer, db.ForeignKey('tag.id'), primary_key=True)
)


class Category(db.Model):
    """文章分类模型"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text, nullable=True)
    
    # 建立关系：一个分类可以有多篇文章
    posts = db.relationship('Post', backref='category', lazy=True)
    
    def __repr__(self):
        """定义对象的字符串表示"""
        return f"<Category('{self.name}')>"


class Tag(db.Model):
    """文章标签模型"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    
    def __repr__(self):
        """定义对象的字符串表示"""
        return f"<Tag('{self.name}')>"


class Post(db.Model):
    """文章模型"""
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    published = db.Column(db.Boolean, default=False)
    
    # 外键关系
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=True)
    
    # 建立关系：一篇文章可以有多条评论
    comments = db.relationship('Comment', backref='post', lazy=True, cascade="all, delete-orphan")
    
    # 多对多关系：文章和标签
    tags = db.relationship('Tag', secondary=post_tags, lazy='subquery',
                          backref=db.backref('posts', lazy=True))
    
    def __repr__(self):
        """定义对象的字符串表示"""
        return f"<Post('{self.title}', '{self.created_at}')>"
    
    def update_timestamp(self):
        """更新文章修改时间"""
        self.updated_at = datetime.utcnow()
"""
    return content

# 获取评论模型文件内容
def get_comment_model_content():
    """获取评论模型文件内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
评论模型模块
"""

from datetime import datetime
from flask_blog import db


class Comment(db.Model):
    """评论模型"""
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    approved = db.Column(db.Boolean, default=False)
    
    # 外键关系
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey('post.id'), nullable=False)
    
    def __repr__(self):
        """定义对象的字符串表示"""
        return f"<Comment('{self.content[:20]}...', '{self.created_at}')>"
"""
    return content

# 获取主蓝图文件内容
def get_main_blueprint_content():
    """获取主蓝图文件内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主蓝图模块
"""

from flask import Blueprint, render_template, request
from flask_blog.models.post import Post, Category

# 创建蓝图
main = Blueprint('main', __name__)


@main.route('/')
@main.route('/home')
def home():
    """首页路由"""
    # 获取页码
    page = request.args.get('page', 1, type=int)
    
    # 获取已发布的文章，按创建时间降序排列
    posts = Post.query.filter_by(published=True).order_by(
        Post.created_at.desc()).paginate(page=page, per_page=5)
    
    return render_template('main/home.html', posts=posts)


@main.route('/about')
def about():
    """关于页面路由"""
    return render_template('main/about.html', title='关于我们')


@main.route('/contact')
def contact():
    """联系页面路由"""
    return render_template('main/contact.html', title='联系我们')


@main.route('/categories')
def categories():
    """分类页面路由"""
    categories = Category.query.all()
    return render_template('main/categories.html', categories=categories, title='文章分类')


@main.route('/category/<int:category_id>')
def category(category_id):
    """分类文章列表页面路由"""
    # 获取页码
    page = request.args.get('page', 1, type=int)
    
    # 获取分类
    category = Category.query.get_or_404(category_id)
    
    # 获取该分类下已发布的文章
    posts = Post.query.filter_by(published=True, category_id=category_id).order_by(
        Post.created_at.desc()).paginate(page=page, per_page=5)
    
    return render_template('main/category.html', posts=posts, category=category)
"""
    return content

# 获取认证蓝图文件内容
def get_auth_blueprint_content():
    """获取认证蓝图文件内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
认证蓝图模块
"""

from flask import Blueprint, render_template, url_for, flash, redirect, request
from flask_login import login_user, current_user, logout_user, login_required
from flask_blog import db, bcrypt
from flask_blog.models.user import User
from flask_blog.forms.auth_forms import RegistrationForm, LoginForm, RequestResetForm, ResetPasswordForm
from flask_blog.forms.auth_forms import UpdateAccountForm

# 创建蓝图
auth = Blueprint('auth', __name__)


@auth.route('/register', methods=['GET', 'POST'])
def register():
    """用户注册路由"""
    # 如果用户已登录，重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    # 创建注册表单实例
    form = RegistrationForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 哈希密码
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        
        # 创建用户对象
        user = User(username=form.username.data, email=form.email.data, password=hashed_password)
        
        # 添加到数据库
        db.session.add(user)
        db.session.commit()
        
        # 显示成功消息并重定向到登录页面
        flash('您的账户已成功创建！现在您可以登录了', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/register.html', title='注册', form=form)


@auth.route('/login', methods=['GET', 'POST'])
def login():
    """用户登录路由"""
    # 如果用户已登录，重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    # 创建登录表单实例
    form = LoginForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 查询用户
        user = User.query.filter_by(email=form.email.data).first()
        
        # 验证用户和密码
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            # 登录用户
            login_user(user, remember=form.remember.data)
            
            # 处理重定向参数
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('main.home'))
        else:
            flash('登录失败，请检查邮箱和密码', 'danger')
    
    return render_template('auth/login.html', title='登录', form=form)


@auth.route('/logout')
def logout():
    """用户登出路由"""
    logout_user()
    return redirect(url_for('main.home'))


@auth.route('/account', methods=['GET', 'POST'])
@login_required
def account():
    """用户账户页面路由"""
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
        return redirect(url_for('auth.account'))
    elif request.method == 'GET':
        # 预填充表单
        form.username.data = current_user.username
        form.email.data = current_user.email
    
    return render_template('auth/account.html', title='账户', form=form)


@auth.route('/reset_password', methods=['GET', 'POST'])
def reset_request():
    """重置密码请求路由"""
    # 如果用户已登录，重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    # 创建重置密码请求表单实例
    form = RequestResetForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 查询用户
        user = User.query.filter_by(email=form.email.data).first()
        
        # TODO: 发送重置密码邮件
        flash('重置密码的邮件已发送，请查收！', 'info')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/reset_request.html', title='重置密码', form=form)


@auth.route('/reset_password/<token>', methods=['GET', 'POST'])
def reset_token(token):
    """重置密码路由"""
    # 如果用户已登录，重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    # 验证令牌
    user = User.verify_reset_token(token)
    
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
        
        # 显示成功消息并重定向到登录页面
        flash('您的密码已重置！现在您可以登录了', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/reset_token.html', title='重置密码', form=form)
"""
    return content

# 获取博客蓝图文件内容
def get_blog_blueprint_content():
    """获取博客蓝图文件内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
博客蓝图模块
"""

from flask import Blueprint, render_template, url_for, flash, redirect, request
from flask_login import current_user, login_required
from flask_blog import db
from flask_blog.models.post import Post, Tag
from flask_blog.models.comment import Comment
from flask_blog.forms.blog_forms import PostForm, CommentForm

# 创建蓝图
blog = Blueprint('blog', __name__)


@blog.route('/post/new', methods=['GET', 'POST'])
@login_required
def new_post():
    """创建新文章路由"""
    # 创建文章表单实例
    form = PostForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 创建文章对象
        post = Post(title=form.title.data, content=form.content.data,
                    author=current_user, category_id=form.category.data)
        
        # 添加标签
        if form.tags.data:
            for tag_name in form.tags.data.split(','):
                tag_name = tag_name.strip()
                if tag_name:
                    # 查找或创建标签
                    tag = Tag.query.filter_by(name=tag_name).first()
                    if not tag:
                        tag = Tag(name=tag_name)
                        db.session.add(tag)
                    post.tags.append(tag)
        
        # 添加到数据库
        db.session.add(post)
        db.session.commit()
        
        # 显示成功消息并重定向到文章详情页
        flash('您的文章已创建！', 'success')
        return redirect(url_for('blog.post', post_id=post.id))
    
    return render_template('blog/create_post.html', title='新文章',
                           form=form, legend='新文章')


@blog.route('/post/<int:post_id>')
def post(post_id):
    """文章详情路由"""
    # 获取文章
    post = Post.query.get_or_404(post_id)
    
    # 创建评论表单实例
    form = CommentForm()
    
    # 获取已批准的评论
    comments = Comment.query.filter_by(post_id=post_id, approved=True).order_by(
        Comment.created_at.desc()).all()
    
    return render_template('blog/post.html', title=post.title, post=post,
                           form=form, comments=comments)


@blog.route('/post/<int:post_id>/update', methods=['GET', 'POST'])
@login_required
def update_post(post_id):
    """更新文章路由"""
    # 获取文章
    post = Post.query.get_or_404(post_id)
    
    # 检查用户权限
    if post.author != current_user and not current_user.is_admin:
        flash('您没有权限更新这篇文章', 'danger')
        return redirect(url_for('blog.post', post_id=post_id))
    
    # 创建文章表单实例
    form = PostForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 更新文章信息
        post.title = form.title.data
        post.content = form.content.data
        post.category_id = form.category.data
        post.update_timestamp()
        
        # 清空现有标签
        post.tags.clear()
        
        # 添加新标签
        if form.tags.data:
            for tag_name in form.tags.data.split(','):
                tag_name = tag_name.strip()
                if tag_name:
                    # 查找或创建标签
                    tag = Tag.query.filter_by(name=tag_name).first()
                    if not tag:
                        tag = Tag(name=tag_name)
                        db.session.add(tag)
                    post.tags.append(tag)
        
        # 提交到数据库
        db.session.commit()
        
        # 显示成功消息并重定向到文章详情页
        flash('您的文章已更新！', 'success')
        return redirect(url_for('blog.post', post_id=post.id))
    elif request.method == 'GET':
        # 预填充表单
        form.title.data = post.title
        form.content.data = post.content
        form.category.data = post.category_id
        form.tags.data = ', '.join([tag.name for tag in post.tags])
    
    return render_template('blog/create_post.html', title='更新文章',
                           form=form, legend='更新文章')


@blog.route('/post/<int:post_id>/delete', methods=['POST'])
@login_required
def delete_post(post_id):
    """删除文章路由"""
    # 获取文章
    post = Post.query.get_or_404(post_id)
    
    # 检查用户权限
    if post.author != current_user and not current_user.is_admin:
        flash('您没有权限删除这篇文章', 'danger')
        return redirect(url_for('blog.post', post_id=post_id))
    
    # 删除文章
    db.session.delete(post)
    db.session.commit()
    
    # 显示成功消息并重定向到首页
    flash('您的文章已删除！', 'success')
    return redirect(url_for('main.home'))


@blog.route('/post/<int:post_id>/comment', methods=['POST'])
@login_required
def add_comment(post_id):
    """添加评论路由"""
    # 获取文章
    post = Post.query.get_or_404(post_id)
    
    # 创建评论表单实例
    form = CommentForm()
    
    # 处理表单提交
    if form.validate_on_submit():
        # 创建评论对象
        comment = Comment(content=form.content.data, author=current_user,
                          post=post)
        
        # 添加到数据库
        db.session.add(comment)
        db.session.commit()
        
        # 显示成功消息
        flash('您的评论已提交，等待审核！', 'info')
        return redirect(url_for('blog.post', post_id=post_id))
    
    # 如果表单验证失败，重定向到文章详情页
    return redirect(url_for('blog.post', post_id=post_id))


@blog.route('/tag/<string:tag_name>')
def tag(tag_name):
    """标签文章列表路由"""
    # 获取页码
    page = request.args.get('page', 1, type=int)
    
    # 获取标签
    tag = Tag.query.filter_by(name=tag_name).first_or_404()
    
    # 获取该标签下已发布的文章
    posts = Post.query.filter(Post.tags.contains(tag)).filter_by(published=True).order_by(
        Post.created_at.desc()).paginate(page=page, per_page=5)
    
    return render_template('blog/tag.html', posts=posts, tag=tag)
"""
    return content

# 获取认证表单文件内容
def get_auth_forms_content():
    """获取认证表单文件内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
认证表单模块
"""

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError
from flask_login import current_user
from flask_blog.models.user import User


class RegistrationForm(FlaskForm):
    """用户注册表单"""
    username = StringField('用户名',
                           validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('邮箱',
                        validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    confirm_password = PasswordField('确认密码',
                                     validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('注册')
    
    def validate_username(self, username):
        """验证用户名是否已存在"""
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('该用户名已被使用，请选择其他用户名。')
    
    def validate_email(self, email):
        """验证邮箱是否已存在"""
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('该邮箱已被注册，请使用其他邮箱。')


class LoginForm(FlaskForm):
    """用户登录表单"""
    email = StringField('邮箱',
                        validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    remember = BooleanField('记住我')
    submit = SubmitField('登录')


class UpdateAccountForm(FlaskForm):
    """用户账户更新表单"""
    username = StringField('用户名',
                           validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('邮箱',
                        validators=[DataRequired(), Email()])
    submit = SubmitField('更新')
    
    def validate_username(self, username):
        """验证用户名是否已存在（排除当前用户）"""
        if username.data != current_user.username:
            user = User.query.filter_by(username=username.data).first()
            if user:
                raise ValidationError('该用户名已被使用，请选择其他用户名。')
    
    def validate_email(self, email):
        """验证邮箱是否已存在（排除当前用户）"""
        if email.data != current_user.email:
            user = User.query.filter_by(email=email.data).first()
            if user:
                raise ValidationError('该邮箱已被注册，请使用其他邮箱。')


class RequestResetForm(FlaskForm):
    """请求重置密码表单"""
    email = StringField('邮箱',
                        validators=[DataRequired(), Email()])
    submit = SubmitField('请求重置密码')
    
    def validate_email(self, email):
        """验证邮箱是否存在"""
        user = User.query.filter_by(email=email.data).first()
        if user is None:
            raise ValidationError('该邮箱未注册账号。请先注册。')


class ResetPasswordForm(FlaskForm):
    """重置密码表单"""
    password = PasswordField('新密码', validators=[DataRequired()])
    confirm_password = PasswordField('确认新密码',
                                     validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('重置密码')
"""
    return content

# 获取博客表单文件内容
def get_blog_forms_content():
    """获取博客表单文件内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
博客表单模块
"""

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, SelectField
from wtforms.validators import DataRequired, Length
from flask_blog.models.post import Category


class PostForm(FlaskForm):
    """文章表单"""
    title = StringField('标题', validators=[DataRequired(), Length(min=2, max=100)])
    content = TextAreaField('内容', validators=[DataRequired()])
    category = SelectField('分类', coerce=int, validators=[DataRequired()])
    tags = StringField('标签（用逗号分隔）', validators=[Length(max=200)])
    submit = SubmitField('提交')
    
    def __init__(self, *args, **kwargs):
        """初始化表单，加载分类选项"""
        super(PostForm, self).__init__(*args, **kwargs)
        # 加载分类选项
        self.category.choices = [(category.id, category.name) for category in Category.query.order_by('name')]


class CommentForm(FlaskForm):
    """评论表单"""
    content = TextAreaField('评论内容', validators=[DataRequired(), Length(min=1, max=500)])
    submit = SubmitField('评论')
"""
    return content

# 获取基础HTML模板内容
def get_base_html_content():
    """获取基础HTML模板内容"""
    content = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}{% endblock %} - Flask博客系统</title>
    <!-- 引入Bootstrap CSS -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.0/dist/css/bootstrap.min.css">
    <!-- 引入自定义CSS -->
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
    <!-- 引入Font Awesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
    <!-- 页面特定样式 -->
    {% block styles %}{% endblock %}
</head>
<body>
    <!-- 导航栏 -->
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
        <div class="container">
            <a class="navbar-brand" href="{{ url_for('main.home') }}">Flask博客</a>
            <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav mr-auto">
                    <li class="nav-item active">
                        <a class="nav-link" href="{{ url_for('main.home') }}">首页 <span class="sr-only">(current)</span></a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="{{ url_for('main.about') }}">关于</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="{{ url_for('main.contact') }}">联系</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="{{ url_for('main.categories') }}">分类</a>
                    </li>
                </ul>
                <ul class="navbar-nav ml-auto">
                    {% if current_user.is_authenticated %}
                        <li class="nav-item">
                            <a class="nav-link" href="{{ url_for('blog.new_post') }}">写文章</a>
                        </li>
                        <li class="nav-item dropdown">
                            <a class="nav-link dropdown-toggle" href="#" id="navbarDropdown" role="button" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
                                <i class="fas fa-user"></i> {{ current_user.username }}
                            </a>
                            <div class="dropdown-menu dropdown-menu-right" aria-labelledby="navbarDropdown">
                                <a class="dropdown-item" href="{{ url_for('auth.account') }}">账户</a>
                                {% if current_user.is_admin %}
                                    <a class="dropdown-item" href="#">管理</a>
                                {% endif %}
                                <div class="dropdown-divider"></div>
                                <a class="dropdown-item" href="{{ url_for('auth.logout') }}">退出登录</a>
                            </div>
                        </li>
                    {% else %}
                        <li class="nav-item">
                            <a class="nav-link" href="{{ url_for('auth.login') }}">登录</a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="{{ url_for('auth.register') }}">注册</a>
                        </li>
                    {% endif %}
                </ul>
            </div>
        </div>
    </nav>

    <!-- 主内容区域 -->
    <main class="container mt-4">
        <!-- 消息提示区域 -->
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class="alert alert-{{ category }}">
                        {{ message }}
                    </div>
                {% endfor %}
            {% endif %}
        {% endwith %}
        
        <!-- 页面内容 -->
        {% block content %}{% endblock %}
    </main>

    <!-- 页脚 -->
    <footer class="bg-dark text-white mt-5 py-4">
        <div class="container text-center">
            <p>&copy; {{ datetime.utcnow().year }} Flask博客系统 - 版权所有</p>
        </div>
    </footer>

    <!-- 引入jQuery和Bootstrap JS -->
    <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.0/dist/js/bootstrap.bundle.min.js"></script>
    <!-- 引入自定义JavaScript -->
    <script src="{{ url_for('static', filename='js/main.js') }}"></script>
    <!-- 页面特定JavaScript -->
    {% block scripts %}{% endblock %}
</body>
</html>
"""
    return content

# 获取首页HTML模板内容
def get_home_html_content():
    """获取首页HTML模板内容"""
    content = """{% extends "base.html" %}

{% block title %}首页{% endblock %}

{% block content %}
    <div class="row">
        <!-- 主要内容区域 -->
        <div class="col-md-8">
            <h1 class="mb-4">最新文章</h1>
            
            <!-- 文章列表 -->
            {% for post in posts.items %}
                <article class="post mb-4">
                    <h2><a href="{{ url_for('blog.post', post_id=post.id) }}">{{ post.title }}</a></h2>
                    <p class="text-muted">作者: <a href="#">{{ post.author.username }}</a> |
                        发布时间: {{ post.created_at.strftime('%Y-%m-%d') }} |
                        分类: <a href="{{ url_for('main.category', category_id=post.category.id) }}">{{ post.category.name }}</a>
                    </p>
                    <!-- 显示文章摘要 -->
                    <div class="post-excerpt">
                        {{ post.content | truncate(200) | safe }}
                    </div>
                    <!-- 文章标签 -->
                    {% if post.tags %}
                        <div class="tags mt-2">
                            {% for tag in post.tags %}
                                <a href="{{ url_for('blog.tag', tag_name=tag.name) }}" class="badge badge-secondary">{{ tag.name }}</a>
                            {% endfor %}
                        </div>
                    {% endif %}
                    <a href="{{ url_for('blog.post', post_id=post.id) }}" class="btn btn-primary mt-2">阅读更多</a>
                </article>
            {% endfor %}
            
            <!-- 分页导航 -->
            <nav aria-label="Page navigation">
                <ul class="pagination">
                    {% for page_num in posts.iter_pages(left_edge=1, right_edge=1, left_current=1, right_current=2) %}
                        {% if page_num %}
                            {% if posts.page == page_num %}
                                <li class="page-item active">
                                    <a class="page-link" href="{{ url_for('main.home', page=page_num) }}">{{ page_num }}</a>
                                </li>
                            {% else %}
                                <li class="page-item">
                                    <a class="page-link" href="{{ url_for('main.home', page=page_num) }}">{{ page_num }}</a>
                                </li>
                            {% endif %}
                        {% else %}
                            <li class="page-item disabled">
                                <a class="page-link" href="#">...</a>
                            </li>
                        {% endif %}
                    {% endfor %}
                </ul>
            </nav>
        </div>
        
        <!-- 侧边栏 -->
        <div class="col-md-4">
            <!-- 搜索框 -->
            <div class="card mb-4">
                <div class="card-header">搜索</div>
                <div class="card-body">
                    <form method="GET" action="#">
                        <div class="input-group">
                            <input type="text" class="form-control" placeholder="搜索文章...">
                            <div class="input-group-append">
                                <button class="btn btn-primary" type="submit">搜索</button>
                            </div>
                        </div>
                    </form>
                </div>
            </div>
            
            <!-- 分类列表 -->
            <div class="card mb-4">
                <div class="card-header">文章分类</div>
                <div class="card-body">
                    <ul class="list-unstyled">
                        {% for category in categories %}
                            <li>
                                <a href="{{ url_for('main.category', category_id=category.id) }}">
                                    {{ category.name }}
                                    <span class="badge badge-primary float-right">{{ category.posts|length }}</span>
                                </a>
                            </li>
                        {% endfor %}
                    </ul>
                </div>
            </div>
            
            <!-- 标签云 -->
            <div class="card mb-4">
                <div class="card-header">标签云</div>
                <div class="card-body">
                    {% for tag in tags %}
                        <a href="{{ url_for('blog.tag', tag_name=tag.name) }}" class="badge badge-secondary m-1">{{ tag.name }}</a>
                    {% endfor %}
                </div>
            </div>
        </div>
    </div>
{% endblock %}
"""
    return content

# 获取CSS样式内容
def get_css_styles_content():
    """获取CSS样式文件内容"""
    content = """/* Flask博客系统样式 */

/* 全局样式 */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.6;
    color: #333;
    background-color: #f4f4f4;
}

/* 容器 */
.container {
    width: 80%;
    margin: auto;
    overflow: hidden;
    padding: 0 20px;
}

/* 导航栏 */
.navbar {
    background-color: #333;
    color: #fff;
    padding: 15px 0;
    position: sticky;
    top: 0;
    z-index: 100;
}

.navbar .container {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.navbar .logo {
    font-size: 1.8rem;
    font-weight: bold;
    color: #fff;
    text-decoration: none;
}

.navbar ul {
    display: flex;
    list-style: none;
}

.navbar ul li {
    margin-left: 20px;
}

.navbar ul li a {
    color: #fff;
    text-decoration: none;
    font-size: 1.1rem;
    transition: color 0.3s ease;
}

.navbar ul li a:hover {
    color: #007bff;
}

/* 页脚 */
.footer {
    background-color: #333;
    color: #fff;
    text-align: center;
    padding: 20px 0;
    margin-top: 40px;
}

/* 卡片 */
.card {
    background-color: #fff;
    padding: 20px;
    margin-bottom: 20px;
    border-radius: 5px;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
}

/* 按钮 */
.btn {
    display: inline-block;
    padding: 10px 20px;
    color: #fff;
    background-color: #007bff;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    text-decoration: none;
    transition: background-color 0.3s ease;
}

.btn:hover {
    background-color: #0056b3;
}

.btn-primary {
    background-color: #007bff;
}

.btn-primary:hover {
    background-color: #0056b3;
}

.btn-danger {
    background-color: #dc3545;
}

.btn-danger:hover {
    background-color: #c82333;
}

/* 表单 */
.form-group {
    margin-bottom: 15px;
}

.form-control {
    width: 100%;
    padding: 10px;
    border: 1px solid #ddd;
    border-radius: 5px;
    font-size: 1rem;
}

.form-control:focus {
    outline: none;
    border-color: #007bff;
    box-shadow: 0 0 0 2px rgba(0, 123, 255, 0.25);
}

.form-control.error {
    border-color: #dc3545;
}

/* 文章样式 */
.post {
    margin-bottom: 30px;
    padding-bottom: 20px;
    border-bottom: 1px solid #eee;
}

.post h2 {
    margin-bottom: 10px;
}

.post h2 a {
    color: #333;
    text-decoration: none;
    transition: color 0.3s ease;
}

.post h2 a:hover {
    color: #007bff;
}

.post-meta {
    color: #666;
    font-size: 0.9rem;
    margin-bottom: 15px;
}

.post-content {
    margin-bottom: 15px;
}

.post-actions {
    margin-top: 15px;
}

/* 标签和分类 */
.tags {
    margin-bottom: 15px;
}

.tag {
    display: inline-block;
    padding: 5px 10px;
    margin-right: 10px;
    background-color: #f8f9fa;
    color: #6c757d;
    text-decoration: none;
    border-radius: 3px;
    font-size: 0.85rem;
    transition: background-color 0.3s ease;
}

.tag:hover {
    background-color: #e9ecef;
}

/* 分页 */
.pagination {
    margin-top: 20px;
    text-align: center;
}

.pagination ul {
    display: inline-flex;
    list-style: none;
}

.pagination li {
    margin: 0 5px;
}

.pagination li a {
    display: block;
    padding: 8px 15px;
    color: #007bff;
    background-color: #fff;
    border: 1px solid #dee2e6;
    text-decoration: none;
    border-radius: 5px;
    transition: background-color 0.3s ease;
}

.pagination li a:hover {
    background-color: #e9ecef;
}

.pagination li.active a {
    background-color: #333;
    color: #fff;
}

/* 评论 */
.comment {
    border-left: 3px solid #007bff;
    padding-left: 15px;
    margin-bottom: 15px;
}

.comment-meta {
    font-size: 0.8rem;
    color: #666;
}

/* 消息提示 */
.alert {
    padding: 15px;
    margin-bottom: 20px;
    border: 1px solid transparent;
    border-radius: 5px;
}

.alert-success {
    background-color: #d4edda;
    color: #155724;
    border-color: #c3e6cb;
}

.alert-danger {
    background-color: #f8d7da;
    color: #721c24;
    border-color: #f5c6cb;
}

.alert-info {
    background-color: #d1ecf1;
    color: #0c5460;
    border-color: #bee5eb;
}

/* 响应式设计 */
@media (max-width: 768px) {
    .container {
        width: 95%;
    }
    
    .navbar .container {
        flex-direction: column;
    }
    
    .navbar ul {
        margin-top: 15px;
        flex-wrap: wrap;
        justify-content: center;
    }
    
    .navbar ul li {
        margin: 5px 10px;
    }
}
"""
    return content

# 获取JavaScript内容
def get_js_content():
    """获取JavaScript文件内容"""
    content = """// Flask博客系统JavaScript

// 文档加载完成后执行
document.addEventListener('DOMContentLoaded', function() {
    // 平滑滚动
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});
    
    // 表单验证（简单版）
const forms = document.querySelectorAll('form');
forms.forEach(form => {
    form.addEventListener('submit', function(e) {
        let isValid = true;
        const requiredFields = this.querySelectorAll('[required]');
        
        requiredFields.forEach(field => {
            if (!field.value.trim()) {
                isValid = false;
                field.classList.add('error');
            } else {
                field.classList.remove('error');
            }
        });
        
        if (!isValid) {
            e.preventDefault();
            alert('请填写所有必填字段！');
        }
    });
});
    
    // 搜索功能
document.getElementById('searchForm')?.addEventListener('submit', function(e) {
    e.preventDefault();
    const searchTerm = this.querySelector('input').value.trim();
    if (searchTerm) {
        alert(`搜索: ${searchTerm}`);
        // 实际项目中，这里应该发送搜索请求
    }
});
    
    // 密码可见性切换
const passwordInputs = document.querySelectorAll('input[type="password"]');
passwordInputs.forEach(input => {
    const toggleBtn = document.createElement('button');
    toggleBtn.type = 'button';
    toggleBtn.textContent = '显示';
    toggleBtn.className = 'toggle-password';
    toggleBtn.style.marginLeft = '10px';
    
    toggleBtn.addEventListener('click', function() {
        const type = input.getAttribute('type') === 'password' ? 'text' : 'password';
        input.setAttribute('type', type);
        this.textContent = type === 'password' ? '显示' : '隐藏';
    });
    
    input.parentNode.appendChild(toggleBtn);
});
    
    // 自动隐藏通知消息
const alerts = document.querySelectorAll('.alert');
alerts.forEach(alert => {
    setTimeout(() => {
        alert.style.opacity = '0';
        alert.style.transition = 'opacity 0.5s ease';
        setTimeout(() => alert.remove(), 500);
    }, 5000);
});
    
    // 加载更多功能
document.getElementById('loadMoreBtn')?.addEventListener('click', function() {
    const button = this;
    button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> 加载中...';
    
    // 模拟加载延迟
    setTimeout(() => {
        button.innerHTML = '加载更多';
        alert('在实际项目中，这里会加载更多内容');
    }, 1000);
});
});
"""
    return content

# 获取运行脚本内容
def get_run_script_content():
    """获取运行脚本内容"""
    content = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask博客系统运行脚本
"""

import os
from flask_blog import create_app

# 创建应用实例
app = create_app(os.getenv('FLASK_CONFIG') or 'default')

if __name__ == '__main__':
    # 运行应用
    app.run(debug=True)
"""
    return content

# 获取依赖需求文件内容
def get_requirements_content():
    """获取依赖需求文件内容"""
    content = """# Flask博客系统依赖
Flask>=2.0.1
Flask-SQLAlchemy>=2.5.1
Flask-Bcrypt>=0.7.1
Flask-Login>=0.5.0
Flask-Migrate>=3.0.1
Flask-Mail>=0.9.1
Flask-WTF>=0.15.1
python-dotenv>=0.19.0
itsdangerous>=2.0.1
WTForms>=3.0.1
Jinja2>=3.0.1
MarkupSafe>=2.0.1
Werkzeug>=2.0.1
SQLAlchemy>=1.4.23
Click>=8.0.1
"""
    return content