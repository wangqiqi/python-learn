#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
魔法主题标题：正则表达式魔法咒语练习簿 - 字符串匹配的魔法世界

学习目标：
- 掌握正则表达式的基本语法和使用方法
- 理解Python中re模块的常用函数和功能
- 能够使用正则表达式解决实际的字符串处理问题
- 了解高级正则表达式技巧如贪婪匹配、预查等

学徒注意事项：
- 重点关注各种正则表达式语法和元字符的含义
- 练习时注意不同re函数的适用场景
- 可尝试创建自己的正则表达式来解决实际问题
- 在实际项目中注意正则表达式的效率和可读性
"""

import time
from importlib import import_module


# 🎭 炫酷的魔法加载动画
def show_magic_intro():
    """魔法开场动画"""
    spells = ["✨", "🔮", "🧙‍♂️", "📜", "🪄"]
    print("正在启动正则魔法引擎...")
    for i in range(5):
        print(f"{spells[i]} 正在加载魔法模块 {i+1}/5", end="\r")
        time.sleep(0.5)
    print("\n✅ 正则魔法引擎已完全启动！准备好施展你的咒语吧！\n")


# 🎊 魔法学习完成
def magic_completion():
    """魔法学习完成动画"""
    print("🎊 恭喜你！你已经成功掌握了正则表达式的魔法艺术！")
    print("🌟 现在你可以在字符串的海洋中自由探索，精准找到你想要的宝藏！")
    print("🧙‍♂️ 继续练习，你将成为一名真正的正则表达式大师！")
    time.sleep(1)

    # 炫酷的结束动画
    for i in range(5):
        print(f"{'✨' * (i+1)}", end="\r")
        time.sleep(0.5)
    print("✨✨✨✨✨")
    print("感谢使用正则表达式魔法练习簿！愿正则与你同在！🧙‍♂️")


# 🚀 主程序
def main():
    """主程序"""
    show_magic_intro()

    # 模块名称与功能的映射
    modules = {
        "1": {
            "name": "11-01-basic_regex_spells",
            "func": "basic_spells",
            "desc": "🌱 基础魔法咒语",
        },
        "2": {
            "name": "11-02-casting_regex_spells",
            "func": "casting_spells",
            "desc": "🚀 释放魔法",
        },
        "3": {
            "name": "11-03-practical_regex_spells",
            "func": "practical_spells",
            "desc": "💡 实用魔法咒语",
        },
        "4": {
            "name": "11-04-advanced_regex_spells",
            "func": "advanced_spells",
            "desc": "🔮 高级魔法技巧",
        },
        "5": {
            "name": "11-05-magic_challenge",
            "func": "magic_challenge",
            "desc": "🎮 魔法师的挑战任务",
        },
    }

    # 选择要学习的魔法章节
    while True:
        print("请选择你想要学习的魔法章节：")
        for key, module in modules.items():
            print(f"{key}. {module['desc']}")
        print("6. 🚪 退出魔法学院")

        choice = input("请输入你的选择 (1-6): ")

        if choice == "6":
            print("\n感谢光临正则魔法学院！下次再见！👋")
            magic_completion()
            break
        elif choice in modules:
            try:
                # 动态导入模块并调用函数
                mod = import_module(modules[choice]["name"])
                func = getattr(mod, modules[choice]["func"])
                func()
            except Exception as e:
                print(f"\n❌ 魔法施展失败！错误信息：{e}\n")
        else:
            print("\n❌ 无效的选择，请重新输入！\n")


if __name__ == "__main__":
    main()
