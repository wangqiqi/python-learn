#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""魔法主题标题：初级魔法增强师 - 基础装饰器咒语

学习目标：
- 理解装饰器的基本概念和工作原理
- 掌握简单装饰器的编写方法
- 学会使用装饰器增强函数功能
- 了解带参数的装饰器和计时装饰器

学徒注意事项：
- 装饰器本质上是一个返回函数的函数
- 装饰器可以在不修改原函数代码的情况下增强其功能
- 装饰器的应用场景包括日志记录、性能计时、权限验证等
"""

import time
import sys

# 魔法开场动画
def show_magic_intro():
    """显示魔法学院的欢迎动画"""
    print("\n" + "="*50)
    print("🌟 欢迎来到装饰器魔法学院 🌟")
    print("🧙‍♂️ 初级魔法增强师训练课程 🧙‍♀️")
    print("="*50)
    
    for i in range(3):
        sys.stdout.write("\r正在准备魔法书... " + "✨"*(i+1))
        sys.stdout.flush()
        time.sleep(0.5)
    print("\n\n")

# 1. 最简单的魔法增强咒：装饰器基础
def magic_enhancer(spell):
    """最基础的魔法增强咒语，为任何魔法咒语添加前后效果
    
    参数:
        spell: 要增强的魔法咒语函数
    
    返回:
        magic_wrapper: 增强后的魔法咒语函数
    """
    def magic_wrapper():
        print("✨ 魔法咒语启动前：凝聚魔力...")
        spell()  # 执行原始魔法咒语
        print("✨ 魔法咒语完成后：魔力消散...")
    return magic_wrapper

@magic_enhancer
def fireball_spell():
    """一个简单的火球魔法
    
    功能:
        释放一个火球魔法咒语
    """
    print("🔥 释放火球术！")

# 2. 适应各种魔法参数的通用增强咒
def magic_logger(spell):
    """可以增强任何带有参数的魔法咒语，并记录魔法执行情况
    
    参数:
        spell: 要记录的魔法咒语函数
    
    返回:
        magic_wrapper: 带有记录功能的魔法咒语函数
    """
    def magic_wrapper(*args, **kwargs):
        print(f"📜 正在施展魔法：{spell.__name__}")
        print(f"💎 魔法参数：args={args}, kwargs={kwargs}")
        result = spell(*args, **kwargs)
        print(f"✨ 魔法结果：{result}")
        return result
    return magic_wrapper

@magic_logger
def lightning_bolt_spell(target, power=10):
    """释放闪电魔法
    
    参数:
        target: 魔法目标
        power: 魔法强度，默认值为10
    
    返回:
        str: 魔法施展结果
    """
    return f"⚡ 对{target}释放了强度为{power}的闪电魔法！"

@magic_logger
def heal_spell(target, health=20):
    """治疗魔法
    
    参数:
        target: 治疗目标
        health: 恢复的生命值，默认值为20
    
    返回:
        str: 魔法施展结果
    """
    return f"💖 为{target}恢复了{health}点生命值！"

# 3. 测量魔法咒语施展时间的计时器咒
def magic_timer(spell):
    """测量魔法咒语施展所需的时间
    
    参数:
        spell: 要计时的魔法咒语函数
    
    返回:
        magic_wrapper: 带有计时功能的魔法咒语函数
    """
    def magic_wrapper(*args, **kwargs):
        start_time = time.time()
        result = spell(*args, **kwargs)
        end_time = time.time()
        print(f"⏱️ 魔法{spell.__name__}施展耗时：{end_time - start_time:.6f}秒")
        return result
    return magic_wrapper

@magic_timer
def complex_alchemy_spell():
    """一个复杂的炼金术魔法，需要一些时间来完成
    
    功能:
        执行一个耗时的炼金术反应
    
    返回:
        str: 魔法施展结果
    """
    print("🧪 开始进行复杂的炼金术反应...")
    time.sleep(1)  # 模拟耗时的魔法过程
    return "✨ 炼金术魔法完成！"

# 测试基础装饰器效果
def test_basic_decorators():
    """测试所有基础装饰器的效果"""
    show_magic_intro()
    print("📜 第一章：初级魔法增强师 - 基础装饰器咒语\n")
    print("装饰器是Python中的高级魔法，它可以在不修改原函数代码的情况下，")
    print("为函数添加额外的功能。装饰器本质上是一个返回函数的函数！\n")
    
    # 测试基础装饰器效果
    print("[示例1] 基础装饰器效果：")
    fireball_spell()
    print("\n" + "-"*50 + "\n")
    
    # 测试支持任意参数的装饰器
    print("[示例2] 支持任意参数的装饰器：")
    result1 = lightning_bolt_spell("黑暗生物", power=25)
    print("="*40)
    result2 = heal_spell("受伤的骑士")
    print("\n" + "-"*50 + "\n")
    
    # 测试计时装饰器效果
    print("[示例3] 计时装饰器效果：")
    complex_alchemy_spell()
    print("\n" + "-"*50 + "\n")
    
    print("\n💡 装饰器的工作原理：\n")
    print("1. 装饰器接收一个函数作为参数\n")
    print("2. 在装饰器内部定义一个包装函数wrapper\n")
    print("3. wrapper函数可以添加额外的功能，并调用原函数\n")
    print("4. 装饰器返回wrapper函数\n")
    print("5. 当调用原函数名时，实际上是在调用装饰后的wrapper函数\n")
    
    print("\n🎉 基础装饰器模块学习完成！\n")
    
    # 简单的互动环节
    answer = input("装饰器本质上是什么类型的函数？(A. 返回函数的函数 B. 返回值的函数): ")
    if answer.lower() == 'a':
        print("✅ 回答正确！装饰器确实是返回函数的函数。")
    else:
        print("❌ 回答错误！装饰器是返回函数的函数。")
    
    input("\n按回车键继续学习下一模块...")
    
    # 清理屏幕
    print("\n"*10)

if __name__ == "__main__":
    show_magic_intro()
    test_basic_decorators()