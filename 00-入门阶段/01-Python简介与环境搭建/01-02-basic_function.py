"""魔法师的咒语盒：Python函数基础魔法

学习目标：
- 掌握Python中函数的定义方法
- 理解函数的调用过程
- 能够创建简单的自定义魔法函数

学徒注意事项：
- 注意函数定义时的缩进规范
- 学习如何在函数中使用print语句
- 可尝试扩展函数的功能
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示一段炫酷的魔法学院开场动画"""
    print("\n正在启动魔法学院系统...")
    for i in range(3):
        print("🔮 魔法能量加载中" + "." * (i + 1), end="\r")
        time.sleep(0.5)
    print("\n✨ 欢迎来到Python魔法学院！✨\n")


show_magic_intro()

# 🎉 魔法师的咒语盒 - 创建一个简单的欢迎魔法


def welcome_to_python():
    """这个魔法会给你一个热烈的Python欢迎仪式！

    魔法效果：
    - 显示华丽的欢迎界面
    - 给予学习者鼓励和信心

    施法步骤：
    只需调用welcome_to_python()魔法咒语即可
    """
    print("\n" + "✨" * 20)
    print("🎉 恭喜你成功运行了第一个Python魔法函数！ 🎉")
    print("🚀 你的Python魔法学习之旅已经正式启航！ 🚀")
    print("💪 每一行代码都是进步的阶梯，继续加油魔法师！ 💪")
    print("✨" * 20)


# 🚀 施展欢迎魔法，开始精彩的魔法编程之旅！
welcome_to_python()
