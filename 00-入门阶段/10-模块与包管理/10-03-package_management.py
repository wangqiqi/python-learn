# -*- coding: utf-8 -*-
#!/usr/bin/env python3
"""
魔法主题标题：魔法书架 - Python包的创建与管理

学习目标：
- 掌握Python包的基本概念和创建方法
- 理解包的目录结构和__init__.py文件的作用
- 学会创建和管理多层级的包结构

学徒注意事项：
- 重点关注包的组织结构和__init__.py文件的配置
- 练习时注意子包和模块之间的引用关系
- 可尝试创建自己的包来组织相关功能模块
"""
import os
import time
import shutil


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到霍格沃茨魔法学院的魔法书架课堂！\n")
    print("🧙‍♂️ 今天我们将学习如何创建和管理魔法书架（包）！\n")

    # 炫酷的加载动画
    for i in range(3):
        print("🌟 " * (i + 1) + "正在注入魔力" + "..." * (i + 1))
        time.sleep(0.5)

    print("\n✨ 魔法书架已准备就绪！让我们开始学习包的创建与管理吧！\n")


show_magic_intro()


# 添加延迟的打印函数
def print_with_delay(text, delay=0.5):
    print(text)
    time.sleep(delay)


# 创建模拟文件的辅助函数
def create_mock_file(filename, content):
    try:
        # 确保目录存在
        dirname = os.path.dirname(filename)
        if dirname and not os.path.exists(dirname):
            os.makedirs(dirname)

        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"⚠️ 创建魔法文件失败: {e}")
        return False


# 移除模拟目录的辅助函数
def remove_mock_directory(dirname):
    try:
        if os.path.exists(dirname):
            shutil.rmtree(dirname)
        return True
    except Exception as e:
        print(f"⚠️ 移除魔法目录失败: {e}")
        return False


# =======================================================
# 📜 魔法书架（包）的基本概念
# =======================================================
print_with_delay("\n📜 魔法书架（包）的基本概念")
print_with_delay("在魔法世界中，魔法书架是存放多个魔法卷轴的重要容器。")
print_with_delay(
    "在Python中，包是包含多个模块的目录，必须包含__init__.py文件！\n"
)

# =======================================================
# 📜 创建一个魔法书架（包）
# =======================================================
print_with_delay("\n📜 创建一个魔法书架（包）")
print_with_delay("让我们创建一个名为'spell_collection'的魔法书架...\n")

# 模拟创建包结构
print_with_delay("魔法书架结构：")
print_with_delay("spell_collection/")
print_with_delay("  ├── __init__.py    # 魔法书架的启动咒语")
print_with_delay("  ├── elemental/     # 元素魔法子书架")
print_with_delay("  │   ├── __init__.py")
print_with_delay("  │   ├── fire_spells.py")
print_with_delay("  │   ├── water_spells.py")
print_with_delay("  │   ├── earth_spells.py")
print_with_delay("  │   └── air_spells.py")
print_with_delay("  └── defensive/     # 防御魔法子书架")
print_with_delay("      ├── __init__.py")
print_with_delay("      ├── shield_spells.py")
print_with_delay("      ├── barrier_spells.py")
print_with_delay("      └── healing_spells.py\n")

# 定义包内容
init_content = """# spell_collection包的初始化文件
# 这是魔法书架的启动咒语

print("✨ 魔法书架 spell_collection 已激活！")

# 从子模块导入常用功能
from .elemental import fire, water, earth, air
from .defensive import shield, barrier, heal

# 定义包级别的版本信息
__version__ = "1.0.0"
__author__ = "Python魔法学院"

# 包的简短描述
__doc__ = "一个收集各种魔法咒语的包，包括元素魔法和防御魔法"
"""

# 元素魔法子包的初始化内容
elemental_init_content = """# elemental包的初始化文件
# 元素魔法子书架的启动咒语

# 从各个元素魔法卷轴导入魔法
from .fire_spells import fire
from .water_spells import water
from .earth_spells import earth
from .air_spells import air
"""

# 元素魔法模块内容
fire_spells_content = (
    """# fire_spells.py - 火系魔法卷轴

"""
    """火系魔法"""
    """

def fire():
    return "🔥 释放火焰魔法！"

class Fireball:
    """
    """火球魔法"""
    """
    def __init__(self, intensity=1):
        self.intensity = intensity
        
    def cast(self):
        return f"🔥 释放了一个{self.intensity}级火球！"
"""
)

water_spells_content = (
    """# water_spells.py - 水系魔法卷轴

"""
    """水系魔法"""
    """

def water():
    return "💧 释放水流魔法！"
"""
)

earth_spells_content = (
    """# earth_spells.py - 土系魔法卷轴

"""
    """土系魔法"""
    """

def earth():
    return "🌍 释放大地魔法！"
"""
)

air_spells_content = (
    """# air_spells.py - 风系魔法卷轴

"""
    """风系魔法"""
    """

def air():
    return "💨 释放狂风魔法！"
"""
)

# 防御魔法子包的初始化内容
defensive_init_content = """# defensive包的初始化文件
# 防御魔法子书架的启动咒语

# 从各个防御魔法卷轴导入魔法
from .shield_spells import shield
from .barrier_spells import barrier
from .healing_spells import heal
"""

# 防御魔法模块内容
shield_spells_content = (
    """# shield_spells.py - 护盾魔法卷轴

"""
    """护盾魔法"""
    """

def shield():
    return "🛡️ 召唤保护护盾！"
"""
)

barrier_spells_content = (
    """# barrier_spells.py - 屏障魔法卷轴

"""
    """屏障魔法"""
    """

def barrier():
    return "🧱 竖起坚固屏障！"
"""
)

healing_spells_content = (
    """# healing_spells.py - 治疗魔法卷轴

"""
    """治疗魔法"""
    """

def heal():
    return "🌟 释放治疗之光！"
"""
)

# 展示包内容
print_with_delay("\n📜 魔法书架初始化咒语（__init__.py）：")
print_with_delay(init_content)
print_with_delay("\n📜 元素魔法子书架初始化咒语（elemental/__init__.py）：")
print_with_delay(elemental_init_content)
print_with_delay("\n📜 火系魔法卷轴（elemental/fire_spells.py）：")
print_with_delay(fire_spells_content)
print_with_delay("\n📜 防御魔法子书架初始化咒语（defensive/__init__.py）：")
print_with_delay(defensive_init_content)
print_with_delay("\n📜 护盾魔法卷轴（defensive/shield_spells.py）：")
print_with_delay(shield_spells_content)

# =======================================================
# 📜 魔法书架的使用方法
# =======================================================
print_with_delay("\n📜 魔法书架的使用方法")
print_with_delay("\n方式1：导入整个魔法书架")
print_with_delay("import spell_collection")
print_with_delay("\n方式2：从魔法书架中导入特定子书架")
print_with_delay("from spell_collection import elemental")
print_with_delay("\n方式3：直接导入魔法咒语")
print_with_delay("from spell_collection.elemental import fire")
print_with_delay("\n方式4：使用魔法咒语")
print_with_delay("result = fire()")

# =======================================================
# 📜 __init__.py文件的神奇作用
# =======================================================
print_with_delay("\n✨ 第五部分：__init__.py文件的神奇作用")
print_with_delay("  __init__.py文件是魔法书架的核心，它的作用包括：")
print_with_delay("  1. 将目录标识为Python包")
print_with_delay("  2. 定义包级别的变量和函数")
print_with_delay("  3. 控制从包中导入的内容")
print_with_delay("  4. 执行包初始化代码")

# =======================================================
# 🧠 魔法师的小贴士：相对导入与绝对导入
# =======================================================
print_with_delay("\n🧠 魔法师的小贴士：相对导入与绝对导入")
print_with_delay(
    "在魔法书架中，我们可以使用相对导入来引用同一魔法书架中的其他卷轴："
)
print_with_delay("\n相对导入：")
print_with_delay("from . import other_spell  # 导入同一魔法书架的其他卷轴")
print_with_delay("from .elemental import fire  # 导入子书架的卷轴")
print_with_delay("\n绝对导入：")
print_with_delay("import spell_collection.elemental  # 从根目录开始导入")

# =======================================================
# 🧙‍♂️ 魔法师的进阶建议
# =======================================================
print_with_delay("\n🧙‍♂️ 魔法师的进阶建议：")
print_with_delay("  - 合理组织你的魔法书架结构")
print_with_delay("  - 在__init__.py中导入常用的魔法咒语")
print_with_delay("  - 使用有意义的名称为你的包和模块命名")
print_with_delay("  - 添加清晰的文档字符串来说明魔法书架的用途！")

print_with_delay("\n✅ 恭喜你！你已经学会了如何创建和管理Python魔法书架！")
print_with_delay(
    "  在下一节课中，我们将学习如何安装和管理来自魔法商店的魔法！"
)

print_with_delay("\n🧹 清理临时魔法书架...")
# 移除临时创建的目录
remove_mock_directory("spell_collection")
print_with_delay("  ✅ 临时魔法书架已清理完毕！")

print("\n✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
print("  📚 魔法书架管理课程圆满结束！")
print("  🧙‍♂️ 期待在下一节魔法课上与你相见！")
print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
