# -*- coding: utf-8 -*-
"""📜 魔法书操作：JSON文件处理

学习目标：
- 掌握JSON文件的基本操作
- 学会使用json模块读写JSON文件
- 理解Python对象与JSON数据的转换
- 掌握json.dump和json.load的使用方法

学徒注意事项：
- 注意设置ensure_ascii=False参数以正确处理中文
- 了解indent参数对输出格式的影响
- 练习JSON数据的序列化和反序列化"""

import time
import json

# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python文件操作魔法学院！")
    for i in range(5):
        print("✨ " * (i+1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")
    
    print("🧙‍♂️ 今天我们将学习JSON文件处理魔法，\n这是存储和交换数据的现代魔法！\n")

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

# 7. 魔法生物百科全书 (JSON文件处理)
loading_spell("准备创建魔法生物百科全书")
print("\n===== 7. 魔法生物百科全书 (JSON文件处理) 🐉 ======")

# 7.1 创建魔法生物百科全书
magical_creatures = {
    "name": "哈利波特",
    "age": 18,
    "school": "霍格沃茨",
    "house": "格兰芬多",
    "patronus": "牡鹿",
    "friends": ["赫敏", "罗恩", "纳威"],
    "skills": {
        "spellcasting": 95,
        "flying": 98,
        "potions": 75
    }
}

with open("wizard_profile.json", "w", encoding="utf-8") as file:
    json.dump(magical_creatures, file, ensure_ascii=False, indent=4)
loading_spell("7.1 魔法师档案已创建")

# 7.2 查看魔法师档案
with open("wizard_profile.json", "r", encoding="utf-8") as file:
    data = json.load(file)
    print("7.2 魔法师档案信息:\n")
    print(json.dumps(data, ensure_ascii=False, indent=4))