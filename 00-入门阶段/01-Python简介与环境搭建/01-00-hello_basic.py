"""魔法师的第一个咒语：Python基础输出魔法

学习目标：
- 掌握Python中基础的print()魔法咒语
- 理解字符串和特殊符号的使用方法
- 能够创建简单的格式化输出

学徒注意事项：
- 重点关注print()魔法咒语的正确发音（语法）
- 注意魔法符号的中英文切换
- 可尝试修改输出内容，体验魔法的魅力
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

# 🎯 魔法师，这是你的第一个魔法咒语！

# 📢 施展基础的Hello World魔法 - 这是所有魔法师的入门仪式！
print("🌟 Hello, Python World! 🌟")
print("=" * 30)  # 打印分隔线，让输出更美观

# 🎭 输出简单的欢迎信息
print("👋 欢迎加入Python的奇妙世界！")
