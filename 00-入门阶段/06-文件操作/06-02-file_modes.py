# -*- coding: utf-8 -*-
"""📜 魔法书操作：文件打开模式与指针控制

学习目标：
- 掌握不同的文件打开模式
- 理解文件指针的概念和操作方法
- 学会在文件中精确读写内容

学徒注意事项：
- 注意区分不同文件模式的特点和用途
- 掌握seek()和tell()函数的使用
- 练习在读写模式下操作文件指针"""

import time

# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python文件操作魔法学院！")
    for i in range(5):
        print("✨ " * (i+1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")
    
    print("🧙‍♂️ 今天我们将学习文件的不同打开模式和指针控制，\n这是掌握高级文件魔法的基础！\n")

show_magic_intro()

# 炫酷的加载动画
def loading_spell(message):
    """施展一个炫酷的加载魔法"""
    print(message, end="")
    for i in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)
    time.sleep(0.5)
    print(" ✨")

# 4. 魔法书的不同打开方式
loading_spell("探索魔法书的不同打开方式")
print("\n===== 4. 魔法书的不同打开方式 📚 ======")

# 4.1 追加模式 - 在现有魔法书中添加新咒语
with open("magic_spellbook.txt", "a", encoding="utf-8") as spellbook:
    spellbook.write("这是使用追加魔法添加的新咒语。\n")
loading_spell("4.1 已使用追加魔法向魔法书添加新咒语")

# 查看追加后的魔法书内容
with open("magic_spellbook.txt", "r", encoding="utf-8") as spellbook:
    print("追加后的魔法书内容:\n", spellbook.read())

# 4.2 读写模式 - 同时读写魔法书
with open("magic_spellbook.txt", "r+", encoding="utf-8") as spellbook:
    # 先读取前5个字符
    first_five_chars = spellbook.read(5)
    print(f"4.2 读取的前5个字符: {first_five_chars}")
    
    # 移动魔法书翻页指针到开头
    spellbook.seek(0)
    
    # 写入新内容
    spellbook.write("【高级魔法】")
    
    # 移动到魔法书末尾
    spellbook.seek(0, 2)
    
    # 再追加一行
    spellbook.write("这是使用读写魔法追加的高级咒语。\n")

# 查看修改后的魔法书内容
with open("magic_spellbook.txt", "r", encoding="utf-8") as spellbook:
    print("修改后的魔法书内容:\n", spellbook.read())

# 5. 魔法书翻页指针操作
loading_spell("学习如何控制魔法书的翻页指针")
print("\n===== 5. 魔法书翻页指针操作 📐 ======")

with open("magic_spellbook.txt", "r", encoding="utf-8") as spellbook:
    # 获取当前魔法书翻页指针位置
    print(f"初始翻页指针位置: {spellbook.tell()}")
    
    # 读取10个字符
    spellbook.read(10)
    
    # 获取当前魔法书翻页指针位置
    print(f"读取10个字符后，翻页指针位置: {spellbook.tell()}")
    
    # 移动魔法书翻页指针到开头
    spellbook.seek(0)
    print(f"移动到魔法书开头后，翻页指针位置: {spellbook.tell()}")
    
    # 移动到魔法书末尾
    spellbook.seek(0, 2)
    print(f"移动到魔法书末尾后，翻页指针位置: {spellbook.tell()}")