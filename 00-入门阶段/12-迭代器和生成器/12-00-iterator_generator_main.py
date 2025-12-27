# -*- coding: utf-8 -*-
"""
魔法主题标题：迭代器和生成器主程序 - Python数据流控制魔法导航

学习目标：
- 了解迭代器和生成器的基本概念
- 掌握迭代器的创建和使用方法
- 学习生成器函数和生成器表达式
- 掌握生成器的高级方法
- 理解迭代器和生成器在实际应用中的价值

学徒注意事项：
- 通过交互式菜单选择不同的魔法学习模块
- 每个模块专注于一个特定的迭代器或生成器知识点
- 尝试修改示例代码加深理解
- 完成每个模块的练习巩固所学内容
"""
import sys
import time
import importlib


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("# 🧙‍♂️ 魔法数据流：Python的迭代器与生成器咒语\n")
    print("# 正在加载魔法学院数据流动系...")
    print("# 正在初始化魔法晶体...")
    print("# 正在连接魔法网络...\n")

    # 魔法加载动画
    for i in range(10):
        time.sleep(0.1)
        sys.stdout.write(f"\r✨ 魔法加载中 {'▓' * i}{'░' * (10 - i)} {i*10}% ")
        sys.stdout.flush()
    print("\n✅ 魔法学院数据流动系已就绪！\n")

    print("# 📜 数据流动系魔法手册\n")
    print(
        "欢迎来到魔法学院的数据流动系！在这里，你将学习如何驾驭迭代器与生成器的强大魔法！\n"
    )
    print("迭代器和生成器是Python中处理数据流的强大工具，它们能够帮助你：")
    print("✅ 高效处理大量数据而不占用过多内存")
    print("✅ 创建惰性计算的数据流管道")
    print("✅ 简化代码并提高可读性")
    print("✅ 实现复杂的控制流\n")


# 魔法学习完成动画
def magic_completion():
    """展示魔法学习完成的动画"""
    print("\n# 正在关闭魔法学院数据流动系...")
    for i in range(10):
        time.sleep(0.1)
        sys.stdout.write(f"\r✨ 魔法卸载中 {'▓' * i}{'░' * (10 - i)} {i*10}% ")
        sys.stdout.flush()
    print("\n✅ 魔法学院数据流动系已关闭！")
    print(
        "\n🎉 恭喜你，年轻的魔法师！你已经掌握了Python世界中最强大的数据处理魔法——迭代器和生成器。"
    )
    print(
        "这些魔法将帮助你在处理大数据时节省记忆水晶能量，让你的魔法程序更加高效和优雅。"
    )
    print(
        "现在，你可以开始在你的魔法项目中施展这些强大的咒语了！继续加油，魔法世界的未来掌握在你的手中！ 💪"
    )


# 显示主菜单
def show_menu():
    """显示交互式学习菜单"""
    print("\n# 📚 魔法学习菜单")
    print("请选择你想要学习的魔法模块：")
    print("1. 🔮 基础迭代器魔法 - 了解迭代器的基本概念和使用方法")
    print("2. 🛠️ 自定义迭代器魔法 - 学习如何创建自己的迭代器")
    print("3. 📜 生成器函数魔法 - 掌握生成器函数的创建和使用")
    print("4. 💫 生成器表达式魔法 - 学习简洁的生成器表达式语法")
    print("5. 🔍 高级生成器方法魔法 - 探索生成器的高级特性")
    print("6. 🚀 迭代器和生成器实战应用 - 学习实际场景中的应用")
    print("0. 🚪 退出魔法学院")


# 加载并运行指定模块
def run_module(module_name):
    """动态加载并运行指定的学习模块"""
    try:
        module = importlib.import_module(module_name)
        print(f"\n✅ 成功加载 {module_name} 模块！")
        return True
    except ImportError as e:
        print(f"❌ 无法加载模块 {module_name}：{e}")
        return False


# 主程序函数
def main():
    """主程序入口，提供交互式学习体验"""
    # 显示魔法开场动画
    show_magic_intro()

    # 模块映射表
    modules = {
        "1": "12-01-basic_iterator",
        "2": "12-02-custom_iterator",
        "3": "12-03-generator_function",
        "4": "12-04-generator_expression",
        "5": "12-05-advanced_generator_methods",
        "6": "12-06-practical_applications",
        "0": None,
    }

    while True:
        # 显示菜单
        show_menu()

        # 获取用户选择
        choice = input("\n请输入你的选择 (0-6): ").strip()

        # 检查选择是否有效
        if choice not in modules:
            print("❌ 无效的选择，请重新输入！")
            continue

        # 处理退出选项
        if choice == "0":
            print("\n感谢你访问魔法学院数据流动系！期待你的下次光临！")
            magic_completion()
            break

        # 运行选中的模块
        module_name = modules[choice]
        print(f"\n✨ 正在准备 {module_name} 魔法...")
        run_module(module_name)

        # 询问用户是否继续
        continue_learning = (
            input("\n按Enter键返回主菜单，输入'q'退出: ").strip().lower()
        )
        if continue_learning == "q":
            print("\n感谢你访问魔法学院数据流动系！期待你的下次光临！")
            magic_completion()
            break


# 程序入口
if __name__ == "__main__":
    main()
