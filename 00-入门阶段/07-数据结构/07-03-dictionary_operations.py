# -*- coding: utf-8 -*-
"""魔法词典（字典 Dictionary）的高级技巧：掌握键值对数据结构

学习目标：
- 掌握字典的基本概念和创建方法
- 理解并应用字典推导式进行快速数据处理
- 掌握字典的各种高级操作方法（获取、更新、删除等）
- 了解嵌套字典的创建和操作

学徒注意事项：
- 重点关注字典推导式的多种使用场景
- 练习时注意get()和setdefault()方法的区别
- 可尝试使用嵌套字典组织复杂数据
"""
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法词典的奇妙世界！✨")
    print("正在打开魔法书...")
    for i in range(5):
        print("🔮" * (i + 1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 魔法书已完全打开！\n")


show_magic_intro()

# =======================================================
# 📜 第三部分：魔法词典（字典 Dictionary）的高级技巧
# =======================================================
print("===== 📜 魔法词典（字典 Dictionary）的高级技巧 ======")
time.sleep(1)

# 3.1 魔法词典的快速填充咒语
print("\n🧙‍♂️ 3.1 魔法词典的快速填充咒语")
time.sleep(0.5)

# 基础魔法词典填充
print("\n✨ 基础填充咒语：创建一个魔法能量平方词典！")
time.sleep(0.5)
squares = {x: x**2 for x in range(1, 6)}
print(f"1到5的平方词典: {squares}")

# 带条件的魔法词典填充
print("\n✨ 条件填充咒语：只收集偶数的平方能量！")
time.sleep(0.5)
even_squares = {x: x**2 for x in range(1, 6) if x % 2 == 0}
print(f"2到5中偶数的平方词典: {even_squares}")

# 从两个列表创建词典
print("\n✨ 配对填充咒语：将两个魔法列表配对创建词典！")
time.sleep(0.5)
keys = ["name", "age", "city"]
values = ["张三", 18, "北京"]
user_info = {k: v for k, v in zip(keys, values)}
print(f"由两个列表创建的词典: {user_info}")

# 交换词典的键和值
print("\n✨ 交换咒语：交换词典中的键和值！")
time.sleep(0.5)
original = {"a": 1, "b": 2, "c": 3}
swapped = {v: k for k, v in original.items()}
print(f"交换键值后的词典: {swapped}")

# 3.2 魔法词典的高级操作咒语
print("\n🧙‍♂️ 3.2 魔法词典的高级操作咒语")
time.sleep(0.5)

wizard = {"name": "哈利波特", "age": 18, "house": "格兰芬多"}
print(f"魔法师信息词典: {wizard}")

# 获取所有魔法键值对
print("\n✨ 全视咒语：查看词典中的所有键值对！")
time.sleep(0.5)
print("词典的键值对:")
for key, value in wizard.items():
    print(f"  {key}: {value}")

# 获取所有魔法键
print("\n✨ 键视咒语：查看词典中的所有键！")
time.sleep(0.5)
keys = wizard.keys()
print(f"词典的键: {list(keys)}")

# 获取所有魔法值
print("\n✨ 值视咒语：查看词典中的所有值！")
time.sleep(0.5)
values = wizard.values()
print(f"词典的值: {list(values)}")

# 获取特定键的值
print("\n✨ 获取咒语：获取词典中特定键的值！")
time.sleep(0.5)
name = wizard.get("name")
patronus = wizard.get("patronus", "未知")
print(f"name: {name}, patronus: {patronus}")

# 设置默认值
print("\n✨ 默认设置咒语：如果键不存在则添加键值对！")
time.sleep(0.5)
wizard.setdefault("patronus", "牡鹿")
print(f"使用setdefault后的词典: {wizard}")

# 更新词典
print("\n✨ 更新咒语：更新词典中的信息！")
time.sleep(0.5)
wizard.update({"age": 19, "wand": "凤凰羽毛"})
print(f"更新后的词典: {wizard}")

# 弹出键值对
print("\n✨ 弹出咒语：移除并返回特定键的值！")
time.sleep(0.5)
wand = wizard.pop("wand")
print(f"被弹出的值: {wand}")
print(f"移除后的词典: {wizard}")

# 弹出随机键值对
print("\n✨ 随机弹出咒语：移除并返回一个键值对！")
time.sleep(0.5)
item = wizard.popitem()
print(f"被弹出的键值对: {item}")
print(f"移除后的词典: {wizard}")

# 清空词典
print("\n✨ 清空咒语：清空词典中的所有内容！")
time.sleep(0.5)
wizard.clear()
print(f"清空后的词典: {wizard}")

# 3.3 魔法词典的嵌套
print("\n🧙‍♂️ 3.3 魔法词典的嵌套")
time.sleep(0.5)

# 创建嵌套词典
print("\n✨ 嵌套咒语：创建一个包含其他词典的魔法词典！")
time.sleep(0.5)
students = {
    "哈利波特": {
        "age": 18,
        "score": 95,
        "courses": ["黑魔法防御术", "魔药学", "变形术"],
    },
    "赫敏格兰杰": {
        "age": 18,
        "score": 98,
        "courses": ["魔咒学", "古代魔文", "算术占卜"],
    },
    "罗恩韦斯莱": {
        "age": 18,
        "score": 75,
        "courses": ["飞行课", "保护神奇生物", "草药学"],
    },
}

# 访问嵌套词典中的值
print("\n✨ 深层获取咒语：访问嵌套词典中的值！")
time.sleep(0.5)
harry_age = students["哈利波特"]["age"]
print(f"哈利波特的年龄: {harry_age}")
hermione_course = students["赫敏格兰杰"]["courses"][0]
print(f"赫敏的第一门课程: {hermione_course}")

# 修改嵌套词典中的值
print("\n✨ 深层修改咒语：修改嵌套词典中的值！")
time.sleep(0.5)
students["哈利波特"]["score"] = 98
harry_score = students["哈利波特"]["score"]
print(f"修改后哈利波特的成绩: {harry_score}")

# 添加嵌套词典中的新键值对
print("\n✨ 深层添加咒语：向嵌套词典中添加新键值对！")
time.sleep(0.5)
students["罗恩韦斯莱"]["pet"] = "斑斑（老鼠）"
ron_info = students["罗恩韦斯莱"]
print(f"添加宠物后罗恩的信息: {ron_info}")

# =======================================================
# 🎉 魔法词典学习完成！
# =======================================================
print("\n\n✨✨✨ 恭喜你完成了魔法词典（字典）的学习！ ✨✨✨")
print("\n你已经掌握了魔法词典的以下高级技巧：")
print("📝 字典推导式：快速创建和转换字典")
print("🔧 字典操作：查看、获取、更新、删除等高级技巧")
print("🧩 嵌套字典：创建和操作多层级的复杂数据结构")

print("\n🎓 下一课我们将学习魔法元素炉（集合）的特性和应用场景！ 🎓")
