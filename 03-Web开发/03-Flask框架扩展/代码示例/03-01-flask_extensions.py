#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Flask框架扩展示例

这个文件展示了Flask的常用扩展，包括：
1. Flask-SQLAlchemy - 数据库集成
2. Flask-Migrate - 数据库迁移
3. Flask-Login - 用户认证
4. Flask-RESTful - 构建RESTful API
5. Flask-Blueprint - 应用模块化
6. Flask-Mail - 发送邮件
7. 其他扩展（Flask-Caching、Flask-Admin、Flask-CORS）
"""

import os
import sys
import random
import time
from datetime import datetime

# 设置随机种子，确保结果可重现
random.seed(42)

# 为了能够在不同环境中运行，我们需要添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, redirect, url_for, request, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_restful import Api, Resource, reqparse, fields, marshal_with
from flask_mail import Mail, Message
from flask_caching import Cache
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash

# 初始化Flask应用
app = Flask(__name__)

# 配置应用
app.config['SECRET_KEY'] = 'your-secret-key-here-123456789'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 初始化数据库
print("初始化数据库...")
db = SQLAlchemy(app)

# 初始化迁移
def init_migrate():
    """初始化Flask-Migrate扩展"""
    print("初始化数据库迁移...")
    return Migrate(app, db)

migrate = init_migrate()

# 初始化登录管理器
print("初始化用户认证...")
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# 初始化RESTful API
print("初始化RESTful API...")
api = Api(app)

# 初始化邮件服务
print("初始化邮件服务...")
app.config['MAIL_SERVER'] = 'smtp.example.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your-email@example.com'
app.config['MAIL_PASSWORD'] = 'your-email-password'
app.config['MAIL_DEFAULT_SENDER'] = 'your-email@example.com'
mail = Mail(app)

# 初始化缓存
print("初始化缓存...")
app.config['CACHE_TYPE'] = 'simple'  # 使用简单的内存缓存
cache = Cache(app)

# 初始化管理界面
print("初始化管理界面...")
admin = Admin(app, name='FlaskApp', template_mode='bootstrap3')

# 启用CORS
print("启用跨域资源共享...")
CORS(app)

# 定义用户模型
class User(UserMixin, db.Model):
    """用户模型，继承UserMixin以使用Flask-Login"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    posts = db.relationship('Post', backref='author', lazy=True)

    def __repr__(self):
        return f'<User {self.username}>'

# 定义文章模型
class Post(db.Model):
    """文章模型"""
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def __repr__(self):
        return f'<Post {self.title}>'

# 加载用户回调函数
@login_manager.user_loader
def load_user(user_id):
    """根据用户ID加载用户对象"""
    return User.query.get(int(user_id))

# 添加模型到管理界面
admin.add_view(ModelView(User, db.session))
admin.add_view(ModelView(Post, db.session))

# 1. Flask-SQLAlchemy - 数据库操作示例
@app.route('/db-example')
def db_example():
    """Flask-SQLAlchemy使用示例"""
    # 在应用上下文中创建数据库表
    with app.app_context():
        db.create_all()
        
        # 检查是否已有用户，如果没有则创建一些示例用户
        if not User.query.first():
            # 创建示例用户
            user1 = User(
                username='user1',
                email='user1@example.com',
                password=generate_password_hash('password123')
            )
            user2 = User(
                username='user2',
                email='user2@example.com',
                password=generate_password_hash('password456')
            )
            
            db.session.add_all([user1, user2])
            db.session.commit()
            
            # 创建示例文章
            post1 = Post(
                title='Flask入门教程',
                content='这是一篇关于Flask框架的入门教程...',
                user_id=user1.id
            )
            post2 = Post(
                title='Flask扩展介绍',
                content='这是一篇关于Flask扩展的介绍文章...',
                user_id=user2.id
            )
            
            db.session.add_all([post1, post2])
            db.session.commit()
            
            result = "数据库初始化完成，已创建示例用户和文章。\n"
        else:
            result = "数据库已存在示例数据。\n"
        
        # 查询所有用户
        users = User.query.all()
        result += f"总共有 {len(users)} 个用户：\n"
        for user in users:
            result += f"- {user.username} ({user.email})\n"
        
        # 查询所有文章
        posts = Post.query.all()
        result += f"总共有 {len(posts)} 篇文章。\n"
        
        return f"<pre>{result}</pre>"

# 2. Flask-Login - 用户认证示例
@app.route('/login', methods=['GET', 'POST'])
def login():
    """用户登录页面"""
    if current_user.is_authenticated:
        return redirect(url_for('profile'))
    
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user, remember=request.form.get('remember'))
            return redirect(url_for('profile'))
        else:
            flash('登录失败，请检查用户名和密码')
    
    # 简单的登录表单
    return '''
    <h1>用户登录</h1>
    <form method="post">
        <div>
            <label>用户名：</label>
            <input type="text" name="username" required>
        </div>
        <div>
            <label>密码：</label>
            <input type="password" name="password" required>
        </div>
        <div>
            <input type="checkbox" name="remember"> 记住我
        </div>
        <button type="submit">登录</button>
    </form>
    '''

@app.route('/logout')
def logout():
    """用户注销"""
    logout_user()
    return redirect(url_for('login'))

@app.route('/profile')
@login_required
def profile():
    """用户个人资料页面，需要登录才能访问"""
    return f"<h1>欢迎，{current_user.username}！</h1><p><a href='/logout'>注销</a></p>"

# 3. Flask-RESTful - RESTful API示例

# 定义序列化字段
user_fields = {
    'id': fields.Integer,
    'username': fields.String,
    'email': fields.String,
    'created_at': fields.DateTime
}

post_fields = {
    'id': fields.Integer,
    'title': fields.String,
    'content': fields.String,
    'created_at': fields.DateTime,
    'author': fields.Nested(user_fields)
}

# 创建请求解析器
user_parser = reqparse.RequestParser()
user_parser.add_argument('username', type=str, required=True, help='用户名不能为空')
user_parser.add_argument('email', type=str, required=True, help='邮箱不能为空')
user_parser.add_argument('password', type=str, required=True, help='密码不能为空')

post_parser = reqparse.RequestParser()
post_parser.add_argument('title', type=str, required=True, help='标题不能为空')
post_parser.add_argument('content', type=str, required=True, help='内容不能为空')
post_parser.add_argument('user_id', type=int, required=True, help='用户ID不能为空')

class UserResource(Resource):
    """用户资源"""
    @marshal_with(user_fields)
    def get(self, user_id):
        """获取单个用户信息"""
        user = User.query.get(user_id)
        if user:
            return user
        else:
            return {'error': '用户不存在'}, 404
    
    @marshal_with(user_fields)
    def put(self, user_id):
        """更新用户信息"""
        user = User.query.get(user_id)
        if not user:
            return {'error': '用户不存在'}, 404
        
        args = user_parser.parse_args()
        user.username = args['username']
        user.email = args['email']
        if args['password']:
            user.password = generate_password_hash(args['password'])
        
        db.session.commit()
        return user
    
    def delete(self, user_id):
        """删除用户"""
        user = User.query.get(user_id)
        if not user:
            return {'error': '用户不存在'}, 404
        
        db.session.delete(user)
        db.session.commit()
        return {'message': '用户已删除'}

class UserListResource(Resource):
    """用户列表资源"""
    @marshal_with(user_fields)
    def get(self):
        """获取所有用户信息"""
        users = User.query.all()
        return users
    
    @marshal_with(user_fields)
    def post(self):
        """创建新用户"""
        args = user_parser.parse_args()
        
        # 检查用户是否已存在
        if User.query.filter_by(username=args['username']).first():
            return {'error': '用户名已存在'}, 400
        
        if User.query.filter_by(email=args['email']).first():
            return {'error': '邮箱已被注册'}, 400
        
        # 创建新用户
        hashed_password = generate_password_hash(args['password'])
        new_user = User(
            username=args['username'], 
            email=args['email'], 
            password=hashed_password
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        return new_user, 201

class PostResource(Resource):
    """文章资源"""
    @marshal_with(post_fields)
    def get(self, post_id):
        """获取单篇文章信息"""
        post = Post.query.get(post_id)
        if post:
            return post
        else:
            return {'error': '文章不存在'}, 404

class PostListResource(Resource):
    """文章列表资源"""
    @marshal_with(post_fields)
    def get(self):
        """获取所有文章信息"""
        posts = Post.query.all()
        return posts
    
    @marshal_with(post_fields)
    def post(self):
        """创建新文章"""
        args = post_parser.parse_args()
        
        # 检查用户是否存在
        user = User.query.get(args['user_id'])
        if not user:
            return {'error': '用户不存在'}, 400
        
        # 创建新文章
        new_post = Post(
            title=args['title'], 
            content=args['content'], 
            user_id=args['user_id']
        )
        
        db.session.add(new_post)
        db.session.commit()
        
        return new_post, 201

# 添加API资源路由
api.add_resource(UserResource, '/api/users/<int:user_id>')
api.add_resource(UserListResource, '/api/users')
api.add_resource(PostResource, '/api/posts/<int:post_id>')
api.add_resource(PostListResource, '/api/posts')

# 4. Flask-Blueprint - 应用模块化示例

# 这里我们创建一个简单的Blueprint示例
# 注意：在实际项目中，Blueprint通常会放在单独的文件中

# 5. Flask-Caching - 缓存示例
@app.route('/expensive-operation')
@cache.cached(timeout=60)  # 缓存60秒

def expensive_operation():
    """耗时操作示例，结果将被缓存60秒"""
    print("执行耗时操作...")
    # 模拟耗时操作
    time.sleep(3)
    return f"操作完成！当前时间：{datetime.now()}"

# 6. 模拟发送邮件（实际发送需要正确配置邮件服务器）
@app.route('/send-email')
def send_email():
    """发送邮件示例（需要正确配置邮件服务器）"""
    try:
        # 创建邮件消息
        msg = Message('Hello from Flask', recipients=['recipient@example.com'])
        
        # 设置邮件正文
        msg.body = '这是一封来自Flask应用的测试邮件！'
        msg.html = '<h1>Hello!</h1><p>这是一封来自Flask应用的测试邮件！</p>'
        
        # 实际项目中取消下面的注释来发送邮件
        # mail.send(msg)
        
        return "邮件已发送！（注意：在实际环境中，需要正确配置邮件服务器）"
    except Exception as e:
        return f"发送邮件时出错：{str(e)}"

# 7. 主路由和入口点
@app.route('/')
def index():
    """应用首页"""
    return '''
    <h1>Flask扩展示例</h1>
    <p>这是一个展示Flask各种扩展的示例应用。</p>
    
    <h2>可用功能</h2>
    <ul>
        <li><a href='/db-example'>数据库操作示例</a></li>
        <li><a href='/login'>用户登录</a></li>
        <li><a href='/api/users'>API - 获取所有用户</a></li>
        <li><a href='/expensive-operation'>缓存示例（耗时操作）</a></li>
        <li><a href='/send-email'>发送邮件示例</a></li>
        <li><a href='/admin'>管理后台</a></li>
    </ul>
    
    <h2>使用说明</h2>
    <p>1. 首先访问 <a href='/db-example'>数据库操作示例</a> 初始化数据库</p>
    <p>2. 然后可以使用用户名 'user1' 和密码 'password123' 登录</p>
    <p>3. 管理后台的用户名和密码是任意已创建的用户</p>
    '''

# 创建应用上下文并初始化数据库（在实际运行时不需要这部分）
def init_app():
    """初始化应用"""
    with app.app_context():
        db.create_all()
        print("数据库表已创建")

if __name__ == '__main__':
    # 初始化应用
    init_app()
    
    # 启动Flask应用
    print("\nFlask应用已启动！请访问 http://127.0.0.1:5000")
    print("\n可用路由：")
    for rule in app.url_map.iter_rules():
        print(f"- {rule}")
    
    app.run(debug=True)

"""
使用说明：

1. 安装必要的依赖：
   pip install flask flask-sqlalchemy flask-migrate flask-login flask-restful flask-mail flask-caching flask-admin flask-cors werkzeug

2. 运行应用：
   python 03-flask_extensions.py

3. 访问应用：
   - 首页：http://127.0.0.1:5000
   - 数据库示例：http://127.0.0.1:5000/db-example
   - 登录页面：http://127.0.0.1:5000/login
   - API端点：http://127.0.0.1:5000/api/users
   - 管理后台：http://127.0.0.1:5000/admin

4. 注意事项：
   - 实际发送邮件需要正确配置邮件服务器
   - 在生产环境中，不要使用debug=True
   - 数据库迁移命令需要在命令行中执行

数据库迁移命令（在命令行中执行）：
flask db init     # 初始化迁移仓库
flask db migrate  # 创建迁移脚本
flask db upgrade  # 应用迁移
"""