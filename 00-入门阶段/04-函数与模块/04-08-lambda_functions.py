"""🧩 Lambda函数：神秘的一次性魔法

学习目标：
- 理解Lambda函数的基本概念
- 掌握Lambda函数的语法和用法
- 能够在适当场景下使用Lambda函数

学徒注意事项：
- 重点关注Lambda函数与普通函数的区别
- 练习时注意Lambda函数的使用场景
- 可尝试结合内置函数使用Lambda
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨ 欢迎来到Lambda函数的神秘魔法世界！✨")
    for i in range(3):
        time.sleep(0.5)
        print("... 正在唤醒一次性魔法能量 ...")


show_magic_intro()

time.sleep(0.8)
print("\n===== 🪄 一次性魔法的秘密 =====")
print("在Python魔法学院中，有一种神秘的魔法可以瞬间创造、使用后就消失！")
print("这就是Lambda函数，也被称为一次性魔法或匿名函数！")

# 示例1：基本的Lambda魔法
time.sleep(1)
print("\n🧪 示例1：创建一个简单的Lambda魔法")
print("✨ Lambda魔法的基本形式：lambda 参数: 表达式")

# 创建一个简单的lambda函数
add_magic = lambda x, y: x + y

# 使用lambda函数
time.sleep(0.8)
print("\n🧙‍♂️ 使用加法魔法：")
result = add_magic(5, 3)
print(f"5 + 3 = {result}")

# 示例2：Lambda与普通函数的对比
time.sleep(1)
print("\n🧪 示例2：Lambda魔法与普通魔法的对比")
print("🔍 让我们看看Lambda魔法和普通魔法的区别：")


# 普通函数
def multiply_normal(x, y):
    return x * y


# Lambda函数
multiply_lambda = lambda x, y: x * y

# 两者对比
time.sleep(0.8)
print("\n普通乘法魔法：")
print(f"4 * 6 = {multiply_normal(4, 6)}")

print("\nLambda乘法魔法：")
print(f"4 * 6 = {multiply_lambda(4, 6)}")

print("\n📝 Lambda魔法的特点：")
print("1. 不需要使用def关键字定义")
print("2. 没有函数名（匿名函数）")
print("3. 只能包含一个表达式，不能包含复杂的代码块")
print("4. 表达式的结果就是返回值，不需要return关键字")
print("5. 适合用于简单的、一次性的操作")

# 示例3：Lambda魔法的瞬间使用
time.sleep(1)
print("\n🧪 示例3：Lambda魔法的瞬间使用")
print("⚡ Lambda魔法可以在需要时直接创造并使用，不需要事先命名！")

# 直接在需要的地方使用lambda函数
time.sleep(0.8)
print("\n🧙‍♂️ 瞬间创造并使用减法魔法：")
result = (lambda x, y: x - y)(10, 4)
print(f"10 - 4 = {result}")

# 示例4：Lambda魔法与内置函数的结合
time.sleep(1)
print("\n🧪 示例4：Lambda魔法与其他魔法工具的结合")
print("🔧 Lambda魔法最强大的地方是与Python的其他魔法工具结合使用！")

# 与map函数结合 - 对列表中的每个元素应用魔法
numbers = [1, 2, 3, 4, 5]
print("\n原始数字列表：", numbers)

# 使用map和lambda将每个数字加倍
magic_numbers = list(map(lambda x: x * 2, numbers))
print("使用加倍魔法后的列表：", magic_numbers)

# 与filter函数结合 - 筛选出符合条件的元素
# 使用filter和lambda筛选出偶数
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("筛选出的偶数：", even_numbers)

# 与sorted函数结合 - 自定义排序规则
# 自定义排序魔法物品列表
magic_items = ["魔法杖", "魔法书", "魔法药水", "魔法石", "魔法斗篷"]
print("\n原始魔法物品：", magic_items)

# 按照物品名称长度排序
items_sorted_by_length = sorted(magic_items, key=lambda x: len(x))
print("按名称长度排序后的物品：", items_sorted_by_length)

# 示例5：Lambda魔法与条件表达式的结合
time.sleep(1)
print("\n🧪 示例5：Lambda魔法与条件表达式的结合")
print("🔮 Lambda魔法可以包含简单的条件判断，增加魔法的灵活性！")

# 创建一个包含条件判断的lambda函数
grade_magic = lambda score: (
    "优秀"
    if score >= 90
    else "良好" if score >= 80 else "及格" if score >= 60 else "不及格"
)

# 使用这个lambda函数
time.sleep(0.8)
print("\n🧙‍♂️ 使用成绩评定魔法：")
print(f"成绩95分：{grade_magic(95)}")
print(f"成绩82分：{grade_magic(82)}")
print(f"成绩65分：{grade_magic(65)}")
print(f"成绩45分：{grade_magic(45)}")

# 示例6：在实际场景中使用Lambda魔法
time.sleep(1)
print("\n🧪 示例6：Lambda魔法的实际应用场景")
print("💼 让我们看看Lambda魔法在实际魔法工作中的应用！")

# 场景1：处理用户数据
wizards = [
    {"name": "哈利波特", "power": 95, "age": 17},
    {"name": "赫敏", "power": 98, "age": 17},
    {"name": "罗恩", "power": 85, "age": 17},
    {"name": "邓布利多", "power": 100, "age": 110},
]

print("\n魔法师列表：")
for wizard in wizards:
    print(
        f"  {wizard['name']} - 魔力值：{wizard['power']}, 年龄：{wizard['age']}"
    )

# 按照魔力值排序
wizards_sorted_by_power = sorted(
    wizards, key=lambda x: x["power"], reverse=True
)

print("\n按魔力值从高到低排序：")
for wizard in wizards_sorted_by_power:
    print(f"  {wizard['name']} - 魔力值：{wizard['power']}")

# 场景2：计算魔法消耗
spell_costs = [10, 15, 20, 5, 25]
mana_discount = 0.8  # 20%的魔力折扣

# 计算折扣后的魔力消耗
final_costs = list(map(lambda x: x * mana_discount, spell_costs))

print("\n原始魔法消耗：", spell_costs)
print(f"使用{mana_discount*100}%折扣后的消耗：", final_costs)

print("\n===== 🧙‍♂️ Lambda函数魔法总结 =====")
print("1. Lambda函数是一种小型的、匿名的函数，用lambda关键字定义")
print("2. 语法：lambda 参数: 表达式")
print("3. Lambda函数只能包含一个表达式，不能有复杂的代码块")
print("4. Lambda函数最适合用于简单的、一次性的操作")
print("5. Lambda函数常与map()、filter()、sorted()等函数结合使用")
print("6. Lambda函数可以包含简单的条件表达式，增加灵活性")
print("7. 记住：Lambda是一次性魔法，用完就消失，但在合适的场景下非常强大！")

print("\n🏆 恭喜！你已经掌握了神秘的Lambda一次性魔法！")
print("下一关：接受函数挑战，测试你的魔法实力！✨")
