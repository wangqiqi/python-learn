# -*- coding: utf-8 -*-
"""
魔法主题标题：魔法学院的高级卷轴 - 模块的搜索路径与高级特性

学习目标：
- 理解Python模块搜索路径的概念和工作原理
- 掌握修改模块搜索路径的方法
- 了解创建可分发Python包的基本步骤

学徒注意事项：
- 重点关注模块搜索路径的优先级和修改方法
- 练习时注意setup.py文件的配置和使用
- 可尝试创建一个简单的可分发Python包
"""
import sys
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到霍格沃茨魔法学院的高级魔法课堂！\n")
    print("🧙‍♂️ 今天我们将学习模块的高级魔法特性！\n")

    # 炫酷的加载动画
    for i in range(3):
        print("🌟 " * (i + 1) + "正在注入魔力" + "..." * (i + 1))
        time.sleep(0.5)

    print("\n✨ 高级魔法能量已激活！让我们开始探索模块的高级特性吧！\n")


show_magic_intro()


# 添加延迟的打印函数
def print_with_delay(text, delay=0.5):
    print(text)
    time.sleep(delay)


print_with_delay("\n🔮 模块的搜索路径与高级特性\n")

# =======================================================
# 📜 魔法搜索路径：Python如何找到魔法卷轴
# =======================================================
print_with_delay("\n📜 魔法搜索路径：Python如何找到魔法卷轴")
print_with_delay(
    "当你施展导入魔法时，Python会按照特定的顺序在多个地方寻找魔法卷轴！\n"
)

# 显示当前的模块搜索路径
print_with_delay("\n当前的魔法搜索路径：")
for path in sys.path:
    print_with_delay(f"  - {path}")
print_with_delay("")

print_with_delay("Python搜索魔法卷轴的顺序：")
print_with_delay("1. 当前魔法工作目录")
print_with_delay("2. PYTHONPATH环境变量中指定的魔法路径")
print_with_delay("3. Python标准魔法库路径")
print_with_delay("4. 任何.pth文件中指定的魔法路径")
print_with_delay("5. 第三方魔法库（site-packages目录）\n")

# =======================================================
# 📜 修改魔法搜索路径
# =======================================================
print_with_delay("\n📜 修改魔法搜索路径")
print_with_delay(
    "我们可以临时添加新的魔法搜索路径，让Python找到更多的魔法卷轴！\n"
)

print_with_delay("\n添加新的魔法搜索路径：")
print_with_delay("import sys")
print_with_delay("sys.path.append('path/to/magic/spells')\n")

print_with_delay("\n插入新的魔法搜索路径到最前面：")
print_with_delay("import sys")
print_with_delay("sys.path.insert(0, 'path/to/magic/spells')\n")

print_with_delay("注意：这种修改只在当前魔法会话中有效！\n")

# =======================================================
# 📜 创建可分发的魔法书：打包与发布
# =======================================================
print_with_delay("\n📜 创建可分发的魔法书：打包与发布")
print_with_delay(
    "如果你创造了强大的魔法，你可以将它们打包并发布到Python魔法商店（PyPI）！\n"
)

# 展示典型的Python包结构
print_with_delay("\n可分发魔法书的典型结构：")
print_with_delay("my_magic_package/")
print_with_delay("  ├── my_magic_package/   # 主包目录")
print_with_delay("  │   ├── __init__.py")
print_with_delay("  │   ├── core.py")
print_with_delay("  │   └── utils.py")
print_with_delay("  ├── setup.py          # 打包配置文件")
print_with_delay("  ├── README.md         # 魔法书说明")
print_with_delay("  ├── requirements.txt  # 依赖清单")
print_with_delay("  └── LICENSE          # 许可证文件\n")

# 展示setup.py示例
print_with_delay("\nsetup.py 示例：")
print_with_delay("from setuptools import setup, find_packages")
print_with_delay("")
print_with_delay("setup(")
print_with_delay("    name='my_magic_package',")
print_with_delay("    version='0.1.0',")
print_with_delay("    packages=find_packages(),")
print_with_delay("    install_requires=[")
print_with_delay("        'numpy>=1.21.0',")
print_with_delay("        'requests>=2.26.0'")
print_with_delay("    ],")
print_with_delay("    author='魔法大师',")
print_with_delay("    author_email='wizard@magic学院.com',")
print_with_delay("    description='一个强大的魔法工具包',")
print_with_delay("    keywords='magic, spells, wizardry',")
print_with_delay("    url='https://github.com/magic学院/my_magic_package'")
print_with_delay(")\n")

# 展示打包和发布命令
print_with_delay("\n打包你的魔法书：")
print_with_delay("  python setup.py sdist bdist_wheel\n")

print_with_delay("安装你的魔法书（开发模式）：")
print_with_delay("  pip install -e .\n")

print_with_delay("发布你的魔法书到PyPI：")
print_with_delay("  twine upload dist/*\n")

# =======================================================
# 🧠 魔法小贴士：模块的__all__变量
# =======================================================
print_with_delay("\n🧠 魔法小贴士：模块的__all__变量")
print_with_delay(
    "在魔法卷轴的__init__.py文件中，你可以定义__all__变量来控制'from module import *'导入的内容！\n"
)

print_with_delay("__all__ 示例：")
print_with_delay("# 在__init__.py文件中")
print_with_delay("__all__ = ['Fireball', 'IceShield', 'magic_utils']")
print_with_delay(
    "# 当使用'from module import *'时，只会导入__all__中列出的内容\n"
)

print_with_delay("\n🎉 恭喜你掌握了模块的高级魔法特性！\n")

print_with_delay(
    "🧙‍♂️ 记住：理解模块搜索路径和高级特性可以帮助你更好地组织和管理大型Python魔法项目！"
)
