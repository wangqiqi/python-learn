#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""魔法主题标题：装饰器魔法学院 - 主入口文件

学习目标：
- 了解装饰器魔法学院的整体学习路径
- 掌握各个装饰器模块的内容概览
- 能够按顺序学习所有装饰器模块

学徒注意事项：
- 按照主程序引导的顺序学习，循序渐进掌握装饰器魔法
- 每个模块学习完毕后，可以通过按回车键继续下一个模块
- 完成所有模块后，将获得装饰器魔法师认证
"""

import sys
import time


# 魔法开场动画
def show_magic_intro():
    """显示魔法学院的欢迎动画"""
    print("\n" + "=" * 50)
    print("🌟 欢迎来到装饰器魔法学院 🌟")
    print("🧙‍♂️ 魔法师的函数增强艺术 🧙‍♀️")
    print("=" * 50)

    for i in range(3):
        sys.stdout.write("\r正在准备魔法书... " + "✨" * (i + 1))
        sys.stdout.flush()
        time.sleep(0.5)
    print("\n\n")


# 课程介绍
def show_course_intro():
    """展示装饰器魔法课程的介绍"""
    print("📜 装饰器魔法课程指南\n")
    print("在这个魔法课程中，你将学习如何运用装饰器这一强大的魔法工具，")
    print("为普通的函数赋予额外的能力，而无需修改函数本身的代码。\n")
    print("本课程包含以下几个学习模块：")
    print("1. 初级魔法增强师：基础装饰器咒语")
    print("2. 中级魔法符文师：高级装饰器咒语")
    print("3. 高级魔法记忆大师：实用装饰器咒语")
    print("4. 魔法学院的特殊课程：类装饰器与属性装饰器")
    print("5. 互动挑战：创建你自己的魔法装饰器！")
    print("6. 装饰器项目实战：装饰器在实际项目中的高级应用\n")

    input("按回车键开始你的魔法学习之旅...\n")


# 模块学习函数
def study_module(module_number, module_name, module_file):
    """
    学习指定的装饰器魔法模块

    参数:
        module_number: 模块编号
        module_name: 模块名称
        module_file: 模块文件名
    """
    print(f"\n{'='*50}")
    print(f"📚 开始学习模块 {module_number}: {module_name}")
    print(f"{'='*50}\n")

    # 动态导入模块
    try:
        module = __import__(module_file)
        # 调用模块中的主要测试函数
        if hasattr(module, "test_basic_decorators"):
            module.test_basic_decorators()
        elif hasattr(module, "test_advanced_decorators"):
            module.test_advanced_decorators()
        elif hasattr(module, "test_practical_decorators"):
            module.test_practical_decorators()
        elif hasattr(module, "test_class_decorators"):
            module.test_class_decorators()
        elif hasattr(module, "show_challenges"):
            module.show_challenges()
            module.challenge_1()
            module.challenge_2()
            module.challenge_3()
        elif hasattr(module, "main"):
            module.main()

        input("\n按回车键继续学习下一个模块...\n")

    except ImportError:
        print(f"❌ 无法加载模块 {module_file}，请确保文件存在且位于正确位置。")


# 魔法完成仪式
def magic_completion():
    """显示学习完成后的魔法仪式"""
    print("\n" + "=" * 50)
    print("🌟 恭喜你完成了装饰器魔法学院的全部课程！ 🌟")
    print(
        "🏆 你现在已经掌握了强大的装饰器魔法，可以为任何普通函数赋予神奇的能力！"
    )
    print("=" * 50)

    for i in range(3):
        sys.stdout.write("\r魔法书正在合上... " + "✨" * (3 - i))
        sys.stdout.flush()
        time.sleep(0.5)
    print("\n")


# 主函数
def main():
    """装饰器魔法学院主函数"""
    show_magic_intro()
    show_course_intro()

    # 按顺序学习各个模块
    modules = [
        ("1", "初级魔法增强师：基础装饰器咒语", "13-01-basic_decorators"),
        ("2", "中级魔法符文师：高级装饰器咒语", "13-02-advanced_decorators"),
        (
            "3",
            "高级魔法记忆大师：实用装饰器咒语",
            "13-03-practical_decorators",
        ),
        (
            "4",
            "魔法学院的特殊课程：类装饰器与属性装饰器",
            "13-04-class_decorators",
        ),
        (
            "5",
            "互动挑战：创建你自己的魔法装饰器！",
            "13-05-interactive_challenges",
        ),
        (
            "6",
            "装饰器项目实战：装饰器在实际项目中的高级应用",
            "13-06-decorator_project",
        ),
    ]

    for number, name, file in modules:
        study_module(number, name, file)

    magic_completion()


if __name__ == "__main__":
    main()
