# -*- coding: utf-8 -*-
"""📜 魔法书操作：Python文件基础操作

学习目标：
- 掌握文件的基本操作方法
- 理解不同的文件读取方式
- 学会如何向文件中写入内容

学徒注意事项：
- 注意文件编码的设置
- 学会使用with语句自动管理文件资源
- 练习不同的文件读取和写入方法"""

import time


# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python文件操作魔法学院！")
    for i in range(5):
        print("✨ " * (i + 1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")

    print(
        "🧙‍♂️ 今天我们将学习如何操作魔法书（文件），\n从基础的读写到高级的魔法技巧！\n"
    )


show_magic_intro()

# 欢迎来到魔法书图书馆！这里收藏了各种神奇的魔法书，让我们一起学习如何阅读和编写它们吧！


# 炫酷的加载动画
def loading_spell(message):
    """施展一个炫酷的加载魔法"""
    print(message, end="")
    for i in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)
    time.sleep(0.5)
    print(" ✨")


# 1. 基本的魔法书打开和关闭
loading_spell("正在准备第一个魔法实验")
print("\n===== 1. 基本的魔法书打开和关闭 📖 ======")

# 创建一本新的魔法书
print("🧙‍♂️ 正在施展'创建魔法书'咒语...")
with open("magic_spellbook.txt", "w", encoding="utf-8") as spellbook:
    spellbook.write("这是一本神奇的魔法书。\n")
    spellbook.write("记录着各种强大的魔法咒语。\n")
    spellbook.write("第三章：变形术基础。\n")

loading_spell("魔法书创建成功")

# 2. 魔法书的读取方法
loading_spell("准备学习如何阅读魔法书")
print("\n===== 2. 魔法书的读取方法 🔮 ======")

# 2.1 阅读整本魔法书
with open("magic_spellbook.txt", "r", encoding="utf-8") as spellbook:
    content = spellbook.read()
    print("2.1 阅读整本魔法书:\n", content)

# 2.2 逐页阅读魔法书
with open("magic_spellbook.txt", "r", encoding="utf-8") as spellbook:
    page1 = spellbook.readline()
    page2 = spellbook.readline()
    print("2.2 逐页阅读魔法书:\n", page1.strip(), "\n", page2.strip())

# 2.3 一次性获取所有书页
with open("magic_spellbook.txt", "r", encoding="utf-8") as spellbook:
    pages = spellbook.readlines()
    print("2.3 一次性获取所有书页:")
    for i, page in enumerate(pages):
        print(f"第{i+1}页: {page.strip()}")

# 2.4 魔法书自动翻页模式
with open("magic_spellbook.txt", "r", encoding="utf-8") as spellbook:
    print("2.4 魔法书自动翻页模式:")
    for i, page in enumerate(spellbook):
        print(f"第{i+1}页: {page.strip()}")
        time.sleep(0.5)  # 模拟翻页效果

# 3. 魔法书的书写方法
loading_spell("准备学习如何向魔法书添加咒语")
print("\n===== 3. 魔法书的书写方法 ✍️ ======")

# 3.1 写入新的魔法咒语
with open("new_spells.txt", "w", encoding="utf-8") as spellbook:
    spellbook.write("💫 悬浮术咒语：Leviosa!\n")
    spellbook.write("🔥 火焰魔法：Incendio!\n")
loading_spell("3.1 已使用write()魔法写入新咒语")

# 3.2 批量写入多条魔法咒语
spells_to_write = [
    "💧 水元素魔法：Aguamenti!\n",
    "❄️ 冰元素魔法：Glacius!\n",
    "⚡ 闪电魔法：Expelliarmus!\n",
]

with open("elemental_spells.txt", "w", encoding="utf-8") as spellbook:
    spellbook.writelines(spells_to_write)
loading_spell("3.2 已使用writelines()魔法批量写入元素咒语")
