"""
🦸‍♂️ 魔法英雄创造：超级英雄信息卡挑战

学习目标：
- 综合运用Python的基本数据类型（字典、列表、字符串、整数、布尔值）
- 掌握字典的创建、访问和修改方法
- 学习如何收集和处理用户输入
- 了解如何组织和展示复杂的数据结构

学徒注意事项：
- 注意用户输入的验证和错误处理
- 练习创建包含多种数据类型的嵌套数据结构
- 尝试为超级英雄添加更多有趣的属性
- 思考如何扩展这个程序，使其更加丰富和互动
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
    print("📜 欢迎来到Python魔法学院的英雄创造挑战！")
    print("在这个神奇的任务中，你将运用你的编程魔法，")
    print("创造属于你自己的超级英雄信息卡！\n")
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


# 启动魔法挑战
show_magic_intro()

# 介绍挑战
show_title("🦸‍♂️ 超级英雄信息卡挑战")
print_with_delay(
    "你已经学习了Python的基本数据类型，现在是时候运用你的知识了！"
)
print_with_delay("你的任务是创建一个超级英雄信息卡字典，包含以下内容：\n")
print_with_delay("- 超级英雄的名字")
print_with_delay("- 真实身份")
print_with_delay("- 超能力列表")
print_with_delay("- 年龄")
print_with_delay("- 是否加入了复仇者联盟")
print_with_delay("- 战斗技能评分（1-10分）\n")

# 提供一个示例
print_with_delay("📝 示例超级英雄信息卡：")
example_hero = {
    "name": "蜘蛛侠",
    "real_name": "彼得·帕克",
    "powers": ["蜘蛛感应", "爬墙能力", "超级力量"],
    "age": 17,
    "is_avenger": True,
    "combat_score": 8,
}
print_with_delay(f"{example_hero}\n")

# 让用户创建自己的超级英雄
print_with_delay("现在轮到你了！让我们创建你自己的超级英雄！\n")

# 获取用户输入
hero_name = input("请输入超级英雄的名字: ")
real_name = input("请输入超级英雄的真实身份: ")

print_with_delay("请输入超级英雄的超能力（输入'完成'结束）：")
powers = []
while True:
    power = input("超能力: ")
    if power.lower() == "完成":
        break
    powers.append(power)

while True:
    try:
        age = int(input("请输入超级英雄的年龄: "))
        break
    except ValueError:
        print_with_delay("请输入有效的数字！")

while True:
    is_avenger_input = input("是否加入了复仇者联盟？(是/否): ").lower()
    if is_avenger_input in ["是", "否"]:
        is_avenger = is_avenger_input == "是"
        break
    else:
        print_with_delay("请输入'是'或'否'！")

while True:
    try:
        combat_score = int(input("请输入战斗技能评分（1-10分）: "))
        if 1 <= combat_score <= 10:
            break
        else:
            print_with_delay("请输入1-10之间的数字！")
    except ValueError:
        print_with_delay("请输入有效的数字！")

# 创建超级英雄字典
superhero = {
    "name": hero_name,
    "real_name": real_name,
    "powers": powers,
    "age": age,
    "is_avenger": is_avenger,
    "combat_score": combat_score,
}

# 展示结果
show_title("✨ 你的超级英雄信息卡已创建完成！")
print_with_delay("🎉 恭喜你创建了自己的超级英雄！")
print_with_delay("这是你的超级英雄信息：\n")

# 打印超级英雄信息
for key, value in superhero.items():
    # 将键名格式化得更友好
    friendly_key = key.replace("_", " ").title()
    print_with_delay(f"{friendly_key}: {value}")

# 额外的统计信息
print_with_delay(f"\n✨ 超级英雄统计：")
print_with_delay(f"- 超能力数量: {len(superhero['powers'])}")
if superhero["combat_score"] >= 8:
    print_with_delay("- 战斗力评价: 非常强大！")
elif superhero["combat_score"] >= 5:
    print_with_delay("- 战斗力评价: 相当不错！")
else:
    print_with_delay("- 战斗力评价: 还在成长中！")

if superhero["is_avenger"]:
    print_with_delay("- 团队状态: 复仇者联盟成员")
else:
    print_with_delay("- 团队状态: 独立英雄")

print_with_delay("\n🚀 恭喜你完成了超级英雄挑战！")
print_with_delay(
    "你已经成功地运用了Python字典和其他数据类型来创建复杂的数据结构！"
)
print_with_delay("继续学习，你将掌握更多Python魔法！")
