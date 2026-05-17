#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Web开发基础代码示例

此文件包含Web开发基础中涉及的核心概念的代码示例：
1. HTTP请求示例
2. 数据库操作示例
3. ORM使用示例
"""

import requests
import sqlite3
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 设置随机种子，确保结果可重现
import random
random.seed(42)

# ======================================================
# 1. HTTP请求示例
# ======================================================
print("=" * 50)
print("1. HTTP请求示例")
print("=" * 50)

def make_http_requests():
    """演示不同类型的HTTP请求"""
    print("发送GET请求...")
    # 发送GET请求
    response = requests.get('https://httpbin.org/get')
    print(f"GET请求状态码: {response.status_code}")
    print(f"GET请求响应内容: {response.json()}\n")
    
    print("发送POST请求...")
    # 发送POST请求
    data = {'name': '张三', 'email': 'zhangsan@example.com'}
    response = requests.post('https://httpbin.org/post', data=data)
    print(f"POST请求状态码: {response.status_code}")
    print(f"POST请求响应内容: {response.json()}\n")
    
    print("发送PUT请求...")
    # 发送PUT请求
    data = {'name': '李四', 'email': 'lisi@example.com'}
    response = requests.put('https://httpbin.org/put', data=data)
    print(f"PUT请求状态码: {response.status_code}")
    print(f"PUT请求响应内容: {response.json()}\n")
    
    print("发送DELETE请求...")
    # 发送DELETE请求
    response = requests.delete('https://httpbin.org/delete')
    print(f"DELETE请求状态码: {response.status_code}")
    print(f"DELETE请求响应内容: {response.json()}\n")
    
    print("发送带参数的GET请求...")
    # 发送带参数的GET请求
    params = {'q': 'Python Web开发', 'page': 1}
    response = requests.get('https://httpbin.org/get', params=params)
    print(f"带参数的GET请求URL: {response.url}")
    print(f"带参数的GET请求响应内容: {response.json()}\n")
    
    print("发送带头部信息的请求...")
    # 发送带头部信息的请求
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    response = requests.get('https://httpbin.org/headers', headers=headers)
    print(f"带头部信息的请求响应内容: {response.json()}")

# ======================================================
# 2. 数据库操作示例（使用SQLite）
# ======================================================
print("\n" + "=" * 50)
print("2. 数据库操作示例（使用SQLite）")
print("=" * 50)

def sqlite_operations():
    """演示SQLite数据库的基本操作"""
    # 连接到SQLite数据库
    # 如果数据库文件不存在，会自动创建
    conn = sqlite3.connect('example.db')
    
    # 创建一个游标对象
    cursor = conn.cursor()
    
    # 创建表
    print("创建users表...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    ''')
    
    # 插入数据
    print("插入用户数据...")
    users = [
        ('张三', 'zhangsan@example.com', 'password123'),
        ('李四', 'lisi@example.com', 'password456'),
        ('王五', 'wangwu@example.com', 'password789')
    ]
    
    # 先清空表，避免重复插入
    cursor.execute('DELETE FROM users')
    
    # 插入多条数据
    cursor.executemany('INSERT INTO users (name, email, password) VALUES (?, ?, ?)', users)
    
    # 提交事务
    conn.commit()
    
    # 查询数据
    print("查询所有用户数据...")
    cursor.execute('SELECT * FROM users')
    all_users = cursor.fetchall()
    for user in all_users:
        print(f"ID: {user[0]}, 姓名: {user[1]}, 邮箱: {user[2]}")
    
    # 条件查询
    print("\n条件查询（姓名为张三的用户）...")
    cursor.execute('SELECT * FROM users WHERE name = ?', ('张三',))
    zhangsan = cursor.fetchone()
    print(f"ID: {zhangsan[0]}, 姓名: {zhangsan[1]}, 邮箱: {zhangsan[2]}")
    
    # 更新数据
    print("\n更新用户数据（将张三的邮箱改为new_zhangsan@example.com）...")
    cursor.execute('UPDATE users SET email = ? WHERE name = ?', ('new_zhangsan@example.com', '张三'))
    conn.commit()
    
    # 验证更新结果
    cursor.execute('SELECT * FROM users WHERE name = ?', ('张三',))
    updated_user = cursor.fetchone()
    print(f"更新后的用户信息: ID: {updated_user[0]}, 姓名: {updated_user[1]}, 邮箱: {updated_user[2]}")
    
    # 删除数据
    print("\n删除用户数据（删除王五）...")
    cursor.execute('DELETE FROM users WHERE name = ?', ('王五',))
    conn.commit()
    
    # 验证删除结果
    cursor.execute('SELECT * FROM users')
    remaining_users = cursor.fetchall()
    print("删除后的所有用户数据:")
    for user in remaining_users:
        print(f"ID: {user[0]}, 姓名: {user[1]}, 邮箱: {user[2]}")
    
    # 关闭游标和连接
    cursor.close()
    conn.close()

# ======================================================
# 3. ORM使用示例（使用SQLAlchemy）
# ======================================================
print("\n" + "=" * 50)
print("3. ORM使用示例（使用SQLAlchemy）")
print("=" * 50)

def sqlalchemy_orm_example():
    """演示SQLAlchemy ORM的基本使用"""
    # 创建数据库引擎
    engine = create_engine('sqlite:///orm_example.db', echo=True)  # echo=True会打印SQL语句
    
    # 创建基类
    Base = declarative_base()
    
    # 定义User模型
    class User(Base):
        __tablename__ = 'users'
        
        id = Column(Integer, primary_key=True)
        name = Column(String(100), nullable=False)
        email = Column(String(100), nullable=False, unique=True)
        password = Column(String(100), nullable=False)
        
        def __repr__(self):
            return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"
    
    # 创建所有表
    print("创建表...")
    Base.metadata.create_all(engine)
    
    # 创建会话
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # 添加新用户
    print("添加新用户...")
    user1 = User(name='张三', email='zhangsan@example.com', password='password123')
    user2 = User(name='李四', email='lisi@example.com', password='password456')
    user3 = User(name='王五', email='wangwu@example.com', password='password789')
    
    session.add_all([user1, user2, user3])
    session.commit()
    
    # 查询用户
    print("\n查询所有用户...")
    users = session.query(User).all()
    for user in users:
        print(user)
    
    # 条件查询
    print("\n条件查询（姓名为张三的用户）...")
    zhangsan = session.query(User).filter_by(name='张三').first()
    print(f"查询结果: {zhangsan}")
    
    # 模糊查询
    print("\n模糊查询（姓名包含'张'的用户）...")
    users_with_zhang = session.query(User).filter(User.name.like('%张%')).all()
    for user in users_with_zhang:
        print(user)
    
    # 更新用户
    print("\n更新用户数据（将张三的邮箱改为new_zhangsan@example.com）...")
    zhangsan.email = 'new_zhangsan@example.com'
    session.commit()
    print(f"更新后的用户信息: {session.query(User).filter_by(name='张三').first()}")
    
    # 删除用户
    print("\n删除用户数据（删除王五）...")
    session.delete(user3)
    session.commit()
    
    # 验证删除结果
    print("\n删除后的所有用户:")
    remaining_users = session.query(User).all()
    for user in remaining_users:
        print(user)
    
    # 关闭会话
    session.close()

# ======================================================
# 4. 模拟RESTful API调用
# ======================================================
print("\n" + "=" * 50)
print("4. 模拟RESTful API调用")
print("=" * 50)

def mock_restful_api_calls():
    """模拟RESTful API调用"""
    print("模拟获取所有用户（GET /api/users）...")
    response = requests.get('https://httpbin.org/get')
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.json()}\n")
    
    print("模拟创建用户（POST /api/users）...")
    user_data = {
        "name": "赵六",
        "email": "zhaoliu@example.com",
        "password": "password123"
    }
    response = requests.post('https://httpbin.org/post', json=user_data)
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.json()}\n")
    
    print("模拟获取单个用户（GET /api/users/1）...")
    response = requests.get('https://httpbin.org/get?id=1')
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.json()}\n")
    
    print("模拟更新用户（PUT /api/users/1）...")
    updated_data = {
        "name": "赵六更新后",
        "email": "zhaoliu_updated@example.com"
    }
    response = requests.put('https://httpbin.org/put', json=updated_data)
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.json()}\n")
    
    print("模拟删除用户（DELETE /api/users/1）...")
    response = requests.delete('https://httpbin.org/delete?id=1')
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.json()}")

# 执行示例
if __name__ == "__main__":
    # 执行HTTP请求示例
    try:
        make_http_requests()
    except Exception as e:
        print(f"HTTP请求示例执行出错: {e}")
    
    # 执行SQLite数据库操作示例
    try:
        sqlite_operations()
    except Exception as e:
        print(f"SQLite数据库操作示例执行出错: {e}")
    
    # 执行SQLAlchemy ORM示例
    try:
        sqlalchemy_orm_example()
    except Exception as e:
        print(f"SQLAlchemy ORM示例执行出错: {e}")
    
    # 执行模拟RESTful API调用
    try:
        mock_restful_api_calls()
    except Exception as e:
        print(f"模拟RESTful API调用执行出错: {e}")
    
    print("\nWeb开发基础代码示例执行完毕！")