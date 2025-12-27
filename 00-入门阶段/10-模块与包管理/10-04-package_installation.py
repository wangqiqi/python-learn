# -*- coding: utf-8 -*-
"""
魔法主题标题：魔法学院的魔法商店 - Python包的安装与管理

学习目标：
- 掌握使用pip工具安装、更新和卸载Python包的基本方法
- 理解requirements.txt文件的作用和创建方法
- 学会使用虚拟环境隔离不同项目的依赖

学徒注意事项：
- 重点关注pip命令的各种用法和参数
- 练习时注意虚拟环境的创建和激活方法
- 可尝试在自己的项目中使用requirements.txt管理依赖
"""
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到霍格沃茨魔法学院的魔法商店！\n")
    print(
        "🧙‍♂️ 今天我们将学习如何在Python世界中购买（安装）和管理魔法道具（包）！\n"
    )

    # 炫酷的加载动画
    for i in range(3):
        print("🌟 " * (i + 1) + "正在注入魔力" + "..." * (i + 1))
        time.sleep(0.5)

    print("\n✨ 魔法商店已开业！让我们开始学习包的安装与管理吧！\n")


show_magic_intro()


# 添加延迟的打印函数
def print_with_delay(text, delay=0.5):
    print(text)
    time.sleep(delay)


print_with_delay("\n🔮 Python魔法商店：包的安装与管理\n")

# =======================================================
# 📜 Python魔法商店：pip工具
# =======================================================
print_with_delay("\n📜 Python魔法商店：pip工具")
print_with_delay(
    "pip是Python的包管理器，就像魔法世界的商店店员，帮助我们获取各种魔法道具！\n"
)

# =======================================================
# 📜 基本的pip魔法咒语
# =======================================================
print_with_delay("\n📜 基本的pip魔法咒语")
print_with_delay("\n安装新的魔法道具（包）：")
print_with_delay("  pip install package_name")
print_with_delay("  例如：pip install numpy  # 安装numpy魔法库\n")

print_with_delay("安装特定版本的魔法道具：")
print_with_delay("  pip install package_name==version")
print_with_delay("  例如：pip install numpy==1.21.0\n")

print_with_delay("更新魔法道具：")
print_with_delay("  pip install --upgrade package_name\n")

print_with_delay("查看已安装的魔法道具：")
print_with_delay("  pip list\n")

print_with_delay("查看特定魔法道具的信息：")
print_with_delay("  pip show package_name\n")

print_with_delay("卸载不需要的魔法道具：")
print_with_delay("  pip uninstall package_name\n")

# =======================================================
# 📜 魔法道具清单：requirements.txt
# =======================================================
print_with_delay("\n📜 魔法道具清单：requirements.txt")
print_with_delay(
    "在魔法项目中，我们可以创建一个requirements.txt文件来记录所有需要的魔法道具！\n"
)

# 展示requirements.txt示例
print_with_delay("requirements.txt 示例：")
print_with_delay("numpy==1.21.0")
print_with_delay("pandas==1.3.0")
print_with_delay("matplotlib==3.4.2")
print_with_delay("requests==2.26.0\n")

print_with_delay("安装requirements.txt中的所有魔法道具：")
print_with_delay("  pip install -r requirements.txt\n")

# =======================================================
# 📜 魔法环境隔离：虚拟环境
# =======================================================
print_with_delay("\n📜 魔法环境隔离：虚拟环境")
print_with_delay(
    "虚拟环境就像不同的魔法空间，让我们可以在不同项目中使用不同版本的魔法道具！\n"
)

# 展示虚拟环境的创建和使用
print_with_delay("创建虚拟魔法空间：")
print_with_delay("  python -m venv myenv  # 创建名为myenv的虚拟环境\n")

print_with_delay("激活虚拟魔法空间（Windows）：")
print_with_delay("  myenv\Scripts\activate\n")

print_with_delay("激活虚拟魔法空间（macOS/Linux）：")
print_with_delay("  source myenv/bin/activate\n")

print_with_delay("退出虚拟魔法空间：")
print_with_delay("  deactivate\n")

# =======================================================
# 🧠 魔法小贴士：pip的高级用法
# =======================================================
print_with_delay("\n🧠 魔法小贴士：pip的高级用法")
print_with_delay("\n从指定源安装魔法道具（国内镜像源）：")
print_with_delay(
    "  pip install package_name -i https://pypi.tuna.tsinghua.edu.cn/simple\n"
)

print_with_delay("导出当前环境的魔法道具清单：")
print_with_delay("  pip freeze > requirements.txt\n")

print_with_delay("搜索可用的魔法道具：")
print_with_delay("  pip search package_name\n")

print_with_delay("\n🎉 恭喜你掌握了魔法商店（pip）的使用方法！\n")

print_with_delay(
    "🧙‍♂️ 记住：合理使用pip和虚拟环境可以让你的Python魔法项目更加稳定和可维护！"
)
