"""🧩 函数与模块综合项目：魔法学院大冒险！

学习目标：
- 综合运用函数和模块的知识
- 学习如何组织和架构一个完整的项目
- 提升问题解决和代码实现能力

学徒注意事项：
- 重点关注项目的整体结构和功能划分
- 尝试理解每个函数的作用和调用关系
- 可根据自己的想法扩展游戏功能
"""

import random
import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨ 欢迎来到魔法学院大冒险！✨")
    for i in range(5):
        time.sleep(0.5)
        print("... 魔法学院的大门正在打开 ...")


show_magic_intro()

time.sleep(1)
print("\n===== 🧙‍♂️ 魔法学院大冒险 =====")
print("这是函数与模块的终极挑战！你将创建一个完整的魔法学院冒险游戏，")
print("综合运用所有学过的函数和模块知识。祝你好运，年轻的魔法师！")

# 首先，让我们定义一些必要的模块功能


# 模块1：角色创建与属性管理
def create_wizard(name, wizard_type):
    """创建一个魔法师角色"""
    # 根据魔法师类型设置不同的基础属性
    type_attributes = {
        "元素法师": {
            "health": 80,
            "mana": 120,
            "attack": 70,
            "defense": 50,
            "speed": 60,
        },
        "治疗师": {
            "health": 90,
            "mana": 130,
            "attack": 40,
            "defense": 60,
            "speed": 50,
        },
        "战斗法师": {
            "health": 100,
            "mana": 90,
            "attack": 90,
            "defense": 70,
            "speed": 55,
        },
        "幻术师": {
            "health": 70,
            "mana": 110,
            "attack": 60,
            "defense": 40,
            "speed": 80,
        },
    }

    # 获取基础属性
    base_attrs = type_attributes.get(wizard_type, type_attributes["元素法师"])

    # 创建角色字典
    wizard = {
        "name": name,
        "type": wizard_type,
        "health": base_attrs["health"],
        "max_health": base_attrs["health"],
        "mana": base_attrs["mana"],
        "max_mana": base_attrs["mana"],
        "attack": base_attrs["attack"],
        "defense": base_attrs["defense"],
        "speed": base_attrs["speed"],
        "level": 1,
        "experience": 0,
        "spells": [],
        "inventory": [],
    }

    # 根据魔法师类型授予初始咒语
    initial_spells = {
        "元素法师": ["火球术", "闪电术"],
        "治疗师": ["治愈术", "防护盾"],
        "战斗法师": ["魔法剑", "火焰冲击"],
        "幻术师": ["隐身术", "幻象"],
    }

    wizard["spells"] = initial_spells.get(wizard_type, ["基础魔法"])

    return wizard


# 模块2：咒语系统
class SpellSystem:
    """魔法咒语系统"""

    def __init__(self):
        # 定义所有可用的咒语
        self.spells = {
            "火球术": {
                "type": "attack",
                "damage": 30,
                "mana_cost": 15,
                "description": "释放一个炽热的火球",
            },
            "闪电术": {
                "type": "attack",
                "damage": 25,
                "mana_cost": 12,
                "description": "召唤一道闪电攻击敌人",
            },
            "治愈术": {
                "type": "heal",
                "heal_amount": 25,
                "mana_cost": 10,
                "description": "恢复自己的生命值",
            },
            "防护盾": {
                "type": "defense",
                "defense_boost": 15,
                "mana_cost": 8,
                "description": "增加自己的防御力",
            },
            "魔法剑": {
                "type": "attack",
                "damage": 20,
                "mana_cost": 5,
                "description": "用魔法强化的剑攻击",
            },
            "火焰冲击": {
                "type": "attack",
                "damage": 40,
                "mana_cost": 20,
                "description": "释放强大的火焰冲击",
            },
            "隐身术": {
                "type": "utility",
                "mana_cost": 15,
                "description": "暂时隐身避开敌人",
            },
            "幻象": {
                "type": "utility",
                "mana_cost": 10,
                "description": "创造一个幻象迷惑敌人",
            },
            "基础魔法": {
                "type": "attack",
                "damage": 10,
                "mana_cost": 5,
                "description": "最基础的魔法攻击",
            },
        }

    def get_spell(self, spell_name):
        """获取一个咒语的信息"""
        return self.spells.get(spell_name, None)

    def cast_spell(self, caster, spell_name, target=None):
        """施放一个咒语"""
        spell = self.get_spell(spell_name)

        # 检查咒语是否存在
        if not spell:
            print(f"❌ 未知的咒语：{spell_name}")
            return False

        # 检查魔法师是否会这个咒语
        if spell_name not in caster["spells"]:
            print(f"❌ {caster['name']} 还不会 {spell_name} 咒语！")
            return False

        # 检查魔力是否足够
        if caster["mana"] < spell["mana_cost"]:
            print(f"❌ {caster['name']} 的魔力不足，无法施放 {spell_name}！")
            return False

        # 消耗魔力
        caster["mana"] -= spell["mana_cost"]

        # 根据咒语类型执行不同的效果
        if spell["type"] == "attack" and target:
            # 计算实际伤害（考虑防御力）
            damage = max(1, spell["damage"] - (target["defense"] // 5))
            target["health"] = max(0, target["health"] - damage)
            print(
                f"🔥 {caster['name']} 施放了 {spell_name}，对 {target['name']} 造成了 {damage} 点伤害！"
            )

        elif spell["type"] == "heal":
            # 治疗效果
            heal_amount = spell["heal_amount"]
            caster["health"] = min(
                caster["max_health"], caster["health"] + heal_amount
            )
            print(
                f"💖 {caster['name']} 施放了 {spell_name}，恢复了 {heal_amount} 点生命值！"
            )

        elif spell["type"] == "defense":
            # 防御提升效果
            caster["defense"] += spell["defense_boost"]
            defense_boost = spell["defense_boost"]
            print(
                f"🛡️ {caster['name']} 施放了 {spell_name}，防御力提升了 {defense_boost} 点！"
            )

        elif spell["type"] == "utility":
            # 实用效果
            print(
                f"✨ {caster['name']} 施放了 {spell_name}！{spell['description']}"
            )

        return True


# 模块3：战斗系统
def battle(wizard, enemy, spell_system):
    """魔法师与敌人之间的战斗"""
    print(f"\n⚔️ {wizard['name']} 与 {enemy['name']} 展开了战斗！⚔️")

    # 战斗循环
    while wizard["health"] > 0 and enemy["health"] > 0:
        # 显示双方状态
        print(
            f"\n{wizard['name']} - HP: {wizard['health']}/{wizard['max_health']}, MP: {wizard['mana']}/{wizard['max_mana']}"
        )
        print(f"{enemy['name']} - HP: {enemy['health']}/{enemy['max_health']}")

        # 决定攻击顺序（基于速度）
        if wizard["speed"] >= enemy["speed"]:
            # 魔法师先攻
            player_turn(wizard, enemy, spell_system)
            if enemy["health"] > 0:
                enemy_turn(enemy, wizard)
        else:
            # 敌人先攻
            enemy_turn(enemy, wizard)
            if wizard["health"] > 0:
                player_turn(wizard, enemy, spell_system)

    # 战斗结果
    if wizard["health"] > 0:
        print(f"\n🏆 恭喜！{wizard['name']} 获得了胜利！🏆")
        # 获得经验值
        exp_gained = enemy.get("experience", 50)
        wizard["experience"] += exp_gained
        print(f"📈 获得了 {exp_gained} 点经验值！")

        # 检查是否升级
        check_level_up(wizard)
        return True
    else:
        print(f"\n💀 {wizard['name']} 在战斗中失败了...💀")
        return False


# 玩家回合函数
def player_turn(wizard, enemy, spell_system):
    """玩家的回合"""
    print(f"\n🧙‍♂️ {wizard['name']} 的回合！")
    print("可选咒语：")

    # 显示可用咒语
    for i, spell in enumerate(wizard["spells"], 1):
        spell_info = spell_system.get_spell(spell)
        print(
            f"{i}. {spell} - {spell_info['description']} (MP消耗: {spell_info['mana_cost']})"
        )

    # 这里我们简化为自动选择一个可用的咒语
    # 实际游戏中可以让玩家输入选择
    for spell in wizard["spells"]:
        spell_info = spell_system.get_spell(spell)
        if wizard["mana"] >= spell_info["mana_cost"]:
            spell_system.cast_spell(wizard, spell, enemy)
            break
    else:
        # 如果没有足够魔力的咒语，使用物理攻击
        attack = max(1, wizard["attack"] - (enemy["defense"] // 10))
        enemy["health"] = max(0, enemy["health"] - attack)
        print(
            f"👊 {wizard['name']} 使用了物理攻击，对 {enemy['name']} 造成了 {attack} 点伤害！"
        )


# 敌人回合函数
def enemy_turn(enemy, wizard):
    """敌人的回合"""
    print(f"\n👹 {enemy['name']} 的回合！")
    # 简单的敌人AI：随机攻击
    attack = max(1, enemy["attack"] - (wizard["defense"] // 10))
    wizard["health"] = max(0, wizard["health"] - attack)
    print(
        f"👹 {enemy['name']} 发动了攻击，对 {wizard['name']} 造成了 {attack} 点伤害！"
    )


# 检查升级函数
def check_level_up(wizard):
    """检查角色是否升级"""
    # 简单的升级逻辑
    level_thresholds = [0, 100, 250, 500, 1000, 2000]

    while (
        wizard["level"] < len(level_thresholds)
        and wizard["experience"] >= level_thresholds[wizard["level"]]
    ):

        wizard["level"] += 1
        print(
            f"✨ {wizard['name']} 升级了！现在是 {wizard['level']} 级魔法师！✨"
        )

        # 升级属性
        wizard["max_health"] += 20
        wizard["health"] = wizard["max_health"]
        wizard["max_mana"] += 15
        wizard["mana"] = wizard["max_mana"]
        wizard["attack"] += 5
        wizard["defense"] += 5
        wizard["speed"] += 3

        print("属性提升：")
        print(f"  生命值 +20, 魔力值 +15, 攻击力 +5, 防御力 +5, 速度 +3")


# 模块4：冒险系统
def adventure(wizard):
    """魔法学院冒险主函数"""
    print(f"\n🚀 {wizard['name']} 的魔法冒险开始了！")

    # 创建咒语系统
    spell_system = SpellSystem()

    # 定义可能遇到的敌人
    enemies = [
        {
            "name": "小火龙",
            "health": 60,
            "attack": 25,
            "defense": 15,
            "speed": 40,
            "experience": 30,
        },
        {
            "name": "黑暗精灵",
            "health": 80,
            "attack": 30,
            "defense": 20,
            "speed": 50,
            "experience": 40,
        },
        {
            "name": "石像怪",
            "health": 100,
            "attack": 20,
            "defense": 30,
            "speed": 20,
            "experience": 50,
        },
        {
            "name": "巫师学徒",
            "health": 70,
            "attack": 25,
            "defense": 15,
            "speed": 45,
            "experience": 35,
        },
    ]

    # 冒险的天数
    days = 3

    for day in range(1, days + 1):
        print(f"\n===== 第 {day} 天的冒险 =====")
        print(f"{wizard['name']} 离开了魔法学院，开始了新一天的冒险...")

        # 随机事件
        event_type = random.choice(["战斗", "发现宝藏", "遇到朋友", "休息"])

        if event_type == "战斗":
            # 随机遇到一个敌人
            enemy = random.choice(
                enemies
            ).copy()  # 复制敌人数据，避免修改原数据
            battle(wizard, enemy, spell_system)

        elif event_type == "发现宝藏":
            # 发现宝藏
            treasure_type = random.choice(["恢复药水", "魔力药水", "新咒语"])
            print(
                f"💎 {wizard['name']} 发现了一个宝藏！里面有：{treasure_type}"
            )

            if treasure_type == "恢复药水":
                heal_amount = 30
                wizard["health"] = min(
                    wizard["max_health"], wizard["health"] + heal_amount
                )
                print(f"💖 使用了恢复药水，恢复了 {heal_amount} 点生命值！")

            elif treasure_type == "魔力药水":
                mana_amount = 25
                wizard["mana"] = min(
                    wizard["max_mana"], wizard["mana"] + mana_amount
                )
                print(f"✨ 使用了魔力药水，恢复了 {mana_amount} 点魔力值！")

            elif treasure_type == "新咒语":
                # 所有可用咒语
                all_spells = list(spell_system.spells.keys())
                # 过滤掉已经会的咒语
                new_spells = [
                    spell
                    for spell in all_spells
                    if spell not in wizard["spells"]
                ]

                if new_spells:
                    new_spell = random.choice(new_spells)
                    wizard["spells"].append(new_spell)
                    print(f"📜 学会了新咒语：{new_spell}！")
                else:
                    print("📜 已经学会了所有可用的咒语！")

        elif event_type == "遇到朋友":
            # 遇到朋友
            friends = ["赫敏", "哈利波特", "罗恩", "邓布利多", "斯内普"]
            friend = random.choice(friends)
            print(f"👋 {wizard['name']} 遇到了朋友 {friend}！")
            print(f"{friend} 为你恢复了一些生命值和魔力值。")

            # 恢复一些属性
            heal_amount = 20
            mana_amount = 15
            wizard["health"] = min(
                wizard["max_health"], wizard["health"] + heal_amount
            )
            wizard["mana"] = min(
                wizard["max_mana"], wizard["mana"] + mana_amount
            )

        elif event_type == "休息":
            # 休息恢复
            print(f"😴 {wizard['name']} 找到了一个安全的地方休息。")
            wizard["health"] = wizard["max_health"]
            wizard["mana"] = wizard["max_mana"]
            print(f"💖 完全恢复了生命值和魔力值！")

        # 每天结束时显示状态
        print(f"\n📊 {wizard['name']} 的当前状态：")
        print(f"  等级: {wizard['level']}")
        print(f"  经验值: {wizard['experience']}")
        print(f"  生命值: {wizard['health']}/{wizard['max_health']}")
        print(f"  魔力值: {wizard['mana']}/{wizard['max_mana']}")
        print(f"  攻击力: {wizard['attack']}")
        print(f"  防御力: {wizard['defense']}")
        print(f"  速度: {wizard['speed']}")
        print(f"  已学咒语: {', '.join(wizard['spells'])}")

        # 冒险结束条件：生命值为0
        if wizard["health"] <= 0:
            print("\n❌ 冒险被迫终止...")
            break

        # 继续冒险前的暂停
        time.sleep(1)

    # 冒险结束
    print("\n===== 冒险结束 =====")
    print(f"🏆 {wizard['name']} 的魔法学院冒险结束了！")
    print(f"最终等级：{wizard['level']}")
    print(f"获得的总经验值：{wizard['experience']}")
    print(f"学会的咒语数量：{len(wizard['spells'])}")


# 主程序：启动魔法学院大冒险
def main():
    """魔法学院大冒险主程序"""
    print("\n🧙‍♂️ 欢迎来到Python魔法学院！🧙‍♀️")

    # 获取玩家输入（这里简化处理）
    # 在实际程序中，这里可以让玩家输入自己的名字和选择魔法师类型
    player_name = "小魔法师"
    wizard_types = ["元素法师", "治疗师", "战斗法师", "幻术师"]
    player_type = random.choice(wizard_types)

    print(f"\n你好，{player_name}！你选择成为一名 {player_type}。")

    # 创建玩家角色
    player = create_wizard(player_name, player_type)

    # 显示初始状态
    print("\n你的初始状态：")
    print(f"  生命值: {player['health']}")
    print(f"  魔力值: {player['mana']}")
    print(f"  攻击力: {player['attack']}")
    print(f"  防御力: {player['defense']}")
    print(f"  速度: {player['speed']}")
    print(f"  初始咒语: {', '.join(player['spells'])}")

    # 开始冒险
    print("\n准备好开始你的魔法冒险了吗？")
    time.sleep(1)
    adventure(player)

    print("\n🎉 恭喜你完成了魔法学院大冒险项目！🎉")
    print("这个项目综合运用了函数定义、参数传递、返回值、递归、lambda函数、")
    print("模块导入等知识，同时还包含了面向对象编程的基本思想。")
    print("你现在已经是一名掌握了函数与模块高级魔法的魔法师了！")


# 启动游戏
if __name__ == "__main__":
    main()
