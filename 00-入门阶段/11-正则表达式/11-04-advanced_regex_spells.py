#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
魔法主题标题：高级魔法技巧 - 正则表达式进阶

学习目标：
- 掌握正则表达式的高级匹配技巧
- 理解贪婪匹配与非贪婪匹配的区别
- 学会使用预查功能增强正则表达式
- 了解正则表达式标志的作用和用法

学徒注意事项：
- 重点区分贪婪和非贪婪匹配的使用场景
- 练习编写包含预查的复杂正则表达式
- 注意不同标志对正则表达式行为的影响
- 尝试将高级技巧组合使用解决复杂匹配问题
"""

import re

# 🔮 高级魔法技巧
def advanced_spells():
    """高级魔法技巧展示"""
    print("== 🔮 高级魔法技巧 ==")
    
    # 1. 贪婪匹配与非贪婪匹配（贪心魔法与克制魔法）
    print("\n1. 贪婪匹配与非贪婪匹配")
    text = "<div>content1</div><div>content2</div>"
    
    # 贪婪匹配（贪心魔法）
    pattern_greedy = r"<div>.*</div>"
    result_greedy = re.search(pattern_greedy, text)
    print(f"   贪心魔法: {pattern_greedy}")
    if result_greedy:
        print(f"   结果: '{result_greedy.group()}'")
    
    # 非贪婪匹配（克制魔法）
    pattern_non_greedy = r"<div>.*?</div>"
    result_non_greedy = re.search(pattern_non_greedy, text)
    print(f"   克制魔法: {pattern_non_greedy}")
    if result_non_greedy:
        print(f"   结果: '{result_non_greedy.group()}'")
    
    # 2. 预查魔法（预见未来的魔法）
    print("\n2. 预查魔法（预见未来的魔法）")
    
    # 正向预查：匹配后面跟着"@example.com"的用户名
    text = "user1@example.com, user2@test.com, user3@example.com"
    pattern_positive = r"\\w+(?=@example\\.com)"  # 正向预查
    results_positive = re.findall(pattern_positive, text)
    print(f"   正向预查魔法: {pattern_positive}")
    print(f"   目标: '{text}'")
    print(f"   结果: 找到 {results_positive}")
    
    # 负向预查：匹配后面不跟着"@example.com"的用户名
    pattern_negative = r"\\w+(?!@example\\.com)@"  # 负向预查
    results_negative = re.findall(pattern_negative, text)
    results_negative = [r[:-1] for r in results_negative]  # 移除末尾的@
    print(f"   负向预查魔法: {pattern_negative}")
    print(f"   结果: 找到 {results_negative}")
    
    # 3. 魔法旗标（增强魔法的道具）
    print("\n3. 魔法旗标（增强魔法的道具）")
    
    # 忽略大小写（让魔法对大小写视而不见）
    text = "Hello World, hello python"
    pattern = r"hello"
    results_ignorecase = re.findall(pattern, text, re.IGNORECASE)
    print(f"   忽略大小写魔法旗标: re.IGNORECASE")
    print(f"   目标: '{text}'")
    print(f"   结果: 找到 {results_ignorecase}")
    
    # 多行模式（让魔法在每行都生效）
    text_multiline = "line 1\nline 2\nline 3"
    pattern_multiline = r"^line"
    results_multiline = re.findall(pattern_multiline, text_multiline, re.MULTILINE)
    print(f"\n   多行模式魔法旗标: re.MULTILINE")
    print(f"   目标: '{text_multiline}'")
    print(f"   结果: 找到 {results_multiline}")
    
    print("\n🧙‍♂️ 高级魔法技巧展示完毕！\n")

if __name__ == "__main__":
    advanced_spells()