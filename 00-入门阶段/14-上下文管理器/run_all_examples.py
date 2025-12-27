# -*- coding: utf-8 -*-
"""🧙‍♂️ 上下文管理器魔法 - 一键运行所有示例

学习目标：
- 便捷地体验完整的上下文管理器学习之旅
- 了解各个示例之间的逻辑关系和学习顺序
- 快速验证所有魔法示例的运行状态

学徒注意事项：
- 确保所有示例文件都在同一目录下
- 运行过程中可以按Ctrl+C中断
- 运行完毕后会自动清理测试文件
"""

import os
import sys
import time


# 🎭 炫酷的魔法加载动画
def magic_loading_animation():
    magic_symbols = ["✨", "🔮", "🧙‍♂️", "🧪", "📜", "🪄"]
    loading_text = "正在打开魔法管家学院..."

    print("\n" + "=" * 50)
    for i in range(len(loading_text)):
        print(
            f"\r{loading_text[:i+1]} {magic_symbols[i % len(magic_symbols)]}",
            end="",
            flush=True,
        )
        time.sleep(0.1)
    print("\n" + "=" * 50 + "\n")


# 🎬 魔法结束动画
def magic_ending_animation():
    print("\n" + "=" * 50)
    magic_symbols = ["✨", "🌟", "💫", "⚡", "🌈", "🦄"]
    ending_text = "恭喜你，魔法管家训练完成！"

    for i in range(len(ending_text)):
        print(
            f"\r{magic_symbols[i % len(magic_symbols)]} {ending_text[:i+1]}",
            end="",
            flush=True,
        )
        time.sleep(0.1)
    print("\n" + "=" * 50)


# 📚 运行单个示例文件
def run_example(filename):
    print(f"\n{'=' * 60}")
    print(f"🌟 正在运行: {filename}")
    print(f"{'=' * 60}")

    try:
        # 使用Python解释器运行示例文件
        os.system(f"python {filename}")
        print(f"✅ {filename} 运行完成！")
    except Exception as e:
        print(f"❌ 运行{filename}时发生错误: {e}")

    # 添加短暂延迟，让用户有时间阅读输出
    time.sleep(1.5)


# 🧙‍♂️ 主函数：运行所有示例
def run_all_examples():
    # 示例文件列表，按学习顺序排列
    example_files = [
        "14-01-basic_context_manager.py",
        "14-02-contextlib_basics.py",
        "14-03-advanced_examples.py",
        "14-04-contextlib_tools.py",
        "14-05-challenge_solutions.py",
        "14-06-integrated_application.py",
    ]

    # 运行每个示例
    for file in example_files:
        # 检查文件是否存在
        if os.path.exists(file):
            run_example(file)
        else:
            print(f"⚠️ 警告：文件 {file} 不存在！")


# 🧹 清理测试文件
def cleanup_magic_trails():
    print("\n🧹 正在清理魔法痕迹...")
    test_files = ["咒语大全.txt", "魔法生物图鉴.txt", "元素魔法入门.txt"]
    for file in test_files:
        try:
            os.remove(file)
            print(f"✅ 已移除测试文件: {file}")
        except:
            pass


# 🏁 主程序入口
if __name__ == "__main__":
    try:
        # 显示魔法加载动画
        magic_loading_animation()

        # 显示欢迎信息
        print("欢迎来到Python魔法学院的上下文管理器魔法课程！\n")
        print("在这个魔法课程中，你将学习到：")
        print("1. 📚 基础上下文管理器的创建和使用")
        print("2. ✨ 使用contextlib模块简化上下文管理器")
        print("3. 🚀 上下文管理器的高级应用场景")
        print("4. 🧰 contextlib提供的高级工具")
        print("5. 🎯 挑战任务的解答与实践")
        print("6. 🔮 综合应用多个上下文管理器\n")

        # 提示用户即将开始
        input("准备好开始魔法之旅了吗？按Enter键继续...\n")

        # 运行所有示例
        run_all_examples()

        # 显示完成信息
        print("\n🎉 恭喜你完成了所有上下文管理器魔法示例的学习！")
        print("🎓 你现在已经掌握了如何使用上下文管理器优雅地管理资源。")
        print("💡 记住：好的魔法师总是会妥善管理自己的魔法资源！")

    except KeyboardInterrupt:
        print("\n\n🛑 魔法学习被中断。")
    except Exception as e:
        print(f"\n\n❌ 发生魔法事故: {e}")
    finally:
        # 清理测试文件
        cleanup_magic_trails()

        # 显示魔法结束动画
        magic_ending_animation()

        # 提示用户按任意键退出
        input("按Enter键退出魔法管家学院...")
