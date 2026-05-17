# 02-flask_basics.py - Flask框架基础代码示例

# 导入必要的模块
from flask import Flask, request, render_template, redirect, url_for, jsonify, session, make_response
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length
import os
import random

# 设置随机种子，确保结果可重现
random.seed(42)

# 1. 创建基本的Flask应用
app = Flask(__name__)
# 为了使用session和CSRF保护，需要设置secret_key
app.config['SECRET_KEY'] = 'your-secret-key-here-123456789'

# 2. 基本路由和视图函数
def basic_routes():
    @app.route('/')
    def index():
        return '欢迎来到Flask世界！<p><a href="/about">关于我们</a></p>'
    
    @app.route('/about')
    def about():
        return '这是一个Flask基础教程示例。'

# 3. 动态路由示例
def dynamic_routes():
    @app.route('/user/<username>')
    def show_user_profile(username):
        return f'用户：{username}'
    
    @app.route('/post/<int:post_id>')
    def show_post(post_id):
        return f'文章ID：{post_id}'
    
    @app.route('/path/<path:subpath>')
    def show_subpath(subpath):
        return f'子路径：{subpath}'

# 4. HTTP方法示例
def http_methods():
    @app.route('/login', methods=['GET', 'POST'])
    def login_form():
        if request.method == 'POST':
            # 处理POST请求
            username = request.form['username']
            password = request.form['password']
            return f'登录成功，欢迎 {username}！'
        else:
            # 处理GET请求，显示登录表单
            return '''
                <form method="post">
                    <p><input type="text" name="username" placeholder="用户名"></p>
                    <p><input type="password" name="password" placeholder="密码"></p>
                    <p><input type="submit" value="登录"></p>
                </form>
            '''

# 5. URL构建示例
def url_building():
    @app.route('/links')
    def links():
        # 构建其他路由的URL
        login_url = url_for('login_form')
        user_profile_url = url_for('show_user_profile', username='张三')
        post_url = url_for('show_post', post_id=1)
        
        return f'''
            <a href="{login_url}">登录</a><br>
            <a href="{user_profile_url}">张三的个人资料</a><br>
            <a href="{post_url}">查看文章1</a>
        '''

# 6. 请求与响应示例
def request_response_examples():
    @app.route('/request-info')
    def request_info():
        # 获取请求信息
        method = request.method
        url = request.url
        headers = dict(request.headers)
        args = dict(request.args)
        
        # 构建响应
        response = f"方法: {method}<br>URL: {url}<br><br>请求头:<br>"
        for key, value in headers.items():
            response += f"{key}: {value}<br>"
        
        response += "<br>查询参数:<br>"
        for key, value in args.items():
            response += f"{key}: {value}<br>"
        
        return response
    
    @app.route('/json')
    def json_data():
        # 返回JSON数据
        data = {
            'name': '张三',
            'age': 25,
            'city': '北京',
            'skills': ['Python', 'Flask', 'JavaScript']
        }
        return jsonify(data)
    
    @app.route('/custom-response')
    def custom_response():
        # 创建自定义响应
        response = make_response('这是一个自定义响应')
        response.status_code = 200
        response.headers['X-Custom-Header'] = 'Hello Flask'
        return response

# 7. 重定向示例
def redirect_examples():
    @app.route('/old-page')
    def old_page():
        # 重定向到首页
        return redirect('/')
    
    @app.route('/redirect-to-user/<username>')
    def redirect_to_user(username):
        # 使用url_for构建URL并重定向
        return redirect(url_for('show_user_profile', username=username))

# 8. 会话管理示例
def session_management():
    @app.route('/set-session')
    def set_session():
        # 设置会话变量
        session['username'] = '张三'
        session['user_id'] = 123
        return '会话已设置！'
    
    @app.route('/get-session')
    def get_session():
        # 获取会话变量
        if 'username' in session:
            username = session['username']
            user_id = session['user_id']
            return f'用户名: {username}, 用户ID: {user_id}'
        else:
            return '会话中没有用户信息！'
    
    @app.route('/clear-session')
    def clear_session():
        # 清除会话
        session.clear()
        return '会话已清除！'

# 9. 模板引擎示例
# 注意：要运行此示例，需要在应用目录下创建templates文件夹和相应的模板文件
def template_examples():
    @app.route('/render-template')
    def render_template_example():
        # 向模板传递变量
        user = {
            'name': '李四',
            'age': 30,
            'city': '上海'
        }
        posts = [
            {'title': 'Flask入门教程', 'content': 'Flask是一个轻量级的Python Web框架...'},
            {'title': 'Jinja2模板引擎', 'content': 'Jinja2是Flask默认使用的模板引擎...'},
            {'title': 'Flask扩展介绍', 'content': 'Flask有很多有用的扩展...'}
        ]
        return render_template('index.html', user=user, posts=posts)

# 10. 表单处理示例
def form_examples():
    # 定义表单类
    class ContactForm(FlaskForm):
        name = StringField('姓名', validators=[DataRequired(), Length(min=2, max=20)])
        email = StringField('邮箱', validators=[DataRequired(), Email()])
        message = StringField('留言', validators=[DataRequired()])
        submit = SubmitField('提交')
    
    @app.route('/contact', methods=['GET', 'POST'])
    def contact():
        form = ContactForm()
        if form.validate_on_submit():
            # 表单验证通过，处理数据
            name = form.name.data
            email = form.email.data
            message = form.message.data
            
            # 这里可以添加保存数据到数据库的代码
            
            return f'感谢您的留言，{name}！我们会尽快联系您。'
        
        # 显示表单（如果是GET请求或表单验证失败）
        return render_template('contact.html', form=form)
    
    # 简单的表单处理（不使用Flask-WTF）
    @app.route('/simple-form', methods=['GET', 'POST'])
    def simple_form():
        if request.method == 'POST':
            # 获取表单数据
            username = request.form.get('username')
            age = request.form.get('age')
            return f'用户名: {username}, 年龄: {age}'
        
        return '''
            <form method="post">
                <p>用户名: <input type="text" name="username"></p>
                <p>年龄: <input type="number" name="age"></p>
                <p><input type="submit" value="提交"></p>
            </form>
        '''

# 11. 错误处理示例
def error_handlers():
    @app.errorhandler(404)
    def page_not_found(error):
        return render_template('404.html'), 404
    
    @app.errorhandler(500)
    def internal_server_error(error):
        return render_template('500.html'), 500

# 12. 创建一个简单的博客应用示例
def simple_blog():
    # 模拟数据库
    posts = [
        {'id': 1, 'title': 'Flask入门', 'content': '这是我的第一篇博客文章，介绍Flask框架的基础知识。'},
        {'id': 2, 'title': 'Jinja2模板', 'content': 'Jinja2是一个强大的模板引擎，可以帮助我们构建动态网页。'},
        {'id': 3, 'title': 'Flask扩展', 'content': 'Flask有很多有用的扩展，可以帮助我们快速开发Web应用。'}
    ]
    
    @app.route('/blog')
    def blog_index():
        # 显示所有博客文章
        return render_template('blog/index.html', posts=posts)
    
    @app.route('/blog/<int:post_id>')
    def blog_post(post_id):
        # 显示单篇博客文章
        post = next((p for p in posts if p['id'] == post_id), None)
        if post:
            return render_template('blog/post.html', post=post)
        else:
            # 文章不存在，返回404错误
            return '文章不存在', 404

# 13. 创建一个简单的API
def simple_api():
    # 模拟数据
    products = [
        {'id': 1, 'name': 'Python编程书籍', 'price': 99.0},
        {'id': 2, 'name': 'Flask框架教程', 'price': 129.0},
        {'id': 3, 'name': 'Web开发实战', 'price': 159.0}
    ]
    
    @app.route('/api/products', methods=['GET'])
    def get_products():
        # 获取所有产品
        return jsonify(products)
    
    @app.route('/api/products/<int:product_id>', methods=['GET'])
    def get_product(product_id):
        # 获取单个产品
        product = next((p for p in products if p['id'] == product_id), None)
        if product:
            return jsonify(product)
        else:
            return jsonify({'error': '产品不存在'}), 404
    
    @app.route('/api/products', methods=['POST'])
    def add_product():
        # 添加新产品
        data = request.get_json()
        if not data or 'name' not in data or 'price' not in data:
            return jsonify({'error': '缺少必要的产品信息'}), 400
        
        # 生成新的产品ID
        new_id = max(p['id'] for p in products) + 1 if products else 1
        new_product = {
            'id': new_id,
            'name': data['name'],
            'price': data['price']
        }
        products.append(new_product)
        return jsonify(new_product), 201

# 14. 运行应用
if __name__ == '__main__':
    # 在运行应用之前，确保创建templates目录和必要的模板文件
    # 这里我们只启用一些基本的路由示例，你可以根据需要取消注释其他示例
    
    # 启用基本路由
    basic_routes()
    # 启用动态路由
    dynamic_routes()
    # 启用HTTP方法示例
    http_methods()
    # 启用URL构建示例
    url_building()
    # 启用请求与响应示例
    request_response_examples()
    # 启用重定向示例
    redirect_examples()
    # 启用会话管理示例
    session_management()
    # 注意：模板相关示例需要创建相应的模板文件才能正常运行
    # template_examples()
    # form_examples()
    # error_handlers()
    # simple_blog()
    # simple_api()
    
    # 启动应用
    app.run(debug=True, host='0.0.0.0', port=5000)

# 附：创建示例模板文件的代码
# 注意：要运行此代码，取消下面的注释，并确保在正确的目录下运行

def create_example_templates():
    # 创建templates目录
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    # 创建基础模板
    base_template = '''<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}我的网站{% endblock %}</title>
</head>
<body>
    <header>
        <h1>我的网站</h1>
    </header>
    <nav>
        <ul>
            <li><a href="/">首页</a></li>
            <li><a href="/about">关于我们</a></li>
        </ul>
    </nav>
    <main>
        {% block content %}{% endblock %}
    </main>
    <footer>
        <p>&copy; 2023 我的网站</p>
    </footer>
</body>
</html>'''
    
    # 创建首页模板
    index_template = '''{% extends "base.html" %}

{% block title %}首页 - 我的网站{% endblock %}

{% block content %}
    <h2>欢迎来到我的网站！</h2>
    <p>用户名: {{ user.name }}</p>
    <p>年龄: {{ user.age }}</p>
    <p>城市: {{ user.city }}</p>
    
    <h3>最新文章</h3>
    <ul>
    {% for post in posts %}
        <li>
            <h4>{{ post.title }}</h4>
            <p>{{ post.content }}</p>
        </li>
    {% endfor %}
    </ul>
{% endblock %}'''
    
    # 创建联系表单模板
    contact_template = '''{% extends "base.html" %}

{% block title %}联系我们 - 我的网站{% endblock %}

{% block content %}
    <h2>联系我们</h2>
    <form method="post">
        {{ form.hidden_tag() }}
        <p>
            {{ form.name.label }}<br>
            {{ form.name(size=32) }}<br>
            {% for error in form.name.errors %}
                <span style="color: red;">[{{ error }}]</span>
            {% endfor %}
        </p>
        <p>
            {{ form.email.label }}<br>
            {{ form.email(size=32) }}<br>
            {% for error in form.email.errors %}
                <span style="color: red;">[{{ error }}]</span>
            {% endfor %}
        </p>
        <p>
            {{ form.message.label }}<br>
            {{ form.message(size=32) }}<br>
            {% for error in form.message.errors %}
                <span style="color: red;">[{{ error }}]</span>
            {% endfor %}
        </p>
        <p>{{ form.submit() }}</p>
    </form>
{% endblock %}'''
    
    # 创建404错误页面模板
    error404_template = '''{% extends "base.html" %}

{% block title %}页面未找到 - 404{% endblock %}

{% block content %}
    <h2>404 - 页面未找到</h2>
    <p>抱歉，您请求的页面不存在。</p>
    <p><a href="{{ url_for('index') }}">返回首页</a></p>
{% endblock %}'''
    
    # 创建500错误页面模板
    error500_template = '''{% extends "base.html" %}

{% block title %}服务器错误 - 500{% endblock %}

{% block content %}
    <h2>500 - 服务器内部错误</h2>
    <p>抱歉，服务器发生了错误。</p>
    <p><a href="{{ url_for('index') }}">返回首页</a></p>
{% endblock %}'''
    
    # 创建博客相关模板
    if not os.path.exists('templates/blog'):
        os.makedirs('templates/blog')
    
    blog_index_template = '''{% extends "../base.html" %}

{% block title %}博客首页 - 我的网站{% endblock %}

{% block content %}
    <h2>博客文章</h2>
    <ul>
    {% for post in posts %}
        <li>
            <h3><a href="{{ url_for('blog_post', post_id=post.id) }}">{{ post.title }}</a></h3>
            <p>{{ post.content[:100] }}...</p>
        </li>
    {% endfor %}
    </ul>
{% endblock %}'''
    
    blog_post_template = '''{% extends "../base.html" %}

{% block title %}{{ post.title }} - 我的网站{% endblock %}

{% block content %}
    <h2>{{ post.title }}</h2>
    <p>{{ post.content }}</p>
    <p><a href="{{ url_for('blog_index') }}">返回博客首页</a></p>
{% endblock %}'''
    
    # 写入模板文件
    with open('templates/base.html', 'w', encoding='utf-8') as f:
        f.write(base_template)
    
    with open('templates/index.html', 'w', encoding='utf-8') as f:
        f.write(index_template)
    
    with open('templates/contact.html', 'w', encoding='utf-8') as f:
        f.write(contact_template)
    
    with open('templates/404.html', 'w', encoding='utf-8') as f:
        f.write(error404_template)
    
    with open('templates/500.html', 'w', encoding='utf-8') as f:
        f.write(error500_template)
    
    with open('templates/blog/index.html', 'w', encoding='utf-8') as f:
        f.write(blog_index_template)
    
    with open('templates/blog/post.html', 'w', encoding='utf-8') as f:
        f.write(blog_post_template)
    
    print('示例模板文件已创建！')

# 如果你需要创建示例模板文件，可以取消下面的注释
# if __name__ == '__main__':
#     create_example_templates()