# Web应用部署代码示例

import os
import random
import time

# 设置随机种子，确保结果可重现
def set_random_seed():
    random.seed(42)

set_random_seed()

# ==================================================
# 1. WSGI服务器配置示例
# ==================================================

# Gunicorn配置示例
def gunicorn_config_example():
    """
    Gunicorn配置示例
    使用方法：gunicorn -c gunicorn_config.py wsgi:app
    """
    config = """
# gunicorn_config.py
import multiprocessing

# 绑定的地址和端口
bind = "127.0.0.1:8000"
# 使用Unix套接字（适用于与Nginx配合）
# bind = "unix:/path/to/app.sock"

# 工作进程数量
workers = multiprocessing.cpu_count() * 2 + 1
# 每个工作进程的线程数
threads = 2

# 工作进程类型
type = "sync"
# worker_class = "gevent"  # 使用异步工作进程

# 最大并发请求数
backlog = 2048
# 工作进程超时时间
worker_timeout = 30
# 保持连接时间
timeout = 30

# 访问日志和错误日志
accesslog = "/path/to/access.log"
errorlog = "/path/to/error.log"
# 日志级别
loglevel = "info"

# 进程标识文件
pidfile = "/path/to/gunicorn.pid"

# 用户和组
user = "www-data"
group = "www-data"

# 环境变量
env = {"DJANGO_SETTINGS_MODULE": "myproject.settings.production"}
    """
    return config

# uWSGI配置示例
def uwsgi_config_example():
    """
    uWSGI配置示例
    使用方法：uwsgi --ini uwsgi.ini
    """
    config = """
# uwsgi.ini
[uwsgi]

# 项目目录
chdir = /path/to/your/project
# 模块
module = myproject.wsgi:application

# 主进程
master = true
# 工作进程数量
processes = 4
# 每个工作进程的线程数
threads = 2

# 监听的地址和端口
socket = 127.0.0.1:8000
# 或使用Unix套接字
socket = /path/to/app.sock
# 套接字权限
chmod-socket = 664
# 套接字属主和属组
socket-owner = www-data
socket-group = www-data

# 启用主请求插件
plugins = python

# 启用自动重启（开发环境使用）
# py-autoreload = 1

# 日志
logto = /path/to/uwsgi.log
log-reopen = true

# 进程标识文件
pidfile = /path/to/uwsgi.pid

# 虚拟环境
# virtualenv = /path/to/venv

# 环境变量
env = DJANGO_SETTINGS_MODULE=myproject.settings.production
    """
    return config

# ==================================================
# 2. Nginx配置示例
# ==================================================

def nginx_config_example():
    """
    Nginx配置示例
    配置文件通常位于：/etc/nginx/sites-available/myapp
    然后创建软链接到：/etc/nginx/sites-enabled/
    """
    config = """
# /etc/nginx/sites-available/myapp
server {
    # 监听的端口
    listen 80;
    # 域名
    server_name example.com www.example.com;
    
    # 重定向HTTP到HTTPS
    # return 301 https://$server_name$request_uri;
    
    # 主请求处理
    location / {
        # 代理到WSGI服务器
        proxy_pass http://127.0.0.1:8000;
        # 或代理到Unix套接字
        # proxy_pass http://unix:/path/to/app.sock;
        
        # 设置请求头
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # 代理连接超时时间
        proxy_connect_timeout 60;
        proxy_send_timeout 60;
        proxy_read_timeout 60;
    }
    
    # 静态文件处理
    location /static/ {
        alias /path/to/your/static/files/;
        # 过期时间设置
        expires 30d;
        # 缓存控制
        add_header Cache-Control "public, max-age=2592000";
    }
    
    # 媒体文件处理
    location /media/ {
        alias /path/to/your/media/files/;
        expires 30d;
        add_header Cache-Control "public, max-age=2592000";
    }
    
    # 错误页面配置
    error_page 404 /404.html;
    location = /404.html {
        root /path/to/error/pages;
        internal;
    }
    
    error_page 500 502 503 504 /50x.html;
    location = /50x.html {
        root /path/to/error/pages;
        internal;
    }
}

# HTTPS配置示例
# server {
#     listen 443 ssl http2;
#     server_name example.com www.example.com;
#     
#     ssl_certificate /path/to/fullchain.pem;
#     ssl_certificate_key /path/to/privkey.pem;
#     
#     # SSL优化配置
#     ssl_session_timeout 1d;
#     ssl_session_cache shared:SSL:10m;
#     ssl_session_tickets off;
#     
#     ssl_protocols TLSv1.2 TLSv1.3;
#     ssl_prefer_server_ciphers off;
#     
#     # HSTS配置
#     add_header Strict-Transport-Security "max-age=63072000" always;
#     
#     # 其他配置与HTTP类似
#     location / {
#         proxy_pass http://127.0.0.1:8000;
#         proxy_set_header Host $host;
#         proxy_set_header X-Real-IP $remote_addr;
#         proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
#         proxy_set_header X-Forwarded-Proto $scheme;
#     }
#     
#     # 静态文件和媒体文件配置
#     # ...
# }
    """
    return config

# ==================================================
# 3. Docker配置示例
# ==================================================

def dockerfile_example():
    """
    Dockerfile示例
    用于构建Flask或Django应用的Docker镜像
    """
    flask_dockerfile = """
# Flask应用的Dockerfile
FROM python:3.9-slim-buster

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 复制requirements.txt文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 暴露端口
EXPOSE 5000

# 设置环境变量
ENV FLASK_APP=app.py
ENV FLASK_ENV=production

# 运行Gunicorn服务器
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
    """
    
    django_dockerfile = """
# Django应用的Dockerfile
FROM python:3.9-slim-buster

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 复制requirements.txt文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 运行数据库迁移
RUN python manage.py migrate

# 收集静态文件
RUN python manage.py collectstatic --noinput

# 暴露端口
EXPOSE 8000

# 运行Gunicorn服务器
CMD ["gunicorn", "myproject.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
    """
    
    return {
        "flask": flask_dockerfile,
        "django": django_dockerfile
    }

def docker_compose_example():
    """
    Docker Compose配置示例
    用于定义和运行多容器应用
    """
    config = """
# docker-compose.yml
version: '3'

services:
  # Web应用服务
  web:
    build: .
    # 构建参数
    build:
      context: .
      dockerfile: Dockerfile
    # 容器名称
    container_name: web_app
    # 重启策略
    restart: unless-stopped
    # 命令覆盖
    command: gunicorn myproject.wsgi:application --bind 0.0.0.0:8000 --workers 3
    #  volumes映射
    volumes:
      - .:/app
      - static_volume:/app/static
      - media_volume:/app/media
    # 端口映射
    ports:
      - "8000:8000"
    # 依赖服务
    depends_on:
      - db
      - redis
    # 环境变量
    environment:
      - DEBUG=False
      - SECRET_KEY=your-secret-key
      - DATABASE_URL=postgres://postgres:password@db:5432/mydatabase
      - CACHE_URL=redis://redis:6379/1
    
  # 数据库服务
  db:
    image: postgres:13
    container_name: postgres_db
    restart: unless-stopped
    volumes:
      - postgres_data:/var/lib/postgresql/data/
    environment:
      - POSTGRES_DB=mydatabase
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    ports:
      - "5432:5432"
    
  # Redis缓存服务
  redis:
    image: redis:6
    container_name: redis_cache
    restart: unless-stopped
    volumes:
      - redis_data:/data
    ports:
      - "6379:6379"
    
  # Nginx反向代理服务
  nginx:
    image: nginx:latest
    container_name: nginx_proxy
    restart: unless-stopped
    volumes:
      - ./nginx.conf:/etc/nginx/conf.d/default.conf:ro
      - static_volume:/app/static:ro
      - media_volume:/app/media:ro
    ports:
      - "80:80"
      - "443:443"
    depends_on:
      - web

# 定义数据卷
volumes:
  postgres_data:
  redis_data:
  static_volume:
  media_volume:
    
# Nginx配置文件示例 (nginx.conf)
# server {
#     listen 80;
#     server_name localhost;
#     
#     location / {
#         proxy_pass http://web:8000;
#         proxy_set_header Host $host;
#         proxy_set_header X-Real-IP $remote_addr;
#         proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
#         proxy_set_header X-Forwarded-Proto $scheme;
#     }
#     
#     location /static/ {
#         alias /app/static/;
#     }
#     
#     location /media/ {
#         alias /app/media/;
#     }
# }
    """
    return config

# ==================================================
# 4. CI/CD配置示例
# ==================================================

def github_actions_example():
    """
    GitHub Actions配置示例
    用于自动化构建、测试和部署过程
    """
    config = """
# .github/workflows/deploy.yml
name: Deploy Python Web App

# 触发条件
on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

# 环境变量
env:
  DOCKER_HUB_USERNAME: ${{ secrets.DOCKER_HUB_USERNAME }}
  DOCKER_HUB_ACCESS_TOKEN: ${{ secrets.DOCKER_HUB_ACCESS_TOKEN }}
  DB_HOST: ${{ secrets.DB_HOST }}
  DB_NAME: ${{ secrets.DB_NAME }}
  DB_USER: ${{ secrets.DB_USER }}
  DB_PASSWORD: ${{ secrets.DB_PASSWORD }}

# 工作流
jobs:
  # 构建和测试
  build-and-test:
    runs-on: ubuntu-latest
    steps:
      # 检出代码
      - uses: actions/checkout@v2
      
      # 设置Python环境
      - name: Set up Python 3.9
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      
      # 安装依赖
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
      
      # 运行测试
      - name: Run tests
        run: |
          python -m pytest --cov=.
      
      # 代码质量检查
      - name: Code quality check
        run: |
          pip install flake8
          flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
          flake8 . --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
      
      # 构建Docker镜像
      - name: Build and push Docker image
        if: github.ref == 'refs/heads/main' && github.event_name == 'push'
        uses: docker/build-push-action@v2
        with:
          context: .
          push: true
          tags: ${{ env.DOCKER_HUB_USERNAME }}/myapp:latest
    
  # 部署到生产环境
  deploy:
    needs: build-and-test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'
    steps:
      # 检出代码
      - uses: actions/checkout@v2
      
      # 部署到服务器
      - name: Deploy to production server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.HOST }}
          username: ${{ secrets.USERNAME }}
          key: ${{ secrets.KEY }}
          port: ${{ secrets.PORT }}
          script: |
            # 拉取最新代码
            cd /path/to/your/app
            git pull origin main
            
            # 安装依赖
            pip install --upgrade pip
            pip install -r requirements.txt
            
            # 运行数据库迁移
            python manage.py migrate
            
            # 收集静态文件
            python manage.py collectstatic --noinput
            
            # 重启服务
            sudo systemctl restart gunicorn
            sudo systemctl restart nginx
    
  # 部署到Docker容器
  deploy-docker:
    needs: build-and-test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'
    steps:
      # 检出代码
      - uses: actions/checkout@v2
      
      # 登录Docker Hub
      - name: Log in to Docker Hub
        uses: docker/login-action@v1
        with:
          username: ${{ env.DOCKER_HUB_USERNAME }}
          password: ${{ env.DOCKER_HUB_ACCESS_TOKEN }}
      
      # 部署Docker容器
      - name: Deploy with Docker Compose
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.HOST }}
          username: ${{ secrets.USERNAME }}
          key: ${{ secrets.KEY }}
          script: |
            cd /path/to/your/app
            docker-compose pull
            docker-compose up -d
      
  # 通知
  notify:
    needs: [deploy, deploy-docker]
    runs-on: ubuntu-latest
    if: always()
    steps:
      - name: Send notification
        uses: 8398a7/action-slack@v3
        with:
          status: ${{ job.status }}
          fields: repo,message,commit,author,action,eventName,ref,workflow,job,took
        env:
          SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
    """
    return config

# ==================================================
# 5. 系统服务配置示例
# ==================================================

def systemd_service_example():
    """
    systemd服务配置示例
    用于管理Gunicorn或uWSGI服务
    """
    gunicorn_service = """
# /etc/systemd/system/gunicorn.service
[Unit]
Description=Gunicorn instance to serve myapp
After=network.target

[Service]
# 用户和组
User=www-data
Group=www-data
# 工作目录
WorkingDirectory=/path/to/your/app
# 环境变量
Environment="PATH=/path/to/your/app/venv/bin"
Environment="SECRET_KEY=your-secret-key"
Environment="DATABASE_URL=postgres://postgres:password@localhost/mydatabase"
# 执行命令
ExecStart=/path/to/your/app/venv/bin/gunicorn --workers 3 --bind unix:myapp.sock -m 007 wsgi:app
# 重启策略
Restart=on-failure
# 重启间隔
RestartSec=5s

[Install]
WantedBy=multi-user.target
    """
    
    uwsgi_service = """
# /etc/systemd/system/uwsgi.service
[Unit]
Description=uWSGI instance to serve myapp
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/your/app
Environment="PATH=/path/to/your/app/venv/bin"
Environment="SECRET_KEY=your-secret-key"
Environment="DATABASE_URL=postgres://postgres:password@localhost/mydatabase"
ExecStart=/path/to/your/app/venv/bin/uwsgi --ini /path/to/your/app/uwsgi.ini
Restart=on-failure
RestartSec=5s

[Install]
WantedBy=multi-user.target
    """
    
    nginx_service = """
# /etc/systemd/system/nginx.service
[Unit]
Description=A high performance web server and a reverse proxy server
Documentation=man:nginx(8)
After=network.target remote-fs.target nss-lookup.target

[Service]
Type=forking
PIDFile=/run/nginx.pid
ExecStartPre=/usr/sbin/nginx -t -q -g 'daemon on; master_process on;'
ExecStart=/usr/sbin/nginx -g 'daemon on; master_process on;'
ExecReload=/usr/sbin/nginx -g 'daemon on; master_process on;' -s reload
ExecStop=-/sbin/start-stop-daemon --quiet --stop --retry QUIT/5 --pidfile /run/nginx.pid
TimeoutStopSec=5
KillMode=mixed

[Install]
WantedBy=multi-user.target
    """
    
    return {
        "gunicorn": gunicorn_service,
        "uwsgi": uwsgi_service,
        "nginx": nginx_service
    }

# ==================================================
# 6. 实用部署脚本
# ==================================================

def deployment_scripts():
    """
    实用部署脚本示例
    用于自动化部署流程
    """
    deploy_script = """
#!/bin/bash
# deploy.sh - 自动部署脚本

# 设置变量
APP_DIR="/path/to/your/app"
VENV_DIR="$APP_DIR/venv"
REPO_URL="https://github.com/yourusername/yourrepo.git"
BRANCH="main"

# 确保脚本以root用户运行
if [ "$(id -u)" != "0" ]; then
   echo "This script must be run as root"
   exit 1
fi

# 函数：显示错误信息并退出
exit_on_error() {
    echo "Error: $1"
    exit 1
}

# 更新代码
echo "更新代码..."
cd $APP_DIR || exit_on_error "无法进入应用目录"
git pull origin $BRANCH || exit_on_error "代码更新失败"

# 激活虚拟环境
echo "激活虚拟环境..."
source $VENV_DIR/bin/activate || exit_on_error "无法激活虚拟环境"

# 安装依赖
echo "安装依赖..."
pip install --upgrade pip || exit_on_error "pip更新失败"
pip install -r requirements.txt || exit_on_error "依赖安装失败"

# 运行数据库迁移
echo "运行数据库迁移..."
python manage.py migrate || exit_on_error "数据库迁移失败"

# 收集静态文件
echo "收集静态文件..."
python manage.py collectstatic --noinput || exit_on_error "静态文件收集失败"

# 重启服务
echo "重启服务..."
systemctl restart gunicorn || exit_on_error "Gunicorn重启失败"
systemctl restart nginx || exit_on_error "Nginx重启失败"

# 检查服务状态
echo "检查服务状态..."
systemctl status gunicorn --no-pager
systemctl status nginx --no-pager

# 记录部署信息
echo "$(date) - 部署成功" >> $APP_DIR/deploy.log

echo "部署完成！"
    """
    
    rollback_script = """
#!/bin/bash
# rollback.sh - 回滚脚本

# 设置变量
APP_DIR="/path/to/your/app"
VENV_DIR="$APP_DIR/venv"
ROLLBACK_TO="HEAD^"

# 确保脚本以root用户运行
if [ "$(id -u)" != "0" ]; then
   echo "This script must be run as root"
   exit 1
fi

# 函数：显示错误信息并退出
exit_on_error() {
    echo "Error: $1"
    exit 1
}

# 回滚代码
echo "回滚代码..."
cd $APP_DIR || exit_on_error "无法进入应用目录"
git reset --hard $ROLLBACK_TO || exit_on_error "代码回滚失败"

echo "当前代码版本: $(git rev-parse --short HEAD)"

# 激活虚拟环境
echo "激活虚拟环境..."
source $VENV_DIR/bin/activate || exit_on_error "无法激活虚拟环境"

# 安装依赖
echo "安装依赖..."
pip install --upgrade pip || exit_on_error "pip更新失败"
pip install -r requirements.txt || exit_on_error "依赖安装失败"

# 运行数据库迁移
echo "运行数据库迁移..."
# 注意：回滚数据库迁移可能需要特殊处理，这里只是简单示例
# python manage.py migrate app_name previous_migration || exit_on_error "数据库迁移回滚失败"

# 收集静态文件
echo "收集静态文件..."
python manage.py collectstatic --noinput || exit_on_error "静态文件收集失败"

# 重启服务
echo "重启服务..."
systemctl restart gunicorn || exit_on_error "Gunicorn重启失败"
systemctl restart nginx || exit_on_error "Nginx重启失败"

# 记录回滚信息
echo "$(date) - 回滚成功，当前版本: $(git rev-parse --short HEAD)" >> $APP_DIR/rollback.log

echo "回滚完成！"
    """
    
    monitoring_script = """
#!/bin/bash
# monitor.sh - 应用监控脚本

# 设置变量
APP_URL="http://localhost:8000"
LOG_FILE="/path/to/monitor.log"
ALERT_EMAIL="admin@example.com"

# 检查应用是否正常运行
check_app() {
    # 发送HTTP请求并获取状态码
    STATUS_CODE=$(curl -s -o /dev/null -w "%{http_code}" $APP_URL)
    
    # 检查状态码
    if [ $STATUS_CODE -eq 200 ]; then
        echo "$(date) - 应用正常运行，状态码: $STATUS_CODE" >> $LOG_FILE
        return 0
    else
        echo "$(date) - 应用异常，状态码: $STATUS_CODE" >> $LOG_FILE
        return 1
    fi
}

# 发送警报邮件
send_alert() {
    echo "应用异常，请检查服务器！" | mail -s "应用监控警报" $ALERT_EMAIL
}

# 主函数
main() {
    if ! check_app; then
        # 尝试重启服务
        systemctl restart gunicorn
        sleep 10
        
        # 再次检查应用
        if ! check_app; then
            # 发送警报
            send_alert
        fi
    fi
}

# 运行主函数
main
    """
    
    return {
        "deploy": deploy_script,
        "rollback": rollback_script,
        "monitor": monitoring_script
    }

# ==================================================
# 7. 环境配置示例
# ==================================================

def environment_config_example():
    """
    环境配置示例
    包括开发、测试和生产环境的配置
    """
    env_example = """
# .env - 环境变量配置文件

# 基础配置
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=example.com,www.example.com

# 数据库配置
DATABASE_URL=postgres://username:password@localhost:5432/dbname
# SQLite配置
# DATABASE_URL=sqlite:///db.sqlite3

# 缓存配置
CACHE_URL=redis://localhost:6379/1

# 电子邮件配置
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.example.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=user@example.com
EMAIL_HOST_PASSWORD=email-password
DEFAULT_FROM_EMAIL=webmaster@example.com

# 媒体文件配置
MEDIA_URL=/media/
MEDIA_ROOT=/path/to/media/

# 静态文件配置
STATIC_URL=/static/
STATIC_ROOT=/path/to/static/

# 日志配置
LOG_LEVEL=INFO
LOG_FILE=/path/to/app.log

# 第三方服务配置
GOOGLE_API_KEY=your-google-api-key
AWS_ACCESS_KEY_ID=your-aws-access-key
AWS_SECRET_ACCESS_KEY=your-aws-secret-key
AWS_STORAGE_BUCKET_NAME=your-bucket-name
    """
    
    django_settings_example = """
# Django设置文件示例 - settings.py

import os
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).resolve().parent.parent

# 从环境变量加载配置
SECRET_KEY = os.environ.get('SECRET_KEY')
DEBUG = os.environ.get('DEBUG', 'False') == 'True'
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '').split(',')

# 应用定义
INSTALLED_APPS = [
    # Django应用
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # 第三方应用
    'rest_framework',
    'corsheaders',
    # 自定义应用
    'myapp',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'myproject.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'myproject.wsgi.application'

# 数据库配置
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': os.environ.get('DB_PORT', '5432'),
    }
}

# 缓存配置
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': os.environ.get('CACHE_URL'),
    }
}

# 认证配置
AUTH_PASSWORD_VALIDATORS = [
    # 密码验证器配置
]

# 国际化配置
LANGUAGE_CODE = 'zh-hans'
TIME_ZONE = 'Asia/Shanghai'
USE_I18N = True
USE_L10N = True
USE_TZ = True

# 静态文件配置
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# 媒体文件配置
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# 日志配置
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': os.environ.get('LOG_LEVEL', 'INFO'),
            'class': 'logging.FileHandler',
            'filename': os.environ.get('LOG_FILE', '/var/log/myapp.log'),
        },
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['file', 'console'],
        'level': 'INFO',
    },
    'loggers': {
        'django': {
            'handlers': ['file', 'console'],
            'level': os.environ.get('DJANGO_LOG_LEVEL', 'INFO'),
            'propagate': False,
        },
        'myapp': {
            'handlers': ['file', 'console'],
            'level': os.environ.get('APP_LOG_LEVEL', 'INFO'),
            'propagate': False,
        },
    },
}

# 安全配置
CSRF_COOKIE_SECURE = not DEBUG
SESSION_COOKIE_SECURE = not DEBUG
SECURE_HSTS_SECONDS = 31536000 if not DEBUG else 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = not DEBUG
SECURE_HSTS_PRELOAD = not DEBUG
SECURE_SSL_REDIRECT = not DEBUG
    """
    
    return {
        "env_file": env_example,
        "django_settings": django_settings_example
    }

# ==================================================
# 8. 安全最佳实践示例
# ==================================================

def security_best_practices():
    """
    安全最佳实践示例
    包括常见的安全配置和防护措施
    """
    security_headers = """
# Nginx安全头部配置

# 在server块中添加以下配置

# 防止XSS攻击
add_header X-XSS-Protection "1; mode=block" always;

# 防止内容类型嗅探
add_header X-Content-Type-Options "nosniff" always;

# 防止点击劫持
add_header X-Frame-Options "SAMEORIGIN" always;

# 内容安全策略(CSP)
add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval' https://trusted-cdn.com; style-src 'self' 'unsafe-inline' https://trusted-cdn.com; img-src 'self' data: https:; font-src 'self' https:; connect-src 'self' https:; frame-src 'self';" always;

# 严格传输安全(HSTS)
add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;

# 引用策略
add_header Referrer-Policy "strict-origin-when-cross-origin" always;

# 特性策略
add_header Feature-Policy "accelerometer 'none'; camera 'none'; geolocation 'self'; gyroscope 'none'; magnetometer 'none'; microphone 'none'; payment 'none'; usb 'none'" always;
    """
    
    ssl_config = """
# Nginx SSL优化配置

# 在server块中添加以下配置

# SSL证书路径
ssl_certificate /etc/letsencrypt/live/example.com/fullchain.pem;
ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;
ssl_trusted_certificate /etc/letsencrypt/live/example.com/chain.pem;

# 会话缓存
ssl_session_cache shared:SSL:10m;
ssl_session_timeout 1d;
ssl_session_tickets off;

# 协议和密码套件
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers off;

# 曲线名称
ssl_ecdh_curve secp384r1;

# 优化SSL握手
ssl_buffer_size 4k;

# 启用OCSP stapling
ssl_stapling on;
ssl_stapling_verify on;
resolver 8.8.8.8 8.8.4.4 valid=300s;
resolver_timeout 5s;
    """
    
    file_permissions = """
# 文件权限设置

# 应用代码目录
chown -R www-data:www-data /path/to/your/app
chmod -R 750 /path/to/your/app

# 配置文件
chmod 640 /path/to/your/app/settings.py
chmod 600 /path/to/your/app/.env

# 静态文件和媒体文件
chown -R www-data:www-data /path/to/static/
chmod -R 755 /path/to/static/

chown -R www-data:www-data /path/to/media/
chmod -R 755 /path/to/media/

# 日志文件
chown www-data:www-data /path/to/app.log
chmod 640 /path/to/app.log
    """
    
    return {
        "security_headers": security_headers,
        "ssl_config": ssl_config,
        "file_permissions": file_permissions
    }

# ==================================================
# 9. 性能优化示例
# ==================================================

def performance_optimization():
    """
    性能优化示例
    包括常见的性能优化配置和技巧
    """
    nginx_performance = """
# Nginx性能优化配置

# 在http块中添加以下配置

# 工作进程数量（通常设置为CPU核心数）
worker_processes auto;

# 每个工作进程的最大连接数
worker_connections 1024;

# 多accept设置
multi_accept on;

# 事件模型
events {
    use epoll;
    worker_connections 1024;
    multi_accept on;
}

# 发送文件优化
sendfile on;
tcp_nopush on;
tcp_nodelay on;

# 连接超时设置
keepalive_timeout 65;
keepalive_requests 100;

# 缓冲区设置
client_body_buffer_size 16k;
client_header_buffer_size 1k;
large_client_header_buffers 4 8k;
client_max_body_size 8m;

# 压缩配置
gzip on;
gzip_disable "MSIE [1-6].(?!.*SV1)";
gzip_vary on;
gzip_proxied any;
gzip_comp_level 6;
gzip_buffers 16 8k;
gzip_http_version 1.1;
gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript;

# 代理缓冲区设置
proxy_buffering on;
proxy_buffer_size 16k;
proxy_buffers 8 16k;
proxy_busy_buffers_size 16k;
proxy_temp_file_write_size 64k;
    """
    
    database_optimization = """
# 数据库优化建议

# 1. 使用连接池
# Django设置示例
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'mydatabase',
        'USER': 'mydatabaseuser',
        'PASSWORD': 'mypassword',
        'HOST': '127.0.0.1',
        'PORT': '5432',
        'CONN_MAX_AGE': 60,
        'OPTIONS': {
            'sslmode': 'require',
            'connect_timeout': 10,
        },
    }
}

# 2. 优化查询
# 使用select_related和prefetch_related减少数据库查询
# 避免N+1查询问题
# 示例：
# posts = Post.objects.select_related('author').prefetch_related('tags').all()

# 3. 添加索引
# 在Django模型中添加索引
# class Post(models.Model):
#     title = models.CharField(max_length=200, db_index=True)
#     created_at = models.DateTimeField(auto_now_add=True, db_index=True)

# 4. 批量操作
# 使用bulk_create、bulk_update等批量操作减少数据库交互
# 示例：
# Post.objects.bulk_create([
#     Post(title='Title 1', content='Content 1'),
#     Post(title='Title 2', content='Content 2'),
# ])
    """
    
    caching_strategies = """
# 缓存策略

# 1. 页面缓存
# Django视图缓存示例
from django.views.decorators.cache import cache_page

@cache_page(60 * 15)  # 缓存15分钟
def my_view(request):
    # 视图逻辑
    return render(request, 'template.html', context)

# 2. 片段缓存
# Django模板缓存示例
# {% load cache %}
# {% cache 500 sidebar %}  # 缓存500秒
#     <!-- 缓存内容 -->
# {% endcache %}

# 3. 低级缓存API
# 缓存查询结果示例
from django.core.cache import cache

def get_popular_posts():
    # 尝试从缓存获取
    posts = cache.get('popular_posts')
    
    if not posts:
        # 缓存未命中，查询数据库
        posts = list(Post.objects.filter(popular=True).order_by('-created_at')[:10])
        # 缓存结果，设置过期时间为10分钟
        cache.set('popular_posts', posts, 60 * 10)
    
    return posts
    """
    
    return {
        "nginx_performance": nginx_performance,
        "database_optimization": database_optimization,
        "caching_strategies": caching_strategies
    }

# 主函数，用于演示和测试
def main():
    print("Web应用部署代码示例")
    print("=" * 50)
    print("1. Gunicorn配置示例:")
    print(gunicorn_config_example())
    print("=" * 50)
    print("2. Nginx配置示例:")
    print(nginx_config_example())
    print("=" * 50)
    print("3. Dockerfile示例:")
    dockerfiles = dockerfile_example()
    print("Flask Dockerfile:")
    print(dockerfiles["flask"])
    print("Django Dockerfile:")
    print(dockerfiles["django"])

if __name__ == "__main__":
    main()