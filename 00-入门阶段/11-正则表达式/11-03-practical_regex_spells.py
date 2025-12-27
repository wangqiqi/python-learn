#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
魔法主题标题：实用魔法咒语 - 正则表达式的实际应用

学习目标：
- 掌握正则表达式在实际场景中的应用
- 能够编写验证邮箱、电话号码的正则表达式
- 学会从文本中提取URL和清理文本格式
- 理解如何将正则表达式与函数结合解决实际问题

学徒注意事项：
- 重点学习不同验证场景的正则表达式编写方法
- 练习从复杂文本中提取有用信息
- 注意正则表达式在实际应用中的边界情况
- 尝试创建自己的实用正则表达式工具函数
"""

import re

# 💡 魔法师的实用咒语：正则表达式的实际应用
def practical_spells():
    """实用魔法咒语展示"""
    print("== 💡 魔法师的实用咒语 ==")
    
    # 1. 验证邮箱地址（身份验证魔法）
    print("\n1. 验证邮箱地址（身份验证魔法）")
    def validate_email(email):
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, email))
    
    emails = [
        "user@example.com",
        "user.name@example.co.uk",
        "user+tag@example.org",
        "user@",
        "@example.com",
        "user@.com"
    ]
    
    print("   测试邮箱地址：")
    for email in emails:
        status = "✅ 有效" if validate_email(email) else "❌ 无效"
        print(f"   {email}: {status}")
    
    # 2. 验证手机号码（通讯验证魔法）
    print("\n2. 验证手机号码（通讯验证魔法）")
    def validate_phone(phone):
        pattern = r"^1[3-9]\\d{9}$"
        return bool(re.match(pattern, phone))
    
    phones = [
        "13812345678",
        "18687654321",
        "12345678901",
        "1381234567",
        "138123456789"
    ]
    
    print("   测试手机号码：")
    for phone in phones:
        status = "✅ 有效" if validate_phone(phone) else "❌ 无效"
        print(f"   {phone}: {status}")
    
    # 3. 提取URL中的域名（定位魔法）
    print("\n3. 提取URL中的域名（定位魔法）")
    def extract_domain(url):
        pattern = r"https?://([a-zA-Z0-9.-]+)"
        result = re.search(pattern, url)
        if result:
            return result.group(1)
        else:
            return None
    
    urls = [
        "https://www.example.com",
        "http://subdomain.example.org/path",
        "https://example.co.uk:8080/page",
        "invalid-url"
    ]
    
    print("   提取域名：")
    for url in urls:
        domain = extract_domain(url)
        if domain:
            print(f"   {url} -> 域名: {domain}")
        else:
            print(f"   {url} -> 无法提取域名")
    
    # 4. 清理文本中的多余空格（整理魔法）
    print("\n4. 清理文本中的多余空格（整理魔法）")
    def clean_whitespace(text):
        text = re.sub(r"\\s+", " ", text)
        return text.strip()
    
    text = "  Hello   world!  \t How  are  you?  \n  I'm  fine.  "
    cleaned_text = clean_whitespace(text)
    print(f"   原始文本: '{text}'")
    print(f"   清理后: '{cleaned_text}'")
    
    print("\n🧙‍♂️ 实用魔法咒语展示完毕！\n")

if __name__ == "__main__":
    practical_spells()