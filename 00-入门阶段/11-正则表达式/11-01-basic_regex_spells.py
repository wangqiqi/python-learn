#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
魔法主题标题：基础魔法咒语 - 正则表达式语法入门

学习目标：
- 掌握正则表达式的基本语法和特殊字符含义
- 理解普通字符、元字符、字符类的使用方法
- 能够编写简单的正则表达式进行模式匹配
- 了解转义字符的作用和使用场景

学徒注意事项：
- 重点记忆常用的元字符和字符类简写
- 练习区分不同元字符的含义和用法
- 注意转义字符在处理特殊字符时的重要性
- 尝试用简单的正则表达式匹配日常文本模式
"""

import re

# 🔍 基础魔法咒语：正则表达式语法
def basic_spells():
    """基础魔法咒语展示"""
    print("== 🌱 基础魔法咒语展示 ==")
    
    # 1. 普通魔法符文
    print("\n1. 普通魔法符文：")
    pattern = "hello"
    text = "hello world"
    print(f"   咒语: {pattern}")
    print(f"   目标: '{text}'")
    print(f"   结果: {'匹配成功' if re.match(pattern, text) else '匹配失败'}")
    
    # 2. 特殊魔法符号（元字符）
    print("\n2. 特殊魔法符号（元字符）：")
    # 匹配任意单个字符
    pattern = "h.t"
    text = "hat"
    print(f"   咒语: {pattern} (匹配'h'后面跟任意字符再跟't')")
    print(f"   目标: '{text}'")
    print(f"   结果: {'匹配成功' if re.match(pattern, text) else '匹配失败'}")
    
    # 匹配0次或多次
    pattern = "ab*"
    text = "abb"
    print(f"\n   咒语: {pattern} (匹配'a'后面跟0个或多个'b')")
    print(f"   目标: '{text}'")
    print(f"   结果: {'匹配成功' if re.match(pattern, text) else '匹配失败'}")
    
    # 3. 快捷魔法咒语（字符类简写）
    print("\n3. 快捷魔法咒语（字符类简写）：")
    # 匹配数字
    pattern = "\\d+"
    text = "abc123def"
    result = re.findall(pattern, text)
    print(f"   咒语: {pattern} (匹配一个或多个数字)")
    print(f"   目标: '{text}'")
    print(f"   结果: 找到 {result}")
    
    # 匹配单词
    pattern = "\\w+"
    text = "Hello, world!"
    result = re.findall(pattern, text)
    print(f"\n   咒语: {pattern} (匹配单词字符)")
    print(f"   目标: '{text}'")
    print(f"   结果: 找到 {result}")
    
    # 4. 破除魔法的咒语（转义字符）
    print("\n4. 破除魔法的咒语（转义字符）：")
    pattern = "\\."
    text = "a.b"
    print(f"   咒语: {pattern} (匹配点号本身)")
    print(f"   目标: '{text}'")
    print(f"   结果: {'匹配成功' if re.search(pattern, text) else '匹配失败'}")
    
    print("\n📜 基础魔法咒语展示完毕！\n")

if __name__ == "__main__":
    basic_spells()