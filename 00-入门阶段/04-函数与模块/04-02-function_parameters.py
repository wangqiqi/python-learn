"""🧩 函数参数：魔法咒语的配料秘方

学习目标：
- 掌握Python函数的不同参数类型
- 理解位置参数、默认参数、关键字参数的使用方法
- 能够灵活运用*args和**kwargs处理可变参数

学徒注意事项：
- 重点关注不同参数类型的传递规则
- 练习时注意参数的顺序和命名
- 可尝试组合使用不同类型的参数
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨ 欢迎来到函数参数的魔法世界！✨")
    for i in range(3):
        time.sleep(0.5)
        print("... 正在解锁参数魔法 ...")


show_magic_intro()

time.sleep(0.8)
print("\n===== 📦 魔法配料的种类 =====")
print("就像不同的魔法需要不同的配料一样，Python函数也可以接受不同类型的参数！")

# 示例1：位置参数 - 基本魔法配料
time.sleep(1)
print("\n🧪 示例1：位置参数 - 按顺序添加魔法配料")


def create_potion(primary, secondary, effect):
    """使用三种配料制作魔法药水"""
    print(f"⚗️ 正在准备魔法药水...")
    print(f"  主材料: {primary}")
    print(f"  辅助材料: {secondary}")
    print(f"  正在施展魔法，赋予药水{effect}效果...")
    print(f"✨ {primary}+{secondary} = {effect}药水制作完成！")


# 按位置传递参数
time.sleep(0.8)
create_potion("龙涎香", "月光草", "治疗")

# 示例2：默认参数 - 常用魔法配料
time.sleep(1)
print("\n🧪 示例2：默认参数 - 预设常用的魔法配料")


def cast_spell(spell_name, power=10):
    """施展指定强度的魔法咒语，默认为10级"""
    print(f"📜 打开魔法书，翻到'{spell_name}'咒语页面...")
    print(f"✨ 施展 '{spell_name}' 魔法，强度：{power}！")

    # 根据魔法强度给出不同的效果描述
    if power < 20:
        print("💫 魔法效果温和，适合练习使用。")
    elif power < 50:
        print("🌟 魔法效果显著，可以应对大多数情况。")
    else:
        print("🔥 小心！这是高级魔法，威力强大！")


# 使用默认参数
time.sleep(0.8)
cast_spell("小火球")

# 覆盖默认参数
time.sleep(0.8)
cast_spell("大火球", 50)

# 示例3：关键字参数 - 精确指定魔法配料
time.sleep(1)
print("\n🧪 示例3：关键字参数 - 明确指定每种配料")


def describe_creature(name, type="dragon", color="red"):
    """描述一个魔法生物"""
    print(f"🐉 发现了一只魔法生物！")
    print(f"  名称: {name}")
    print(f"  种类: {type}")
    print(f"  颜色: {color}")


# 使用关键字参数可以改变参数的顺序
time.sleep(0.8)
describe_creature(name="夜骐", type="飞马", color="黑色")

time.sleep(0.8)
describe_creature(color="金色", name="凤凰", type="神鸟")

# 示例4：可变参数 *args - 灵活的魔法口袋
time.sleep(1)
print("\n🧪 示例4：可变参数 *args - 能装很多东西的魔法口袋")


def collect_ingredients(*ingredients):
    """收集任意数量的魔法材料"""
    print("👜 打开魔法口袋，准备收集材料...")
    for i, ingredient in enumerate(ingredients, 1):
        print(f"  {i}. 放入 {ingredient}")
    print(f"✨ 成功收集了{len(ingredients)}种魔法材料！")


# 传入任意数量的参数
time.sleep(0.8)
collect_ingredients("凤凰羽毛", "独角兽角", "精灵尘")

time.sleep(0.8)
collect_ingredients("钻石粉末", "彩虹碎片", "星辰沙", "深海珍珠")

# 示例5：关键字可变参数 **kwargs - 带标签的魔法口袋
time.sleep(1)
print("\n🧪 示例5：关键字可变参数 **kwargs - 带标签的魔法物品")


def create_character(**attributes):
    """创建一个带有各种属性的魔法角色"""
    print("🎭 正在创造一个新的魔法角色...")
    print("  属性列表:")
    for attr, value in attributes.items():
        print(f"    {attr}: {value}")
    print("✨ 魔法角色创建完成！")


# 传递任意数量的关键字参数
time.sleep(0.8)
create_character(name="甘道夫", role="巫师", level=99, weapon="法杖")

time.sleep(0.8)
create_character(
    name="精灵射手",
    role="弓箭手",
    level=75,
    weapon="长弓",
    special_skill="精准射击",
)

print("\n===== 🧙‍♂️ 参数魔法总结 =====")
print("1. 位置参数：按顺序传递的基本配料")
print("2. 默认参数：预设常用的配料用量")
print("3. 关键字参数：明确指定每种配料的用途")
print("4. 可变参数 *args：能装任意数量物品的魔法口袋")
print("5. 关键字可变参数 **kwargs：带标签的魔法口袋")

print("\n🏆 恭喜！你已经掌握了各种函数参数的使用方法！")
print("下一关：学习如何获取魔法咒语的成果（返回值）！✨")
