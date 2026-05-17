#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
企业级项目实战代码示例

本文件包含以下内容：
1. 微服务架构相关代码示例
2. Docker容器化配置示例
3. Kubernetes编排配置示例
4. 企业级项目安全实践代码示例
5. 监控与日志相关代码示例
6. CI/CD流水线配置示例

使用方法：
- 微服务示例：根据需要选择相应的微服务代码片段
- 配置文件：将配置示例复制到相应的配置文件中
- 脚本工具：可直接运行的工具脚本
"""

import os
import sys
import json
import logging
import argparse
import datetime
import jwt
import requests
import asyncio
import httpx
from typing import Optional, List, Dict, Any

# 设置中文显示
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]


# ==============================================================
# 微服务架构相关代码示例
# ==============================================================

class MicroserviceExample:
    """微服务架构相关代码示例"""
    
    @staticmethod
    def service_discovery_example():
        """服务发现示例代码"""
        print("\n=== 服务发现示例 ===")
        
        # 模拟服务注册中心
        class ServiceRegistry:
            def __init__(self):
                self.services = {}
            
            def register(self, service_name, instances):
                """注册服务实例"""
                self.services[service_name] = instances
                print(f"服务 {service_name} 注册成功，实例: {instances}")
            
            def discover(self, service_name):
                """发现服务实例"""
                if service_name in self.services:
                    return self.services[service_name]
                else:
                    print(f"未找到服务 {service_name}")
                    return []
        
        # 创建服务注册中心
        registry = ServiceRegistry()
        
        # 注册服务
        registry.register("user_service", ["http://user-service-1:8000", "http://user-service-2:8000"])
        registry.register("product_service", ["http://product-service-1:8000"])
        registry.register("order_service", ["http://order-service-1:8000", "http://order-service-2:8000"])
        
        # 发现服务
        user_instances = registry.discover("user_service")
        print(f"发现用户服务实例: {user_instances}")
        
        product_instances = registry.discover("product_service")
        print(f"发现商品服务实例: {product_instances}")
        
        # 模拟服务调用
        class ServiceProxy:
            def __init__(self, registry):
                self.registry = registry
                self.current_index = {}
            
            def call(self, service_name, endpoint, method="GET", data=None):
                """调用服务"""
                instances = self.registry.discover(service_name)
                if not instances:
                    return None
                
                # 简单的轮询负载均衡
                if service_name not in self.current_index:
                    self.current_index[service_name] = 0
                
                instance = instances[self.current_index[service_name]]
                self.current_index[service_name] = (self.current_index[service_name] + 1) % len(instances)
                
                url = f"{instance}{endpoint}"
                print(f"调用服务 {service_name}，实例: {instance}，端点: {endpoint}")
                # 实际项目中这里会使用requests或httpx进行HTTP请求
                return {"status": "success", "message": f"调用 {url} 成功"}
        
        # 创建服务代理
        proxy = ServiceProxy(registry)
        
        # 调用服务
        result1 = proxy.call("user_service", "/api/users/1")
        result2 = proxy.call("user_service", "/api/users/2")
        result3 = proxy.call("product_service", "/api/products")
        
        print(f"调用结果1: {result1}")
        print(f"调用结果2: {result2}")
        print(f"调用结果3: {result3}")
    
    @staticmethod
    def circuit_breaker_example():
        """熔断器模式示例代码"""
        print("\n=== 熔断器模式示例 ===")
        
        class CircuitBreaker:
            """熔断器实现"""
            def __init__(self, failure_threshold=5, reset_timeout=10):
                self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
                self.failure_count = 0
                self.failure_threshold = failure_threshold
                self.reset_timeout = reset_timeout
                self.last_state_change = datetime.datetime.now()
            
            def execute(self, func, *args, **kwargs):
                """执行函数，应用熔断器逻辑"""
                if self.state == "OPEN":
                    # 检查是否可以尝试半开状态
                    if (datetime.datetime.now() - self.last_state_change).total_seconds() > self.reset_timeout:
                        self.state = "HALF_OPEN"
                        print("熔断器: 从OPEN切换到HALF_OPEN")
                    else:
                        print("熔断器: OPEN状态，拒绝请求")
                        raise Exception("Circuit breaker is open")
                
                try:
                    result = func(*args, **kwargs)
                    # 成功调用后重置熔断器状态
                    if self.state == "HALF_OPEN":
                        self.state = "CLOSED"
                        self.failure_count = 0
                        self.last_state_change = datetime.datetime.now()
                        print("熔断器: 从HALF_OPEN切换到CLOSED")
                    return result
                except Exception as e:
                    self.failure_count += 1
                    print(f"熔断器: 调用失败，失败计数: {self.failure_count}")
                    
                    if self.failure_count >= self.failure_threshold and self.state == "CLOSED":
                        self.state = "OPEN"
                        self.last_state_change = datetime.datetime.now()
                        print("熔断器: 从CLOSED切换到OPEN")
                    elif self.state == "HALF_OPEN":
                        self.state = "OPEN"
                        self.last_state_change = datetime.datetime.now()
                        print("熔断器: 从HALF_OPEN切换到OPEN")
                    
                    raise e
        
        # 模拟不稳定的服务
        def unstable_service():
            import random
            if random.random() < 0.7:  # 70%的概率失败
                raise Exception("Service unavailable")
            return "Service response"
        
        # 创建熔断器
        circuit_breaker = CircuitBreaker(failure_threshold=3, reset_timeout=5)
        
        # 模拟调用不稳定的服务
        for i in range(20):
            try:
                print(f"调用 {i+1}:")
                result = circuit_breaker.execute(unstable_service)
                print(f"  成功: {result}")
            except Exception as e:
                print(f"  失败: {str(e)}")
            # 暂停一会儿
            import time
            time.sleep(1)


# ==============================================================
# 企业级项目安全实践代码示例
# ==============================================================

class SecurityExample:
    """企业级项目安全实践代码示例"""
    
    @staticmethod
    def jwt_token_example():
        """JWT令牌生成与验证示例"""
        print("\n=== JWT令牌示例 ===")
        
        # 密钥，实际项目中应存储在环境变量或配置中心
        SECRET_KEY = "your-secret-key-here-change-in-production"
        ALGORITHM = "HS256"
        
        def generate_jwt_token(user_id: str, username: str, role: str, expires_delta: Optional[datetime.timedelta] = None):
            """生成JWT令牌"""
            to_encode = {
                "sub": user_id,
                "username": username,
                "role": role,
                "iat": datetime.datetime.utcnow(),
            }
            
            if expires_delta:
                expire = datetime.datetime.utcnow() + expires_delta
            else:
                expire = datetime.datetime.utcnow() + datetime.timedelta(hours=1)
            
            to_encode.update({"exp": expire})
            encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
            return encoded_jwt
        
        def verify_jwt_token(token: str):
            """验证JWT令牌"""
            try:
                payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
                user_id: str = payload.get("sub")
                if user_id is None:
                    return None
                
                # 检查令牌是否过期
                exp: int = payload.get("exp")
                if exp is not None:
                    if datetime.datetime.utcnow() > datetime.datetime.fromtimestamp(exp):
                        return None
                
                return payload
            except (jwt.PyJWTError, ValueError):
                return None
        
        # 生成令牌
        token = generate_jwt_token("12345", "admin", "admin", datetime.timedelta(hours=2))
        print(f"生成的JWT令牌: {token}")
        
        # 验证令牌
        payload = verify_jwt_token(token)
        if payload:
            print(f"令牌验证成功，载荷: {payload}")
        else:
            print("令牌验证失败")
        
        # 模拟令牌过期
        expired_token = generate_jwt_token("67890", "user", "user", datetime.timedelta(seconds=-1))
        print(f"已过期的JWT令牌: {expired_token}")
        
        # 验证过期令牌
        expired_payload = verify_jwt_token(expired_token)
        if expired_payload:
            print(f"过期令牌验证成功，载荷: {expired_payload}")
        else:
            print("过期令牌验证失败")
    
    @staticmethod
    def input_validation_example():
        """输入验证示例代码"""
        print("\n=== 输入验证示例 ===")
        
        import re
        
        def validate_email(email: str) -> bool:
            """验证邮箱格式"""
            pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
            return re.match(pattern, email) is not None
        
        def validate_password(password: str) -> tuple[bool, list[str]]:
            """验证密码强度"""
            errors = []
            
            if len(password) < 8:
                errors.append("密码长度必须至少为8个字符")
            
            if not re.search(r"[A-Z]", password):
                errors.append("密码必须包含至少一个大写字母")
            
            if not re.search(r"[a-z]", password):
                errors.append("密码必须包含至少一个小写字母")
            
            if not re.search(r"[0-9]", password):
                errors.append("密码必须包含至少一个数字")
            
            if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
                errors.append("密码必须包含至少一个特殊字符")
            
            return len(errors) == 0, errors
        
        def sanitize_input(input_str: str) -> str:
            """清理输入，防止XSS攻击"""
            # 替换HTML特殊字符
            sanitized = input_str.replace("<", "&lt;").replace(">", "&gt;")
            sanitized = sanitized.replace("&", "&amp;").replace("'", "&#39;").replace('"', "&#34;")
            # 移除潜在的JavaScript代码
            sanitized = re.sub(r"<script[^>]*>.*?</script>", "", sanitized, flags=re.DOTALL | re.IGNORECASE)
            return sanitized
        
        # 测试邮箱验证
        emails = ["user@example.com", "invalid-email", "user@.com", "user@domain"]
        for email in emails:
            print(f"邮箱 {email} 验证结果: {'有效' if validate_email(email) else '无效'}")
        
        # 测试密码验证
        passwords = ["Password123!", "password", "PASSWORD123", "Pass!@#", "短1!"]
        for password in passwords:
            valid, errors = validate_password(password)
            if valid:
                print(f"密码 '{password}' 验证结果: 有效")
            else:
                print(f"密码 '{password}' 验证结果: 无效")
                for error in errors:
                    print(f"  - {error}")
        
        # 测试输入清理
        inputs = [
            "正常文本",
            "<script>alert('XSS Attack!');</script>",
            "<b>加粗文本</b>",
            "用户输入 & 特殊字符"
        ]
        for input_str in inputs:
            sanitized = sanitize_input(input_str)
            print(f"原始输入: {input_str}")
            print(f"清理后: {sanitized}")
            print()


# ==============================================================
# 监控与日志相关代码示例
# ==============================================================

class MonitoringLoggingExample:
    """监控与日志相关代码示例"""
    
    @staticmethod
    def structured_logging_example():
        """结构化日志示例代码"""
        print("\n=== 结构化日志示例 ===")
        
        # 配置结构化日志
        class StructuredLogger:
            def __init__(self, name: str, log_file: Optional[str] = None):
                self.logger = logging.getLogger(name)
                self.logger.setLevel(logging.DEBUG)
                
                # 移除现有的处理器
                for handler in self.logger.handlers[:]:
                    self.logger.removeHandler(handler)
                
                # 添加控制台处理器
                console_handler = logging.StreamHandler()
                console_handler.setLevel(logging.INFO)
                
                # 添加文件处理器（如果指定了日志文件）
                if log_file:
                    file_handler = logging.FileHandler(log_file)
                    file_handler.setLevel(logging.DEBUG)
                    self.logger.addHandler(file_handler)
                
                # 设置结构化日志格式
                formatter = logging.Formatter(
                    '{'
                    '"timestamp": "%(asctime)s", '
                    '"level": "%(levelname)s", '
                    '"logger": "%(name)s", '
                    '"message": "%(message)s", '
                    '"file": "%(filename)s", '
                    '"line": %(lineno)d'
                    '}'
                )
                
                console_handler.setFormatter(formatter)
                self.logger.addHandler(console_handler)
                
                if log_file:
                    file_handler.setFormatter(formatter)
            
            def debug(self, message: str, **kwargs):
                extra = kwargs
                self.logger.debug(message, extra=extra)
            
            def info(self, message: str, **kwargs):
                extra = kwargs
                self.logger.info(message, extra=extra)
            
            def warning(self, message: str, **kwargs):
                extra = kwargs
                self.logger.warning(message, extra=extra)
            
            def error(self, message: str, **kwargs):
                extra = kwargs
                self.logger.error(message, extra=extra)
            
            def critical(self, message: str, **kwargs):
                extra = kwargs
                self.logger.critical(message, extra=extra)
        
        # 创建结构化日志记录器
        logger = StructuredLogger("myapp", "app.log")
        
        # 使用结构化日志
        logger.info("应用启动成功")
        logger.info("用户登录成功", user_id="12345", username="admin", ip_address="192.168.1.1")
        
        # 记录错误信息
        try:
            result = 10 / 0
        except Exception as e:
            logger.error("计算错误", error_type="ZeroDivisionError", error_message=str(e))
        
        # 记录警告信息
        logger.warning("磁盘空间不足", available_percent=10, threshold=20)
        
        # 记录调试信息
        logger.debug("处理请求", request_path="/api/users", request_method="GET", processing_time_ms=150)
        
        print("日志已记录到控制台和app.log文件")
    
    @staticmethod
    def metrics_collection_example():
        """指标收集示例代码"""
        print("\n=== 指标收集示例 ===")
        
        import time
        
        # 模拟Prometheus指标收集
        class MetricsCollector:
            def __init__(self):
                self.counters = {}
                self.gauges = {}
                self.histograms = {}
            
            def increment_counter(self, name: str, labels: Optional[Dict[str, str]] = None, value: float = 1.0):
                """增加计数器指标"""
                key = self._get_metric_key(name, labels)
                if key not in self.counters:
                    self.counters[key] = 0.0
                self.counters[key] += value
            
            def set_gauge(self, name: str, value: float, labels: Optional[Dict[str, str]] = None):
                """设置仪表指标"""
                key = self._get_metric_key(name, labels)
                self.gauges[key] = value
            
            def observe_histogram(self, name: str, value: float, labels: Optional[Dict[str, str]] = None):
                """观察直方图指标"""
                key = self._get_metric_key(name, labels)
                if key not in self.histograms:
                    self.histograms[key] = []
                self.histograms[key].append(value)
            
            def _get_metric_key(self, name: str, labels: Optional[Dict[str, str]] = None) -> str:
                """生成指标的唯一键"""
                if labels:
                    labels_str = ",".join([f"{k}={v}" for k, v in sorted(labels.items())])
                    return f"{name}{{{labels_str}}}"
                return name
            
            def get_metrics_text(self) -> str:
                """获取Prometheus格式的指标文本"""
                lines = []
                
                # 输出计数器指标
                for key, value in self.counters.items():
                    lines.append(f"# TYPE {key} counter")
                    lines.append(f"{key} {value}")
                
                # 输出仪表指标
                for key, value in self.gauges.items():
                    lines.append(f"# TYPE {key} gauge")
                    lines.append(f"{key} {value}")
                
                # 输出直方图指标
                for key, values in self.histograms.items():
                    if values:
                        lines.append(f"# TYPE {key}_count counter")
                        lines.append(f"{key}_count {len(values)}")
                        lines.append(f"# TYPE {key}_sum counter")
                        lines.append(f"{key}_sum {sum(values)}")
                        lines.append(f"# TYPE {key}_bucket counter")
                        # 简单的分桶逻辑
                        buckets = [0.1, 0.5, 1.0, 2.0, 5.0, float('inf')]
                        for bucket in buckets:
                            count = len([v for v in values if v <= bucket])
                            lines.append(f"{key}_bucket{{le=\"{bucket}\"}} {count}")
                
                return "\n".join(lines)
        
        # 创建指标收集器
        collector = MetricsCollector()
        
        # 模拟API请求指标收集
        for _ in range(10):
            # 记录请求计数
            collector.increment_counter("http_requests_total", {"method": "GET", "endpoint": "/api/users", "status": "200"})
            
            # 记录请求处理时间
            processing_time = 0.1 + (time.time() % 0.5)  # 模拟0.1到0.6秒的处理时间
            collector.observe_histogram("http_request_duration_seconds", processing_time, {"method": "GET", "endpoint": "/api/users"})
            
            # 随机模拟一些错误
            import random
            if random.random() < 0.2:
                collector.increment_counter("http_requests_total", {"method": "GET", "endpoint": "/api/users", "status": "500"})
        
        # 记录一些系统指标
        collector.set_gauge("system_cpu_usage", 0.65)
        collector.set_gauge("system_memory_usage_bytes", 4294967296)
        collector.set_gauge("system_disk_usage_bytes", 107374182400)
        
        # 输出指标
        metrics_text = collector.get_metrics_text()
        print("Prometheus格式的指标:")
        print(metrics_text)
        
        # 保存到文件，供Prometheus抓取
        with open("metrics.txt", "w") as f:
            f.write(metrics_text)
        print("指标已保存到metrics.txt文件")


# ==============================================================
# CI/CD流水线配置生成示例
# ==============================================================

class CICDExample:
    """CI/CD流水线配置生成示例"""
    
    @staticmethod
    def generate_github_actions_workflow():
        """生成GitHub Actions工作流配置"""
        print("\n=== GitHub Actions工作流配置示例 ===")
        
        workflow_config = """name: CI/CD Pipeline

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.9'
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    - name: Run lint
      run: |
        pip install flake8
        flake8 .
    - name: Run tests
      run: |
        pip install pytest pytest-cov
        pytest tests/ --cov=myapp --cov-report=xml
    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v2
      with:
        token: ${{ secrets.CODECOV_TOKEN }}
    - name: Build and push Docker image
      if: github.ref == 'refs/heads/main'
      uses: docker/build-push-action@v2
      with:
        context: .
        push: true
        tags: mydockerhubusername/myapp:latest
  
  deploy:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    steps:
    - name: Deploy to Kubernetes
      uses: steebchen/kubectl@master
      with:
        config: ${{ secrets.KUBE_CONFIG }}
        command: set image deployment/myapp-deployment myapp=mydockerhubusername/myapp:latest
    - name: Verify deployment
      uses: steebchen/kubectl@master
      with:
        config: ${{ secrets.KUBE_CONFIG }}
        command: rollout status deployment/myapp-deployment
"""
        
        print(workflow_config)
        
        # 保存到文件
        with open(".github/workflows/ci-cd.yml", "w") as f:
            f.write(workflow_config)
        print("GitHub Actions工作流配置已保存到.github/workflows/ci-cd.yml")
    
    @staticmethod
    def generate_gitlab_ci_config():
        """生成GitLab CI配置"""
        print("\n=== GitLab CI配置示例 ===")
        
        gitlab_ci_config = """
# GitLab CI/CD配置文件
image: python:3.9-slim

stages:
  - lint
  - test
  - build
  - deploy

variables:
  DOCKER_HOST: tcp://docker:2376
  DOCKER_TLS_CERTDIR: "/certs"
  DOCKER_TLS_VERIFY: 1
  DOCKER_CERT_PATH: "$DOCKER_TLS_CERTDIR/client"
  CONTAINER_TEST_IMAGE: $CI_REGISTRY_IMAGE:$CI_COMMIT_REF_SLUG
  CONTAINER_RELEASE_IMAGE: $CI_REGISTRY_IMAGE:latest

lint:
  stage: lint
  script:
    - pip install flake8
    - flake8 .

.test_template:
  stage: test
  script:
    - pip install -r requirements.txt
    - pip install pytest pytest-cov
    - pytest tests/ --cov=myapp --cov-report=xml
  artifacts:
    reports:
      cobertura: coverage.xml

# 不同环境的测试
test-python39:
  extends: .test_template
  image: python:3.9-slim

test-python310:
  extends: .test_template
  image: python:3.10-slim

# 构建Docker镜像
build:
  stage: build
  image: docker:20.10
  services:
    - docker:20.10-dind
  script:
    - docker login -u $CI_REGISTRY_USER -p $CI_REGISTRY_PASSWORD $CI_REGISTRY
    - docker build -t $CONTAINER_TEST_IMAGE .
    - docker push $CONTAINER_TEST_IMAGE
  only:
    - main
    - merge_requests

# 部署到测试环境
deploy-staging:
  stage: deploy
  image: bitnami/kubectl:latest
  script:
    - kubectl config set-cluster k8s --server="$KUBE_URL" --insecure-skip-tls-verify=true
    - kubectl config set-credentials admin --token="$KUBE_TOKEN"
    - kubectl config set-context default --cluster=k8s --user=admin
    - kubectl config use-context default
    - kubectl set image deployment/myapp-deployment myapp=$CONTAINER_TEST_IMAGE -n staging
    - kubectl rollout status deployment/myapp-deployment -n staging
  environment:
    name: staging
  only:
    - main

# 部署到生产环境（需要手动触发）
deploy-production:
  stage: deploy
  image: bitnami/kubectl:latest
  script:
    - kubectl config set-cluster k8s --server="$KUBE_URL" --insecure-skip-tls-verify=true
    - kubectl config set-credentials admin --token="$KUBE_TOKEN"
    - kubectl config set-context default --cluster=k8s --user=admin
    - kubectl config use-context default
    - docker pull $CONTAINER_TEST_IMAGE
    - docker tag $CONTAINER_TEST_IMAGE $CONTAINER_RELEASE_IMAGE
    - docker push $CONTAINER_RELEASE_IMAGE
    - kubectl set image deployment/myapp-deployment myapp=$CONTAINER_RELEASE_IMAGE -n production
    - kubectl rollout status deployment/myapp-deployment -n production
  environment:
    name: production
  when: manual
  only:
    - main
"""
        
        print(gitlab_ci_config)
        
        # 保存到文件
        with open(".gitlab-ci.yml", "w") as f:
            f.write(gitlab_ci_config)
        print("GitLab CI配置已保存到.gitlab-ci.yml")


# ==============================================================
# Docker和Kubernetes配置生成示例
# ==============================================================

class DockerKubernetesExample:
    """Docker和Kubernetes配置生成示例"""
    
    @staticmethod
    def generate_docker_files():
        """生成Docker相关配置文件"""
        print("\n=== Docker配置文件示例 ===")
        
        # Dockerfile
        dockerfile = """# 使用官方Python基础镜像
FROM python:3.9-slim-buster

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 设置环境变量
ENV PYTHONUNBUFFERED=1
ENV PORT=8000

# 创建非root用户并切换
RUN useradd -m appuser
USER appuser

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
        
        print("Dockerfile:")
        print(dockerfile)
        
        # 保存到文件
        with open("Dockerfile", "w") as f:
            f.write(dockerfile)
        print("Dockerfile已保存")
        
        # .dockerignore文件
        dockerignore = """
# Python
__pycache__
*.py[cod]
*$py.class

# 虚拟环境
venv
.env
.venv
env/

# 依赖
*.egg-info/
build/
dist/

# IDE配置
.vscode/
.idea/
*.swp
*.swo
*~

# 日志
*.log
logs/

# 测试
.pytest_cache/
.coverage
coverage.xml

# Docker
.dockerignore
Dockerfile*
docker-compose*.yml
"""
        
        print("\n.dockerignore:")
        print(dockerignore)
        
        # 保存到文件
        with open(".dockerignore", "w") as f:
            f.write(dockerignore)
        print(".dockerignore已保存")
        
        # docker-compose.yml文件
        docker_compose = """version: '3'

services:
  app:
    build: .
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
    volumes:
      - .:/app
    ports:
      - "8000:8000"
    depends_on:
      - db
      - redis
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/mydb
      - REDIS_URL=redis://redis:6379/
      - SECRET_KEY=your-secret-key
  
  db:
    image: postgres:13
    volumes:
      - postgres_data:/var/lib/postgresql/data/
    environment:
      - POSTGRES_DB=mydb
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
    ports:
      - "5432:5432"
  
  redis:
    image: redis:6
    volumes:
      - redis_data:/data
    ports:
      - "6379:6379"
  
  prometheus:
    image: prom/prometheus:v2.30.3
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
    ports:
      - "9090:9090"
    depends_on:
      - app
  
  grafana:
    image: grafana/grafana:8.2.0
    volumes:
      - grafana_data:/var/lib/grafana
    ports:
      - "3000:3000"
    depends_on:
      - prometheus

volumes:
  postgres_data:
  redis_data:
  prometheus_data:
  grafana_data:
"""
        
        print("\ndocker-compose.yml:")
        print(docker_compose)
        
        # 保存到文件
        with open("docker-compose.yml", "w") as f:
            f.write(docker_compose)
        print("docker-compose.yml已保存")
    
    @staticmethod
    def generate_kubernetes_configs():
        """生成Kubernetes配置文件"""
        print("\n=== Kubernetes配置文件示例 ===")
        
        # Deployment配置
        deployment = """apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp-deployment
  labels:
    app: myapp
spec:
  replicas: 3
  selector:
    matchLabels:
      app: myapp
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 1
  template:
    metadata:
      labels:
        app: myapp
    spec:
      containers:
      - name: myapp
        image: myapp:latest
        imagePullPolicy: IfNotPresent
        ports:
        - containerPort: 8000
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 10
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 15
          periodSeconds: 20
        resources:
          requests:
            memory: "128Mi"
            cpu: "250m"
          limits:
            memory: "256Mi"
            cpu: "500m"
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: db-secret
              key: url
        - name: REDIS_URL
          valueFrom:
            configMapKeyRef:
              name: app-config
              key: redis-url
        - name: SECRET_KEY
          valueFrom:
            secretKeyRef:
              name: app-secret
              key: secret-key
"""
        
        print("deployment.yaml:")
        print(deployment)
        
        # 保存到文件
        with open("k8s/deployment.yaml", "w") as f:
            f.write(deployment)
        print("deployment.yaml已保存到k8s目录")
        
        # Service配置
        service = """apiVersion: v1
kind: Service
metadata:
  name: myapp-service
spec:
  selector:
    app: myapp
  ports:
  - port: 80
    targetPort: 8000
  type: ClusterIP
"""
        
        print("\nservice.yaml:")
        print(service)
        
        # 保存到文件
        with open("k8s/service.yaml", "w") as f:
            f.write(service)
        print("service.yaml已保存到k8s目录")
        
        # Ingress配置
        ingress = """apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: myapp-ingress
  annotations:
    kubernetes.io/ingress.class: nginx
    nginx.ingress.kubernetes.io/rewrite-target: /
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
    nginx.ingress.kubernetes.io/force-ssl-redirect: "true"
spec:
  tls:
  - hosts:
    - myapp.example.com
    secretName: myapp-tls
  rules:
  - host: myapp.example.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: myapp-service
            port:
              number: 80
"""
        
        print("\ningress.yaml:")
        print(ingress)
        
        # 保存到文件
        with open("k8s/ingress.yaml", "w") as f:
            f.write(ingress)
        print("ingress.yaml已保存到k8s目录")
        
        # ConfigMap配置
        config_map = """apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:
  redis-url: redis://redis:6379/
  log-level: INFO
  environment: production
"""
        
        print("\nconfigmap.yaml:")
        print(config_map)
        
        # 保存到文件
        with open("k8s/configmap.yaml", "w") as f:
            f.write(config_map)
        print("configmap.yaml已保存到k8s目录")
        
        # Secret配置
        secret = """apiVersion: v1
kind: Secret
metadata:
  name: app-secret
type: Opaque
stringData:
  secret-key: your-secret-key-here
"""
        
        print("\nsecret.yaml:")
        print(secret)
        
        # 保存到文件
        with open("k8s/secret.yaml", "w") as f:
            f.write(secret)
        print("secret.yaml已保存到k8s目录")
        
        # HorizontalPodAutoscaler配置
        hpa = """apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: myapp-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: myapp-deployment
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
"""
        
        print("\nhpa.yaml:")
        print(hpa)
        
        # 保存到文件
        with open("k8s/hpa.yaml", "w") as f:
            f.write(hpa)
        print("hpa.yaml已保存到k8s目录")


# ==============================================================
# 主函数和命令行接口
# ==============================================================

def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(description="企业级项目实战代码示例")
    
    # 创建子命令解析器
    subparsers = parser.add_subparsers(dest="command", help="可用命令")
    
    # 微服务示例子命令
    ms_parser = subparsers.add_parser("microservice", help="微服务架构相关示例")
    ms_group = ms_parser.add_mutually_exclusive_group()
    ms_group.add_argument("--service-discovery", action="store_true", help="运行服务发现示例")
    ms_group.add_argument("--circuit-breaker", action="store_true", help="运行熔断器模式示例")
    
    # 安全实践示例子命令
    sec_parser = subparsers.add_parser("security", help="企业级项目安全实践示例")
    sec_group = sec_parser.add_mutually_exclusive_group()
    sec_group.add_argument("--jwt", action="store_true", help="运行JWT令牌示例")
    sec_group.add_argument("--input-validation", action="store_true", help="运行输入验证示例")
    
    # 监控与日志示例子命令
    ml_parser = subparsers.add_parser("monitoring", help="监控与日志相关示例")
    ml_group = ml_parser.add_mutually_exclusive_group()
    ml_group.add_argument("--structured-logging", action="store_true", help="运行结构化日志示例")
    ml_group.add_argument("--metrics", action="store_true", help="运行指标收集示例")
    
    # CI/CD配置生成子命令
    cicd_parser = subparsers.add_parser("cicd", help="CI/CD配置生成示例")
    cicd_group = cicd_parser.add_mutually_exclusive_group()
    cicd_group.add_argument("--github-actions", action="store_true", help="生成GitHub Actions工作流配置")
    cicd_group.add_argument("--gitlab-ci", action="store_true", help="生成GitLab CI配置")
    
    # Docker和Kubernetes配置生成子命令
    dk_parser = subparsers.add_parser("docker-k8s", help="Docker和Kubernetes配置生成示例")
    dk_group = dk_parser.add_mutually_exclusive_group()
    dk_group.add_argument("--docker", action="store_true", help="生成Docker相关配置文件")
    dk_group.add_argument("--kubernetes", action="store_true", help="生成Kubernetes配置文件")
    
    # 运行所有示例
    subparsers.add_parser("all", help="运行所有示例")
    
    return parser.parse_args()

def main():
    """主函数"""
    args = parse_arguments()
    
    # 创建必要的目录
    os.makedirs(".github/workflows", exist_ok=True)
    os.makedirs("k8s", exist_ok=True)
    
    # 根据命令执行相应的示例
    if args.command == "microservice":
        if args.service_discovery:
            MicroserviceExample.service_discovery_example()
        elif args.circuit_breaker:
            MicroserviceExample.circuit_breaker_example()
        else:
            print("请指定微服务示例类型")
    elif args.command == "security":
        if args.jwt:
            SecurityExample.jwt_token_example()
        elif args.input_validation:
            SecurityExample.input_validation_example()
        else:
            print("请指定安全实践示例类型")
    elif args.command == "monitoring":
        if args.structured_logging:
            MonitoringLoggingExample.structured_logging_example()
        elif args.metrics:
            MonitoringLoggingExample.metrics_collection_example()
        else:
            print("请指定监控与日志示例类型")
    elif args.command == "cicd":
        if args.github_actions:
            CICDExample.generate_github_actions_workflow()
        elif args.gitlab_ci:
            CICDExample.generate_gitlab_ci_config()
        else:
            print("请指定CI/CD配置类型")
    elif args.command == "docker-k8s":
        if args.docker:
            DockerKubernetesExample.generate_docker_files()
        elif args.kubernetes:
            DockerKubernetesExample.generate_kubernetes_configs()
        else:
            print("请指定Docker/Kubernetes配置类型")
    elif args.command == "all":
        # 运行所有示例
        print("=== 运行所有企业级项目实战示例 ===")
        MicroserviceExample.service_discovery_example()
        MicroserviceExample.circuit_breaker_example()
        SecurityExample.jwt_token_example()
        SecurityExample.input_validation_example()
        MonitoringLoggingExample.structured_logging_example()
        MonitoringLoggingExample.metrics_collection_example()
        CICDExample.generate_github_actions_workflow()
        CICDExample.generate_gitlab_ci_config()
        DockerKubernetesExample.generate_docker_files()
        DockerKubernetesExample.generate_kubernetes_configs()
    else:
        # 显示帮助信息
        print("企业级项目实战代码示例\n")
        print("可用命令:")
        print("  microservice       微服务架构相关示例")
        print("  security           企业级项目安全实践示例")
        print("  monitoring         监控与日志相关示例")
        print("  cicd               CI/CD配置生成示例")
        print("  docker-k8s         Docker和Kubernetes配置生成示例")
        print("  all                运行所有示例")
        print("\n使用方法示例:")
        print("  python 03-enterprise_project_examples.py microservice --service-discovery")
        print("  python 03-enterprise_project_examples.py security --jwt")


if __name__ == "__main__":
    main()