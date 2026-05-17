#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01-基础实践项目示例代码
本文件包含了实践阶段中基础实践项目的核心代码片段，涵盖：
1. 个人博客系统核心功能
2. 数据分析项目示例
3. 自动化工具开发示例
4. 爬虫项目示例
"""

import os
import sys
import json
import requests
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from bs4 import BeautifulSoup
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import argparse
import shutil
import re

# ============================================================
# 1. 个人博客系统核心功能
# ============================================================

def blog_system_example():
    """
    个人博客系统核心功能示例
    使用Flask框架的简化版本，实际项目中需要完整的Flask应用结构
    """
    print("\n=== 1. 个人博客系统核心功能 ===")
    
    # 以下代码是简化版，实际项目中应该按照Flask的项目结构组织代码
    
    # 数据模型示例
    class User:
        def __init__(self, user_id, username, email, password_hash):
            self.id = user_id
            self.username = username
            self.email = email
            self.password_hash = password_hash
            self.posts = []
        
        def __repr__(self):
            return f'<User {self.username}>'
    
    class Post:
        def __init__(self, post_id, title, content, author, created_at=None):
            self.id = post_id
            self.title = title
            self.content = content
            self.author = author
            self.created_at = created_at or datetime.utcnow()
        
        def __repr__(self):
            return f'<Post {self.title}>'
    
    # 模拟数据库操作
    class Database:
        def __init__(self):
            self.users = []
            self.posts = []
            self.user_id_counter = 1
            self.post_id_counter = 1
        
        def add_user(self, username, email, password_hash):
            user = User(self.user_id_counter, username, email, password_hash)
            self.users.append(user)
            self.user_id_counter += 1
            return user
        
        def add_post(self, title, content, author):
            post = Post(self.post_id_counter, title, content, author)
            self.posts.append(post)
            author.posts.append(post)
            self.post_id_counter += 1
            return post
        
        def get_all_posts(self):
            return sorted(self.posts, key=lambda p: p.created_at, reverse=True)
        
        def get_user_by_username(self, username):
            for user in self.users:
                if user.username == username:
                    return user
            return None
    
    # 创建模拟数据
    db = Database()
    admin = db.add_user('admin', 'admin@example.com', 'hashed_password')
    db.add_post('Python学习之旅', '这是我的第一篇博客文章，记录Python学习的点点滴滴...', admin)
    db.add_post('Flask框架入门', 'Flask是一个轻量级的Python Web框架，非常适合初学者...', admin)
    
    # 获取所有文章
    all_posts = db.get_all_posts()
    print(f"\n博客文章列表 ({len(all_posts)} 篇):")
    for post in all_posts:
        print(f"- {post.title} (作者: {post.author.username}, 时间: {post.created_at.strftime('%Y-%m-%d %H:%M:%S')})")
        print(f"  内容摘要: {post.content[:50]}...")

# ============================================================
# 2. 数据分析项目示例
# ============================================================

def data_analysis_example():
    """
    数据分析项目示例
    包括数据加载、清洗、分析和可视化
    """
    print("\n=== 2. 数据分析项目示例 ===")
    
    # 模拟数据创建
    print("\n创建模拟销售数据...")
    dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
    categories = ['电子产品', '服装', '食品', '图书', '家居']
    
    # 生成随机销售数据
    np.random.seed(42)  # 设置随机种子，保证结果可复现
    n = len(dates)
    data = {
        '日期': dates,
        '销售额': np.random.normal(1000, 300, n).round(2),
        '访问量': np.random.randint(500, 2000, n),
        '转化率': (np.random.normal(3, 1, n) / 100).round(4),
        '类别': np.random.choice(categories, n)
    }
    
    # 创建DataFrame
    df = pd.DataFrame(data)
    
    # 数据清洗示例
    print("\n数据清洗示例:")
    # 移除销售额为负数的记录
    df = df[df['销售额'] > 0]
    # 填充缺失值（如果有）
    df = df.fillna(0)
    print(f"清洗后的数据行数: {len(df)}")
    
    # 数据探索性分析
    print("\n数据基本统计信息:")
    print(df.describe())
    
    # 按月份汇总数据
    df['月份'] = df['日期'].dt.month
    monthly_sales = df.groupby('月份')['销售额'].sum()
    
    print("\n月度销售额汇总:")
    for month, sales in monthly_sales.items():
        print(f"{month}月: ¥{sales:,.2f}")
    
    # 按类别汇总数据
    category_sales = df.groupby('类别')['销售额'].sum()
    
    print("\n类别销售额汇总:")
    for category, sales in category_sales.items():
        print(f"{category}: ¥{sales:,.2f}")
    
    # 简单的数据可视化（注意：实际运行时需要matplotlib支持）
    print("\n提示: 在实际环境中，以下代码会生成可视化图表")
    
    # 月度销售额折线图
    # plt.figure(figsize=(10, 6))
    # monthly_sales.plot(kind='line', marker='o')
    # plt.title('2023年月度销售额')
    # plt.xlabel('月份')
    # plt.ylabel('销售额 (元)')
    # plt.grid(True)
    # plt.savefig('monthly_sales.png')
    # plt.close()
    # print("月度销售额图表已保存为 monthly_sales.png")
    
    # 类别销售额饼图
    # plt.figure(figsize=(8, 8))
    # category_sales.plot(kind='pie', autopct='%1.1f%%', startangle=90)
    # plt.title('2023年类别销售占比')
    # plt.ylabel('')
    # plt.savefig('category_sales.png')
    # plt.close()
    # print("类别销售占比图表已保存为 category_sales.png")

# ============================================================
# 3. 自动化工具开发示例
# ============================================================

def automation_tool_example():
    """
    自动化工具开发示例
    包括文件整理工具和邮件发送工具
    """
    print("\n=== 3. 自动化工具开发示例 ===")
    
    # 文件整理工具
    def organize_files(source_dir):
        """根据文件扩展名整理文件夹中的文件"""
        print(f"\n文件整理工具 - 整理目录: {source_dir}")
        
        # 定义文件类型和对应的目标文件夹
        file_categories = {
            '文档': ['.txt', '.doc', '.docx', '.pdf', '.xls', '.xlsx', '.ppt', '.pptx'],
            '图片': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
            '视频': ['.mp4', '.avi', '.mov', '.wmv', '.flv'],
            '音频': ['.mp3', '.wav', '.flac', '.aac'],
            '压缩文件': ['.zip', '.rar', '.7z', '.tar', '.gz'],
            '代码': ['.py', '.java', '.c', '.cpp', '.js', '.html', '.css']
        }
        
        # 创建目标文件夹
        for category in file_categories:
            target_dir = os.path.join(source_dir, category)
            os.makedirs(target_dir, exist_ok=True)
        
        # 遍历源目录中的文件
        try:
            files_moved = 0
            for filename in os.listdir(source_dir):
                file_path = os.path.join(source_dir, filename)
                
                # 跳过目录
                if os.path.isdir(file_path):
                    continue
                
                # 获取文件扩展名
                _, ext = os.path.splitext(filename)
                ext = ext.lower()
                
                # 查找对应的类别
                moved = False
                for category, extensions in file_categories.items():
                    if ext in extensions:
                        target_dir = os.path.join(source_dir, category)
                        target_path = os.path.join(target_dir, filename)
                        
                        # 如果目标文件已存在，添加数字后缀
                        counter = 1
                        base_filename, base_ext = os.path.splitext(filename)
                        while os.path.exists(target_path):
                            target_path = os.path.join(target_dir, f"{base_filename}_{counter}{base_ext}")
                            counter += 1
                        
                        # 移动文件
                        # 注意：实际运行时取消下面的注释行
                        # shutil.move(file_path, target_path)
                        files_moved += 1
                        moved = True
                        break
                
                if not moved:
                    # 无法分类的文件
                    others_dir = os.path.join(source_dir, '其他')
                    os.makedirs(others_dir, exist_ok=True)
                    # shutil.move(file_path, os.path.join(others_dir, filename))
                    files_moved += 1
            
            print(f"文件整理完成，共移动了 {files_moved} 个文件")
        except Exception as e:
            print(f"文件整理过程中出现错误: {e}")
    
    # 邮件发送工具
    def send_email(sender, password, recipients, subject, body):
        """发送电子邮件"""
        print(f"\n邮件发送工具 - 发送邮件给: {', '.join(recipients)}")
        
        # 创建邮件对象
        msg = MIMEMultipart()
        msg['From'] = sender
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        
        # 添加邮件正文
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        try:
            # 配置SMTP服务器（以Gmail为例）
            # 注意：实际运行时需要替换为真实的SMTP服务器和凭据
            # server = smtplib.SMTP('smtp.gmail.com', 587)
            # server.starttls()
            # server.login(sender, password)
            # text = msg.as_string()
            # server.sendmail(sender, recipients, text)
            # server.quit()
            print(f"邮件发送成功: {subject}")
        except Exception as e:
            print(f"邮件发送失败: {e}")
    
    # 运行文件整理工具示例
    organize_files('downloads')  # 假设下载文件夹名为'downloads'
    
    # 运行邮件发送工具示例
    send_email(
        'your_email@gmail.com',
        'your_password',
        ['recipient1@example.com', 'recipient2@example.com'],
        '自动化测试邮件',
        '这是一封由Python自动化工具发送的测试邮件。\n\n祝好！\n自动化工具'
    )

# ============================================================
# 4. 爬虫项目示例
# ============================================================

def web_crawler_example():
    """
    爬虫项目示例
    包括基础爬虫和数据存储
    """
    print("\n=== 4. 爬虫项目示例 ===")
    
    # 简单的网页爬虫
    def simple_crawler(url, output_file='crawled_data.json'):
        """爬取网页内容并保存为JSON文件"""
        print(f"\n开始爬取网页: {url}")
        
        try:
            # 设置请求头，模拟浏览器访问
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            # 发送请求
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()  # 如果状态码不是200，抛出异常
            
            # 解析网页内容
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 提取数据示例（以博客网页为例）
            # 注意：实际爬虫需要根据目标网站的结构进行调整
            title = soup.find('h1').text.strip() if soup.find('h1') else 'No title'
            
            # 提取所有段落文本
            paragraphs = []
            for p in soup.find_all('p'):
                text = p.text.strip()
                if text:
                    paragraphs.append(text)
            
            # 提取所有链接
            links = []
            for a in soup.find_all('a', href=True):
                href = a['href']
                # 转换相对链接为绝对链接
                if href.startswith('/'):
                    base_url = '/'.join(url.split('/')[:3])
                    href = base_url + href
                links.append({
                    'text': a.text.strip(),
                    'url': href
                })
            
            # 构建爬取结果数据
            crawled_data = {
                'url': url,
                'title': title,
                'paragraphs': paragraphs[:5],  # 只保存前5个段落
                'links_count': len(links),
                'crawled_at': datetime.utcnow().isoformat()
            }
            
            # 保存数据到JSON文件
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(crawled_data, f, ensure_ascii=False, indent=2)
            
            print(f"\n爬取成功！数据已保存到 {output_file}")
            print(f"- 标题: {title}")
            print(f"- 段落数: {len(paragraphs)}")
            print(f"- 链接数: {len(links)}")
            
        except requests.exceptions.RequestException as e:
            print(f"爬取过程中出现错误: {e}")
        except Exception as e:
            print(f"处理过程中出现错误: {e}")
    
    # 运行爬虫示例
    # 注意：实际运行时替换为真实的目标网站
    simple_crawler('https://example.com', 'example_com_data.json')
    
    # 反爬虫策略示例
    print("\n反爬虫策略示例:")
    print("1. 随机User-Agent：模拟不同的浏览器访问")
    print("2. IP代理池：轮换不同的IP地址")
    print("3. 请求间隔控制：避免过快的请求频率")
    print("4. 模拟真实用户行为：随机点击、滚动等")
    print("5. 验证码识别：使用OCR工具处理验证码")

# ============================================================
# 主函数：运行所有示例
# ============================================================

def main():
    """主函数，运行所有示例"""
    print("\n=============================")
    print("Python实践阶段基础项目示例")
    print("=============================")
    
    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(description='Python实践阶段基础项目示例')
    parser.add_argument('--example', type=str, help='指定要运行的示例: blog, data, automation, crawler, all')
    args = parser.parse_args()
    
    # 运行指定的示例
    if args.example == 'blog' or args.example == 'all':
        blog_system_example()
    
    if args.example == 'data' or args.example == 'all':
        data_analysis_example()
    
    if args.example == 'automation' or args.example == 'all':
        automation_tool_example()
    
    if args.example == 'crawler' or args.example == 'all':
        web_crawler_example()
    
    # 如果没有指定示例或指定了无效的示例，显示帮助信息
    if not args.example or args.example not in ['blog', 'data', 'automation', 'crawler', 'all']:
        parser.print_help()
        print("\n示例用法:")
        print("  python 01-basic_project_examples.py --example blog")
        print("  python 01-basic_project_examples.py --example all")
    
    print("\n=============================")
    print("示例运行完成")
    print("=============================")

if __name__ == '__main__':
    main()