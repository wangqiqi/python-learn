"""
🔑 魔法索引卡：Python字典类型入门

学习目标：
- 理解字典的键值对结构和基本概念
- 掌握字典的创建、访问和修改方法
- 学会使用字典的常用操作和方法
- 了解字典在实际编程中的应用场景

学徒注意事项：
- 重点关注字典键的特性（唯一性、不可变性）
- 练习时注意区分字典的不同方法及其返回值
- 可尝试创建包含复杂数据结构的嵌套字典
"""

# 导入必要的魔法卷轴
import time


# 魔法开场动画
def show_magic_intro():
    """展示神秘的魔法开场动画"""
    magic_sparks = ["✨", "🌟", "💫", "⚡"]
    for spark in magic_sparks * 2:
        print(spark, end=" ", flush=True)
        time.sleep(0.2)
    print()
    time.sleep(0.5)
    print("📜 欢迎来到Python魔法学院的字典魔法课堂！")
    print("在这个神奇的世界里，我们将探索Python的字典类型，")
    print("它就像一个魔法索引卡片盒，让我们能够快速查找和管理信息！\n")
    time.sleep(1)


# 工具函数 - 让输出更有魔法感
def print_with_delay(text, delay=0.8):
    """以一定延迟打印文本，使输出更有节奏感"""
    print(text)
    time.sleep(delay)


def show_title(title):
    """显示带装饰的标题"""
    print("\n" + "*" * 50)
    print(f"🚨 {title} 🚨")
    print("*" * 50 + "\n")


# 启动魔法展示
show_magic_intro()

# 7. 字典（dict） - 魔法索引卡片盒
show_title("🗂️ 字典类型 - 魔法索引卡片盒")
student = {
    "name": "小明",
    "age": 18,
    "grade": "高三",
    "subjects": ["数学", "物理", "化学"],
}

print_with_delay(f"✨ 学生字典: {student}")
print_with_delay(f"✨ 学生姓名: {student['name']}")
print_with_delay(f"✨ 学生年龄: {student['age']} 岁")
print_with_delay(f"✨ 字典类型: {type(student)}")

# 字典操作 - 魔法卡片的管理
print_with_delay(f"✨ 字典中的键: {list(student.keys())}")
print_with_delay(f"✨ 字典中的值: {list(student.values())}")

# 添加新的键值对
student["score"] = 95
print_with_delay(f"✨ 添加成绩后: {student}")

# 修改现有值
student["age"] = 19
print_with_delay(f"✨ 修改年龄后: {student}")

# 检查键是否存在
print_with_delay(f"✨ 'gender'在字典中吗？: {'gender' in student}")

# 获取键的值（安全方式）
print_with_delay(f"✨ 安全获取年级: {student.get('grade', '未知')}")
print_with_delay(f"✨ 安全获取性别: {student.get('gender', '保密')}")

print_with_delay("\n✨ 字典的魔法用途：")
print_with_delay("1. 存储和快速查找具有唯一标识符的数据")
print_with_delay("2. 表示实体对象及其属性")
print_with_delay("3. 配置信息的存储")
print_with_delay(
    "字典就像一个有魔法的索引卡片盒，通过键可以快速找到对应的值！"
)
