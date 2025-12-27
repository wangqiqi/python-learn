# -*- coding: utf-8 -*-
"""
魔法主题标题：模块与包管理 - Python的魔法书库系统

学习目标：
- 了解模块与包管理的整体学习路径
- 掌握模块与包的核心概念和重要性
- 能够通过主程序导航学习各个模块内容

学徒注意事项：
- 按照学习路径逐步掌握模块与包的相关知识
- 重点关注各个文件中展示的核心概念
- 完成每个文件中的练习和示例
"""
import time
import os
import subprocess

# 魔法开场动画
def show_magic_intro():
    """展示魔法学院开场动画"""
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    print("📚 欢迎来到Python魔法书库系统！")
    print("🧙‍♂️ 今天，我们将学习如何创建和管理魔法卷轴与魔法书！")
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨\n")
    
    # 炫酷的加载动画
    for i in range(3):
        print("🌟 " * (i+1) + "正在注入魔力" + "..." * (i+1))
        time.sleep(0.5)
    
    print("\n✨ 魔法书库系统已激活！让我们开始探索模块与包的神奇世界吧！\n")

# 魔法结束语
def magic_completion():
    """展示学习完成的魔法结束语"""
    print("\n✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    print("🏆 恭喜你完成了模块与包管理的学习！")
    print("🧙‍♂️ 现在你已经掌握了Python代码组织的核心技能！")
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨\n")

def main():
    """主程序逻辑"""
    show_magic_intro()
    
    # 模块映射表
    modules = {
        "1": ("魔法卷轴基础", "10-01-module_basic.py"),
        "2": ("魔法卷轴的四种导入方式", "10-02-import_methods.py"),
        "3": ("魔法书（包）的创建与管理", "10-03-package_management.py"),
        "4": ("Python魔法商店（包安装与管理）", "10-04-package_installation.py"),
        "5": ("高级魔法特性", "10-05-advanced_module_features.py"),
        "6": ("工具模块演示", "magic_tools.py")
    }
    
    while True:
        print("🔮 魔法学习路径导航：\n")
        
        # 显示菜单
        for key, (title, _) in modules.items():
            print(f"📜 {key}. {title}")
        
        print("📜 0. 退出魔法书库")
        
        # 获取用户选择
        choice = input("\n请输入你想要学习的魔法章节编号 (0-6): ")
        
        if choice == "0":
            print("\n🧙‍♂️ 感谢访问Python魔法书库系统！期待下次再见！")
            break
        elif choice in modules:
            title, filename = modules[choice]
            print(f"\n🌟 正在打开《{title}》...\n")
            
            # 运行对应的模块
            try:
                # 在Windows环境中使用start命令可以打开文件在默认程序中
                if os.name == 'nt':  # Windows系统
                    subprocess.Popen(['start', filename], shell=True)
                else:  # macOS或Linux系统
                    subprocess.Popen(['open', filename])
                print(f"📜 已打开文件: {filename}")
            except Exception as e:
                print(f"⚠️ 无法打开文件: {e}")
            
            # 询问用户是否继续
            input("\n按Enter键继续浏览其他魔法章节...")
        else:
            print("❌ 无效的选择！请输入0-6之间的数字。")
            time.sleep(1)
        
        print("\n" + "-" * 50 + "\n")
    
    magic_completion()

if __name__ == "__main__":
    main()