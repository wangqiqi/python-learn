#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
魔法主题标题：魔法师的挑战任务 - 正则表达式综合实战

学习目标：
- 综合应用所学的正则表达式知识
- 能够使用正则表达式解决复杂的文本处理问题
- 学会组合使用不同的正则技巧完成任务
- 培养将正则表达式应用于实际项目的能力

学徒注意事项：
- 重点关注如何将所学知识应用到实际场景
- 练习分析文本结构并设计合适的正则表达式
- 注意处理各种边界情况和特殊字符
- 尝试优化正则表达式的效率和可读性
"""

import re

# 🎮 魔法师的挑战任务
def magic_challenge():
    """魔法师的挑战任务"""
    print("== 🎮 魔法师的挑战任务 ==")
    print("作为一名高级魔法师，你需要为魔法学院创建一个文本处理魔法工具！")
    
    # 示例文本
    example_text = """
联系我们:
邮箱: info@example.com, support@test.org
电话: 13812345678, 18687654321
网站: https://www.example.com, http://test.org/page

价格信息: 产品A 99元, 产品B 199.99元, 产品C 299元

  这段文本  有很多  多余的  空格   和	制表符  
"""
    
    print("\n📜 待处理的魔法卷轴内容：")
    print(example_text)
    
    # 实现各种魔法功能
    print("\n✨ 施展魔法中...\n")
    
    # 1. 提取文本中的所有电子邮件地址
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}"
    emails = re.findall(email_pattern, example_text)
    print(f"1. 🔍 提取到的魔法邮箱地址：{emails}")
    
    # 2. 提取文本中的所有手机号码
    phone_pattern = r"1[3-9]\\d{9}"
    phones = re.findall(phone_pattern, example_text)
    print(f"2. 📱 提取到的魔法通讯号码：{phones}")
    
    # 3. 提取文本中的所有URL
    url_pattern = r"https?://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._%+-]*)?"
    urls = re.findall(url_pattern, example_text)
    print(f"3. 🌐 提取到的魔法传送门地址：{urls}")
    
    # 4. 将文本中的所有数字替换为[数字]
    masked_text = re.sub(r"\\d+", "[数字]", example_text)
    print(f"4. 🔢 数字保护魔法后的文本：")
    print(masked_text)
    
    # 5. 将文本中的多余空格清理为单个空格
    cleaned_text = re.sub(r"\\s+", " ", example_text).strip()
    print(f"5. 🧹 整理魔法后的文本：")
    print(cleaned_text)
    
    print("\n✅ 魔法师的挑战任务完成！你已经掌握了正则表达式的强大魔力！\n")

if __name__ == "__main__":
    magic_challenge()