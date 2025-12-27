# -*- coding: utf-8 -*-
"""📜 魔法书操作：CSV文件处理

学习目标：
- 掌握CSV文件的基本操作
- 学会使用csv模块读写CSV文件
- 理解csv.reader和csv.DictReader的区别
- 掌握csv.writer和csv.DictWriter的使用方法

学徒注意事项：
- 注意设置newline=''参数
- 理解DictWriter的fieldnames参数
- 练习CSV文件的创建和读取操作"""

import time
import csv


# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python文件操作魔法学院！")
    for i in range(5):
        print("✨ " * (i + 1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")

    print(
        "🧙‍♂️ 今天我们将学习CSV文件处理魔法，\n这是处理表格数据的强大工具！\n"
    )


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


# 6. 魔法学院学生名单 (CSV文件处理)
loading_spell("准备创建魔法学院学生名单")
print("\n===== 6. 魔法学院学生名单 (CSV文件处理) 📋 ======")

# 6.1 创建魔法学院学生名单
students_data = [
    ["姓名", "年龄", "学院"],
    ["哈利波特", "18", "格兰芬多"],
    ["赫敏格兰杰", "18", "格兰芬多"],
    ["罗恩韦斯莱", "18", "格兰芬多"],
    ["德拉科马尔福", "18", "斯莱特林"],
]

with open("magic_students.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students_data)
loading_spell("6.1 魔法学院学生名单已创建")

# 6.2 查看魔法学院学生名单
with open("magic_students.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    print("6.2 魔法学院学生名单:\n")
    for row in reader:
        print(row)

# 6.3 使用魔法字典记录教师信息
# 创建教师信息文件
with open("magic_teachers.csv", "w", encoding="utf-8", newline="") as file:
    fieldnames = ["id", "name", "subject", "house"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    # 写入表头
    writer.writeheader()

    # 写入教师信息
    writer.writerow(
        {
            "id": "T001",
            "name": "麦格教授",
            "subject": "变形术",
            "house": "格兰芬多",
        }
    )
    writer.writerow(
        {
            "id": "T002",
            "name": "斯内普教授",
            "subject": "魔药学",
            "house": "斯莱特林",
        }
    )
    writer.writerow(
        {
            "id": "T003",
            "name": "邓布利多校长",
            "subject": "变形术",
            "house": "格兰芬多",
        }
    )

loading_spell("6.3 魔法学院教师信息已创建")

# 查看教师信息
with open("magic_teachers.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    print("6.3 魔法学院教师信息:\n")
    for teacher in reader:
        print(teacher)
