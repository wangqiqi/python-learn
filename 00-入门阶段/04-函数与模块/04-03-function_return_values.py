"""🧩 函数返回值：魔法咒语的成果收集

学习目标：
- 掌握Python函数返回值的使用方法
- 理解如何从函数中获取和处理返回值
- 了解多个返回值的处理方式

学徒注意事项：
- 重点关注return语句的使用
- 练习时注意变量的接收和处理
- 可尝试返回不同类型的数据
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨ 欢迎来到函数返回值的魔法世界！✨")
    for i in range(3):
        time.sleep(0.5)
        print("... 正在解锁返回值魔法 ...")


show_magic_intro()

time.sleep(0.8)
print("\n===== 🎁 魔法的成果输出 =====")
print(
    "每一个魔法咒语都会产生一个结果，函数的返回值就是收集这个魔法成果的方式！"
)

# 示例1：带返回值的简单函数
time.sleep(1)
print("\n🧪 示例1：带返回值的魔法计算")


def calculate_spell_power(base, multiplier):
    """计算魔法咒语的最终威力"""
    print(f"🔮 正在计算魔法威力：基础值 {base} × 乘数 {multiplier}")
    total_power = base * multiplier
    print(f"✨ 魔法计算完成！")
    return total_power  # 返回计算结果


# 调用函数并获取返回值
time.sleep(0.8)
spell_power = calculate_spell_power(10, 3)
print(f"🎯 魔法的最终威力是：{spell_power}！")

# 示例2：返回值的应用
time.sleep(1)
print("\n🧪 示例2：魔法成果的应用")


def create_magic_crystal(quality):
    """根据品质创建不同的魔法水晶"""
    print(f"💎 正在根据品质 '{quality}' 创造魔法水晶...")

    if quality == "普通":
        return "💠 普通魔法水晶"
    elif quality == "稀有":
        return "✨ 稀有魔法水晶"
    elif quality == "史诗":
        return "🌟 史诗魔法水晶"
    elif quality == "传说":
        return "🌈 传说魔法水晶"
    else:
        return "❓ 未知品质的水晶"


# 使用返回值进行决策
time.sleep(0.8)
crystal = create_magic_crystal("史诗")
print(f"🎁 获得了：{crystal}！")

# 根据返回值进行不同的操作
if "传说" in crystal:
    print("🎉 恭喜你获得了传说级宝物！")
elif "史诗" in crystal:
    print("👏 这是非常珍贵的史诗级宝物！")
elif "稀有" in crystal:
    print("👍 稀有宝物，继续加油！")
else:
    print("💪 继续收集，你会获得更高级的宝物！")

# 示例3：返回多个值的函数
time.sleep(1)
print("\n🧪 示例3：强大的魔法，多个成果")


def treasure_hunt():
    """探索宝藏，返回多种宝物"""
    print("🔍 正在探索古老的宝藏...")
    time.sleep(0.8)
    print("🏆 发现了一个神秘的宝箱！")
    time.sleep(0.8)
    print("✨ 宝箱打开了，里面有很多宝物！")

    # 模拟发现的宝物
    gold = 100
    gems = 5
    magic_item = "隐身斗篷"

    # 同时返回多个值
    return gold, gems, magic_item


# 收集多个魔法成果
time.sleep(0.8)
treasure_gold, treasure_gems, treasure_item = treasure_hunt()

print("\n🎁 宝藏清单：")
print(f"💰 获得金币：{treasure_gold}")
print(f"💎 获得宝石：{treasure_gems}")
print(f"🪄 获得魔法物品：{treasure_item}")

# 示例4：返回值的高级应用
time.sleep(1)
print("\n🧪 示例4：魔法成果的连锁反应")


def prepare_ingredients():
    """准备魔法材料"""
    print("🧪 正在准备魔法材料...")
    return ["龙涎香", "月光草", "凤凰羽毛"]


def mix_ingredients(ingredients):
    """混合魔法材料"""
    print(f"🔮 正在混合材料：{', '.join(ingredients)}")
    return f"{'+'.join(ingredients)}的混合物"


def create_potion(mixture):
    """用混合物创造药水"""
    print(f"⚗️ 正在用{mixture}制作魔法药水...")
    return "🌟 高级治疗药水"


# 返回值的连锁使用
time.sleep(0.8)
final_potion = create_potion(mix_ingredients(prepare_ingredients()))
print(f"✨ 最终成品：{final_potion}！")

print("\n===== 🧙‍♂️ 返回值魔法总结 =====")
print("1. 使用return语句可以让函数返回一个结果")
print("2. 返回值可以是任何Python数据类型")
print("3. 函数可以同时返回多个值，用逗号分隔")
print("4. 可以将返回值赋值给变量，也可以直接使用")
print("5. 返回值可以在函数之间传递，形成连锁反应")

print("\n🏆 恭喜！你已经掌握了函数返回值的使用方法！")
print("下一关：学习如何为你的魔法咒语编写说明书（文档字符串）！✨")
