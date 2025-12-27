#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
魔法主题标题：释放魔法 - Python正则表达式函数应用

学习目标：
- 掌握Python中re模块的常用函数
- 理解不同正则函数的适用场景和用法
- 能够使用正则表达式进行匹配、搜索、替换和分割操作
- 了解匹配对象的属性和方法

学徒注意事项：
- 重点区分match()和search()的不同之处
- 练习使用findall()提取文本中的所有匹配项
- 掌握sub()进行文本替换的技巧
- 注意匹配对象提供的额外信息和功能
"""

import re


# 🚀 释放魔法：Python中使用正则表达式
def casting_spells():
    """释放正则魔法"""
    print("== 🚀 释放正则魔法 ==")

    # 1. re.match()魔法：从头开始的匹配
    print("\n1. re.match()魔法：从头开始的匹配")
    pattern = "hello"
    text1 = "hello world"
    text2 = "world hello"
    print(f"   咒语: {pattern}")
    print(
        f"   目标1: '{text1}' -> {'匹配成功' if re.match(pattern, text1) else '匹配失败'}"
    )
    print(
        f"   目标2: '{text2}' -> {'匹配成功' if re.match(pattern, text2) else '匹配失败'}"
    )

    # 2. re.search()魔法：全字符串搜索
    print("\n2. re.search()魔法：全字符串搜索")
    pattern = "world"
    text = "hello world hello"
    result = re.search(pattern, text)
    print(f"   咒语: {pattern}")
    print(f"   目标: '{text}'")
    if result:
        print(f"   结果: 匹配成功！位置: {result.span()}")
    else:
        print("   结果: 匹配失败！")

    # 3. re.findall()魔法：找出所有宝藏
    print("\n3. re.findall()魔法：找出所有宝藏")
    pattern = "\\d+"
    text = "I have 2 apples and 5 oranges."
    result = re.findall(pattern, text)
    print(f"   咒语: {pattern} (寻找所有数字)")
    print(f"   目标: '{text}'")
    print(f"   结果: 找到宝藏 {result}")

    # 4. re.sub()魔法：替换变形术
    print("\n4. re.sub()魔法：替换变形术")
    pattern = "\\d+"
    replacement = "NUM"
    text = "I have 2 apples and 5 oranges."
    result = re.sub(pattern, replacement, text)
    print(f"   咒语: 将{pattern}替换为'{replacement}'")
    print(f"   目标: '{text}'")
    print(f"   结果: 变形后 '{result}'")

    # 5. re.split()魔法：分割魔法
    print("\n5. re.split()魔法：分割魔法")
    pattern = "\\d+"
    text = "a1b2c3d4e"
    result = re.split(pattern, text)
    print(f"   咒语: 以{pattern}为分隔符")
    print(f"   目标: '{text}'")
    print(f"   结果: 分割后 {result}")

    # 6. 魔法匹配对象的秘密
    print("\n6. 魔法匹配对象的秘密")
    pattern = "(\\d+)([a-zA-Z]+)"
    text = "abc123def456ghi"
    result = re.search(pattern, text)
    print(f"   咒语: {pattern} (带分组的魔法)")
    print(f"   目标: '{text}'")
    if result:
        print(f"   完整匹配: '{result.group()}'")
        print(f"   第一个分组: '{result.group(1)}'")
        print(f"   第二个分组: '{result.group(2)}'")
        print(f"   匹配位置: {result.span()}")

    print("\n✨ 魔法释放成功！\n")


if __name__ == "__main__":
    casting_spells()
