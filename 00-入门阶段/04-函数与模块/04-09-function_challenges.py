"""🧩 函数挑战：测试你的魔法实力！

学习目标：
- 巩固函数的基本概念和用法
- 练习解决实际问题的函数设计
- 提升代码逻辑和实现能力

学徒注意事项：
- 重点关注每个挑战的要求和提示
- 尝试独立完成挑战后再查看答案
- 可根据自己的理解扩展挑战内容
"""

import random
import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨ 欢迎来到函数魔法挑战！✨")
    for i in range(3):
        time.sleep(0.5)
        print("... 魔法挑战即将开始 ...")


show_magic_intro()

time.sleep(0.8)
print("\n===== 🧙‍♂️ 魔法实力测试 =====")
print("在这一关，你将接受一系列函数魔法挑战，测试你对函数魔法的掌握程度！")
print("每个挑战都有详细的任务描述和提示，祝你好运，年轻的魔法师！")

# 挑战1：基础挑战 - 魔法加法器
time.sleep(1)
print("\n🎯 挑战1：基础魔法加法器")
print(
    "📝 任务：创建一个名为'magic_adder'的函数，能够将任意数量的魔法能量值相加！"
)
print("💡 提示：使用可变参数*args来接收任意数量的值")
print("✅ 预期输出示例：magic_adder(10, 20, 30) 应返回 60")


# 挑战1的解答（示例）
def magic_adder(*args):
    """将任意数量的魔法能量值相加"""
    total = 0
    for value in args:
        total += value
    return total


# 测试挑战1的解答
time.sleep(0.8)
print("\n🧪 测试魔法加法器：")
test_cases = [(10, 20, 30), (5, 15), (100,), ()]
for case in test_cases:
    result = magic_adder(*case)
    print(f"magic_adder{case} = {result}")

# 挑战2：中级挑战 - 魔法筛选器
time.sleep(1)
print("\n🎯 挑战2：中级魔法筛选器")
print(
    "📝 任务：创建一个名为'magic_filter'的函数，能够根据条件筛选魔法物品列表！"
)
print("💡 提示：函数需要接收一个物品列表和一个条件函数作为参数")
print("✅ 预期输出示例：筛选出魔力值大于80的物品")


# 挑战2的解答（示例）
def magic_filter(items, condition):
    """根据条件函数筛选魔法物品"""
    filtered_items = []
    for item in items:
        if condition(item):
            filtered_items.append(item)
    return filtered_items


# 测试挑战2的解答
time.sleep(0.8)
print("\n🧪 测试魔法筛选器：")

# 创建一些测试物品
magic_items = [
    {"name": "火球术卷轴", "power": 85},
    {"name": "治疗药水", "power": 60},
    {"name": "闪电法杖", "power": 95},
    {"name": "魔法护盾", "power": 75},
    {"name": "隐形斗篷", "power": 90},
]

print("原始魔法物品：")
for item in magic_items:
    print(f"  {item['name']} (魔力值: {item['power']})")

# 使用lambda作为条件函数，筛选魔力值大于80的物品
high_power_items = magic_filter(magic_items, lambda x: x["power"] > 80)

print("\n魔力值大于80的物品：")
for item in high_power_items:
    print(f"  {item['name']} (魔力值: {item['power']})")

# 挑战3：高级挑战 - 递归魔法计算
time.sleep(1)
print("\n🎯 挑战3：高级递归魔法计算")
print("📝 任务：创建一个名为'magic_fibonacci'的递归函数，计算斐波那契数列！")
print("💡 提示：斐波那契数列的规则是：F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2)")
print("✅ 预期输出示例：magic_fibonacci(6) 应返回 8")


# 挑战3的解答（示例）
def magic_fibonacci(n):
    """使用递归计算斐波那契数列的第n个数"""
    # 基本情况
    if n <= 0:
        return 0
    elif n == 1:
        return 1

    # 递归步骤
    return magic_fibonacci(n - 1) + magic_fibonacci(n - 2)


# 测试挑战3的解答
time.sleep(0.8)
print("\n🧪 测试斐波那契魔法：")
for i in range(10):
    print(f"斐波那契第{i}个数: {magic_fibonacci(i)}")

# 挑战4：魔法创意挑战 - 咒语生成器
time.sleep(1)
print("\n🎯 挑战4：魔法创意挑战 - 咒语生成器")
print("📝 任务：创建一个名为'spell_generator'的函数，能够随机生成魔法咒语！")
print("💡 提示：使用列表存储不同的前缀、中缀和后缀，然后随机组合它们")
print("✅ 预期输出：随机生成的独特魔法咒语")


# 挑战4的解答（示例）
def spell_generator(num_spells=5):
    """随机生成魔法咒语"""
    prefixes = [
        "阿拉",
        "卡美",
        "呼拉",
        "巴啦啦",
        "沙啦啦",
        "莫多",
        "比奇",
        "希里",
    ]
    middles = ["卡", "啦", "吧", "呜", "咪", "呢", "嗒", "啰"]
    suffixes = ["变", "轰", "飞", "闪", "冻", "烧", "疗", "盾"]

    spells = []
    for _ in range(num_spells):
        # 随机选择前缀、中缀和后缀
        prefix = random.choice(prefixes)
        middle = random.choice(middles)
        suffix = random.choice(suffixes)

        # 组合成咒语
        spell = f"{prefix}{middle}{suffix}!"
        spells.append(spell)

    return spells


# 测试挑战4的解答
time.sleep(0.8)
print("\n🧪 生成随机魔法咒语：")
spells = spell_generator(5)
for i, spell in enumerate(spells, 1):
    print(f"咒语{i}: {spell}")

# 挑战5：团队合作挑战 - 魔法团队构建
time.sleep(1)
print("\n🎯 挑战5：团队合作挑战 - 魔法团队构建")
print(
    "📝 任务：创建一个名为'create_magic_team'的函数，根据角色需求构建平衡的魔法团队！"
)
print("💡 提示：需要考虑不同角色（法师、治疗师、战士、刺客）的搭配")
print("✅ 预期输出：一个平衡的魔法团队配置")


# 挑战5的解答（示例）
def create_magic_team(team_size=4):
    """构建一个平衡的魔法团队"""
    # 定义不同的魔法角色及其特点
    roles = {
        "法师": {"strength": 2, "intelligence": 10, "wisdom": 7, "agility": 5},
        "治疗师": {
            "strength": 3,
            "intelligence": 8,
            "wisdom": 10,
            "agility": 4,
        },
        "战士": {"strength": 10, "intelligence": 4, "wisdom": 5, "agility": 6},
        "刺客": {"strength": 6, "intelligence": 5, "wisdom": 4, "agility": 10},
    }

    # 团队必须包含的角色
    required_roles = ["法师", "治疗师"]
    remaining_slots = team_size - len(required_roles)

    # 从所有角色中随机选择剩余的成员
    all_roles = list(roles.keys())
    additional_roles = random.sample(
        all_roles, min(remaining_slots, len(all_roles))
    )

    # 构建最终的团队角色列表
    team_roles = required_roles + additional_roles

    # 如果团队规模仍然不够，就重复添加一些角色
    while len(team_roles) < team_size:
        team_roles.append(random.choice(all_roles))

    # 随机打乱团队顺序
    random.shuffle(team_roles)

    # 为每个角色分配一个名字
    team = []
    for role in team_roles:
        # 简单的名字生成逻辑
        first_names = ["艾", "卡", "拉", "索", "米", "塔", "诺", "雷"]
        last_names = {
            "法师": "尔",
            "治疗师": "娜",
            "战士": "克斯",
            "刺客": "影",
        }

        name = f"{random.choice(first_names)}{last_names[role]}"
        team.append({"name": name, "role": role, "stats": roles[role]})

    return team


# 测试挑战5的解答
time.sleep(0.8)
print("\n🧪 构建魔法团队：")
team = create_magic_team()
print("你的魔法团队配置：")
for member in team:
    print(f"  {member['name']} - {member['role']}")
    print(
        f"    力量: {member['stats']['strength']}, 智力: {member['stats']['intelligence']}, "
    )
    print(
        f"    智慧: {member['stats']['wisdom']}, 敏捷: {member['stats']['agility']}"
    )

print("\n===== 🧙‍♂️ 挑战总结 =====")
print("恭喜你完成了所有的函数魔法挑战！")
print("通过这些挑战，你已经掌握了：")
print("1. 基础函数定义与调用")
print("2. 可变参数的使用")
print("3. 函数作为参数传递")
print("4. 递归函数的应用")
print("5. 结合随机数生成动态内容")
print("6. 多函数协作解决复杂问题")

print("\n🏆 你现在已经是一名熟练的函数魔法师了！")
print("下一关：完成函数与模块的综合项目，展示你的全部魔法实力！✨")
