# 02-Flask框架基础

## 🌼 为什么选择Flask？

想象一下，你想要快速搭建一个Web应用，不需要太多复杂的配置，也不想被框架的规则束缚，但又希望它足够灵活和强大。这时候，Flask就是你的最佳选择！

Flask被称为"微框架"，但这并不意味着它功能弱小。相反，它简洁、灵活，让你能够按照自己的方式构建Web应用。许多知名的网站和服务，如Pinterest的早期版本、LinkedIn的某些功能，都是基于Flask构建的。

## 📋 本节学习目标

- 了解Flask框架的特点和优势
- 掌握Flask的基本使用方法
- 学习Flask的路由和视图函数
- 理解请求和响应的处理
- 掌握模板引擎的使用
- 学习表单处理的基本方法

## 1. Flask简介

### 1.1 什么是Flask？

Flask是一个使用Python编写的轻量级Web应用框架。它被称为"微框架"，因为它不依赖特定的工具或库，没有默认的数据库、表单验证工具等，但它可以通过扩展来添加这些功能。

### 1.2 Flask的特点

- **轻量级**：核心代码简洁，易于理解和学习
- **灵活性**：可以根据需要选择扩展
- **WSGI兼容**：支持标准的WSGI服务器
- **Jinja2模板引擎**：提供强大的模板功能
- **Werkzeug工具集**：提供HTTP和WSGI实用工具
- **内置开发服务器**：方便开发和测试

### 1.3 Flask与其他框架的比较

| 框架 | 类型 | 优点 | 适用场景 |
|------|------|------|---------|
| Flask | 微框架 | 轻量级、灵活、学习曲线平缓 | 小型项目、API开发、快速原型设计 |
| Django | 全栈框架 | 功能完整、内置ORM、Admin后台 | 大型项目、需要快速开发的复杂应用 |
| Pyramid | 全栈框架 | 灵活性高、可扩展性强 | 中大型项目、需要定制化的应用 |

## 2. 安装与环境配置

### 2.1 安装Flask

使用pip安装Flask非常简单：

```bash
pip install flask
```

如果你需要安装特定版本的Flask，可以使用：

```bash
pip install flask==2.0.1
```

### 2.2 创建第一个Flask应用

让我们创建一个简单的Flask应用，体验一下Flask的魅力：

```python
# app.py
from flask import Flask

# 创建Flask应用实例
app = Flask(__name__)

# 定义路由和视图函数
@app.route('/')
def hello_world():
    return 'Hello, Flask!'

# 启动应用（仅在直接运行此文件时执行）
if __name__ == '__main__':
    app.run(debug=True)
```

保存这个文件为`app.py`，然后在命令行中运行：

```bash
python app.py
```

现在，打开浏览器，访问`http://127.0.0.1:5000/`，你将看到"Hello, Flask!"的消息。

### 2.3 开发服务器配置

Flask提供了一个内置的开发服务器，方便我们在开发过程中测试应用。我们可以通过参数配置这个服务器：

```python
app.run(
    host='0.0.0.0',  # 允许所有主机访问
    port=8080,       # 设置端口号为8080
    debug=True       # 开启调试模式
)
```

**注意**：在生产环境中，不要使用Flask的开发服务器，也不要开启debug模式。应该使用WSGI服务器，如Gunicorn或uWSGI。

## 3. 路由与视图函数

### 3.1 基本路由

路由是Web应用中URL与处理函数之间的映射关系。在Flask中，我们使用`@app.route()`装饰器来定义路由：

```python
@app.route('/')
def index():
    return '欢迎访问首页！'

@app.route('/about')
def about():
    return '关于我们'

@app.route('/contact')
def contact():
    return '联系我们'
```

### 3.2 动态路由

Flask支持动态URL，允许我们在URL中传递参数：

```python
@app.route('/user/<username>')
def show_user_profile(username):
    return f'用户：{username}'

@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f'文章ID：{post_id}'

@app.route('/path/<path:subpath>')
def show_subpath(subpath):
    return f'子路径：{subpath}'
```

Flask支持多种类型的URL参数：
- `string`：默认类型，接受任何没有斜杠的文本
- `int`：接受整数
- `float`：接受浮点数
- `path`：类似string，但允许包含斜杠
- `uuid`：接受UUID字符串

### 3.3 HTTP方法

默认情况下，Flask的路由只接受GET请求，但我们可以通过`methods`参数指定接受的HTTP方法：

```python
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # 处理POST请求
        username = request.form['username']
        password = request.form['password']
        # 验证用户名和密码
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
```

### 3.4 URL构建

Flask提供了`url_for()`函数，用于构建URL：

```python
from flask import url_for

@app.route('/')
def index():
    # 构建其他路由的URL
    login_url = url_for('login')
    user_profile_url = url_for('show_user_profile', username='张三')
    post_url = url_for('show_post', post_id=1)
    
    return f'''
        <a href="{login_url}">登录</a><br>
        <a href="{user_profile_url}">张三的个人资料</a><br>
        <a href="{post_url}">查看文章1</a>
    '''
```

使用`url_for()`的好处是：
- 当我们修改路由的URL模式时，不需要手动更新所有相关的链接
- 它会自动处理特殊字符的转义
- 可以轻松地为URL添加查询参数

## 4. 请求与响应

### 4.1 请求对象

Flask提供了`request`对象，用于获取客户端发送的请求信息：

```python
from flask import request

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # 获取表单数据
        username = request.form['username']  # 获取表单字段
        password = request.form['password']
        
        # 获取查询参数
        next_url = request.args.get('next')  # 获取查询字符串中的参数
        
        # 获取请求头
        user_agent = request.headers.get('User-Agent')
        
        # 获取JSON数据（如果请求的Content-Type是application/json）
        # data = request.get_json()
        
        return f'用户名：{username}，User-Agent：{user_agent}'
    return '请使用POST方法提交表单'
```

### 4.2 响应对象

Flask提供了多种创建响应的方式：

```python
from flask import make_response, jsonify

# 返回字符串（Flask会自动转换为响应对象）
@app.route('/simple')
def simple_response():
    return '简单的响应'

# 返回元组（状态码，响应头）
@app.route('/tuple')
def tuple_response():
    return '带状态码的响应', 201

@app.route('/headers')
def headers_response():
    return '带响应头的响应', 200, {'X-Custom-Header': 'Hello'}

# 使用make_response函数
@app.route('/custom')
def custom_response():
    response = make_response('自定义响应')
    response.status_code = 200
    response.headers['X-Custom-Header'] = 'Hello'
    return response

# 返回JSON数据
@app.route('/json')
def json_response():
    data = {
        'name': '张三',
        'age': 25,
        'city': '北京'
    }
    return jsonify(data)  # 或者直接返回字典：return data（在Flask 1.1+中支持）
```

### 4.3 重定向

使用`redirect()`函数可以实现页面重定向：

```python
from flask import redirect, url_for

@app.route('/old-url')
def old_url():
    # 重定向到首页
    return redirect('/')

@app.route('/redirect-to-user/<username>')
def redirect_to_user(username):
    # 使用url_for构建URL并 redirect
    return redirect(url_for('show_user_profile', username=username))
```

### 4.4 会话管理

Flask使用`session`对象来实现会话管理，它会在客户端的Cookie中存储一个加密的会话ID：

```python
from flask import session

# 需要设置secret_key来使用session
app.secret_key = 'your-secret-key-here'  # 实际应用中应该使用一个随机的字符串

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    # 验证用户名和密码...
    # 将用户名存储在session中
    session['username'] = username
    return '登录成功！'

@app.route('/profile')
def profile():
    # 检查用户是否已登录
    if 'username' in session:
        return f'欢迎回来，{session['username']}！'
    else:
        return redirect(url_for('login'))

@app.route('/logout')
def logout():
    # 从session中删除用户名
    session.pop('username', None)
    return '已退出登录！'
```

## 5. 模板引擎

### 5.1 什么是Jinja2？

Jinja2是Flask默认使用的模板引擎，它允许我们在HTML文件中嵌入Python代码，实现动态内容的生成。

### 5.2 创建和渲染模板

首先，我们需要在应用目录下创建一个`templates`文件夹，用于存放模板文件：

```
/myapp
  /templates
    index.html
    about.html
  app.py
```

然后，我们可以使用`render_template()`函数来渲染模板：

```python
from flask import render_template

@app.route('/')
def index():
    # 向模板传递变量
    return render_template('index.html', name='张三', age=25)

@app.route('/about')
def about():
    return render_template('about.html')
```

### 5.3 模板语法

#### 变量

在模板中，我们可以使用`{{ 变量名 }}`来输出变量的值：

```html
<!-- templates/index.html -->
<!DOCTYPE html>
<html>
<head>
    <title>首页</title>
</head>
<body>
    <h1>你好，{{ name }}！</h1>
    <p>你今年 {{ age }} 岁。</p>
</body>
</html>
```

#### 控制结构

Jinja2支持多种控制结构，如条件语句和循环：

```html
<!-- 条件语句 -->
{% if user.is_authenticated %}
    <p>欢迎回来，{{ user.username }}！</p>
{% else %}
    <p>请<a href="{{ url_for('login') }}">登录</a>或<a href="{{ url_for('register') }}">注册</a>。</p>
{% endif %}

<!-- 循环 -->
<ul>
{% for post in posts %}
    <li>
        <h3><a href="{{ url_for('post', post_id=post.id) }}">{{ post.title }}</a></h3>
        <p>{{ post.content[:100] }}...</p>
    </li>
{% endfor %}
</ul>

<!-- 循环中的特殊变量 -->
{% for item in items %}
    <p>{{ loop.index }}. {{ item }}</p>  <!-- loop.index 表示当前循环的索引（从1开始） -->
    <p>{{ loop.index0 }}. {{ item }}</p> <!-- loop.index0 表示当前循环的索引（从0开始） -->
    <p>{{ loop.first }}. {{ item }}</p>  <!-- loop.first 表示是否是第一个元素 -->
    <p>{{ loop.last }}. {{ item }}</p>   <!-- loop.last 表示是否是最后一个元素 -->
{% endfor %}

<!-- 不存在的变量 -->
<p>{{ non_existent_variable | default('默认值') }}</p>
```

#### 过滤器

Jinja2提供了许多内置的过滤器，用于处理变量的值：

```html
<!-- 字符串过滤器 -->
<p>{{ name | upper }}</p>        <!-- 将字符串转换为大写 -->
<p>{{ name | lower }}</p>        <!-- 将字符串转换为小写 -->
<p>{{ name | title }}</p>        <!-- 将字符串转换为标题格式（首字母大写） -->
<p>{{ message | truncate(50) }}</p>  <!-- 截断字符串，保留指定长度 -->

<!-- 列表过滤器 -->
<p>{{ users | length }}</p>      <!-- 获取列表的长度 -->
<p>{{ numbers | sum }}</p>       <!-- 计算列表中所有元素的和 -->
<p>{{ items | join(', ') }}</p>  <!-- 将列表中的元素连接成字符串 -->

<!-- 日期过滤器 -->
<p>{{ current_time | datetimeformat('%Y-%m-%d %H:%M:%S') }}</p>

<!-- 自定义过滤器 -->
<!-- 在app.py中定义 -->
@app.template_filter('reverse')
def reverse_filter(s):
    return s[::-1]

<!-- 在模板中使用 -->
<p>{{ 'Hello' | reverse }}</p>   <!-- 输出: olleH -->
```

#### 模板继承

模板继承是Jinja2的一个强大功能，它允许我们创建一个基础模板，然后在其他模板中继承它：

```html
<!-- templates/base.html -->
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}我的网站{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
    {% block head %}{% endblock %}
</head>
<body>
    <header>
        <h1>我的网站</h1>
    </header>
    <nav>
        <ul>
            <li><a href="{{ url_for('index') }}">首页</a></li>
            <li><a href="{{ url_for('about') }}">关于我们</a></li>
            <li><a href="{{ url_for('contact') }}">联系我们</a></li>
        </ul>
    </nav>
    <main>
        {% block content %}{% endblock %}
    </main>
    <footer>
        <p>&copy; 2023 我的网站. 保留所有权利。</p>
    </footer>
</body>
</html>
```

```html
<!-- templates/index.html -->
{% extends "base.html" %}

{% block title %}首页 - 我的网站{% endblock %}

{% block head %}
    {{ super() }}  <!-- 调用父模板中的head块 -->
    <style type="text/css">
        .important { color: #336699; }
    </style>
{% endblock %}

{% block content %}
    <h2>欢迎来到我的网站！</h2>
    <p class="important">这是一个使用Flask和Jinja2构建的网站。</p>
{% endblock %}
```

### 5.4 静态文件

在Flask中，静态文件（如CSS、JavaScript、图片等）通常存放在应用目录下的`static`文件夹中：

```
/myapp
  /static
    /css
      style.css
    /js
      script.js
    /images
      logo.png
  /templates
  app.py
```

在模板中，我们可以使用`url_for('static', filename='...')`来引用静态文件：

```html
<link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
<script src="{{ url_for('static', filename='js/script.js') }}"></script>
<img src="{{ url_for('static', filename='images/logo.png') }}" alt="网站Logo">
```

## 6. 表单处理

### 6.1 基本的表单处理

我们可以使用Flask的`request`对象来处理表单数据：

```python
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # 获取表单数据
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        # 验证表单数据
        if not username or not email or not password:
            return '请填写所有必填字段！'
        
        # 处理表单数据（例如，保存到数据库）
        # ...
        
        return '注册成功！'
    
    # GET请求，显示注册表单
    return '''
        <form method="post">
            <p><label>用户名：</label><input type="text" name="username"></p>
            <p><label>邮箱：</label><input type="email" name="email"></p>
            <p><label>密码：</label><input type="password" name="password"></p>
            <p><input type="submit" value="注册"></p>
        </form>
    '''
```

### 6.2 使用Flask-WTF扩展

对于更复杂的表单，我们可以使用Flask-WTF扩展，它提供了表单验证、CSRF保护等功能：

首先，安装Flask-WTF：

```bash
pip install flask-wtf
```

然后，我们可以创建一个表单类：

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class RegistrationForm(FlaskForm):
    username = StringField('用户名', validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    submit = SubmitField('注册')
```

在应用中使用这个表单：

```python
# 设置secret_key，用于CSRF保护
app.config['SECRET_KEY'] = 'your-secret-key-here'

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        # 表单验证通过，处理数据
        username = form.username.data
        email = form.email.data
        password = form.password.data
        
        # 保存到数据库
        # ...
        
        return f'注册成功，欢迎 {username}！'
    
    # 显示表单（如果是GET请求或表单验证失败）
    return render_template('register.html', form=form)
```

在模板中使用表单：

```html
<!-- templates/register.html -->
{% extends "base.html" %}

{% block content %}
    <h2>用户注册</h2>
    <form method="post">
        {{ form.hidden_tag() }}  <!-- CSRF令牌 -->
        <p>
            {{ form.username.label }}<br>
            {{ form.username(size=32) }}<br>
            {% for error in form.username.errors %}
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
            {{ form.password.label }}<br>
            {{ form.password(size=32) }}<br>
            {% for error in form.password.errors %}
                <span style="color: red;">[{{ error }}]</span>
            {% endfor %}
        </p>
        <p>{{ form.submit() }}</p>
    </form>
{% endblock %}
```

## 7. 错误处理

Flask允许我们自定义错误处理函数，用于处理特定的HTTP错误：

```python
@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(error):
    return render_template('500.html'), 500
```

然后，我们可以创建对应的错误页面模板：

```html
<!-- templates/404.html -->
{% extends "base.html" %}

{% block title %}页面未找到 - 404{% endblock %}

{% block content %}
    <h2>404 - 页面未找到</h2>
    <p>抱歉，您请求的页面不存在。</p>
    <p><a href="{{ url_for('index') }}">返回首页</a></p>
{% endblock %}
```

## 8. 小结与下一步

恭喜你！你已经学习了Flask框架的基础知识。现在，你可以使用Flask来构建简单的Web应用了。

**下一步学习建议：**

1. 学习如何使用Flask-SQLAlchemy进行数据库操作
2. 了解如何使用Flask-RESTful构建API
3. 学习Flask的蓝图（Blueprint）功能，用于组织大型应用
4. 了解Flask的配置管理
5. 学习如何部署Flask应用

在下一节中，我们将学习Flask的扩展，如Flask-SQLAlchemy、Flask-RESTful等，这些扩展可以帮助我们构建更复杂的Web应用。

## 📚 推荐学习资源

- **官方文档**：
  - Flask官方文档：https://flask.palletsprojects.com/
  - Jinja2官方文档：https://jinja.palletsprojects.com/
  - Flask-WTF官方文档：https://flask-wtf.readthedocs.io/

- **书籍**：
  - 《Flask Web开发：基于Python的Web应用开发实战》- Miguel Grinberg
  - 《Python Web开发实战》- 董伟明

- **在线教程**：
  - Flask Mega-Tutorial：https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world
  - W3Schools Flask教程：https://www.w3schools.com/python/python_flask_getstarted.asp