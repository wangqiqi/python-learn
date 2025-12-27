# -*- coding: utf-8 -*-
"""🧙‍♂️ 互动挑战：创建你自己的魔法装饰器！ ✨

学习目标：
- 掌握装饰器的核心设计思想和实现方法
- 能够独立设计并实现实用的魔法装饰器
- 理解装饰器在实际编程中的应用场景和价值

学徒注意事项：
- 重点关注每个装饰器的设计思路和实现细节
- 尝试修改和扩展示例代码，创建自己的魔法装饰器
- 思考如何将装饰器应用到你的实际项目中
"""

import functools
import os
import random
import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院欢迎动画"""
    print("\n" + "*" * 50)
    print("✨" * 20 + " 欢迎来到魔法学院装饰器挑战室！ " + "✨" * 20)
    print("*" * 50)
    print("在这个魔法空间里，你将通过完成一系列挑战来提升你的装饰器魔法技能！")
    print("准备好你的魔法书和魔杖，开始今天的训练吧！\n")
    time.sleep(1.5)


show_magic_intro()


# 清屏函数
def clear_screen():
    """根据操作系统类型清屏"""
    # Windows使用'cls'命令，Linux/Mac使用'clear'命令
    os.system("cls" if os.name == "nt" else "clear")


# 互动挑战介绍
def show_challenges():
    """展示所有装饰器魔法挑战

    功能：向学徒展示当前章节的所有挑战内容和目标
    返回值：无
    """
    print("📜 第五章：互动挑战 - 创建你自己的魔法装饰器！\n")
    print("💡 挑战1：创建一个可以记录魔法咒语施展次数的装饰器")
    print("💡 挑战2：创建一个可以测量魔法咒语成功率的装饰器")
    print("💡 挑战3：创建一个可以为魔法咒语添加随机效果的装饰器\n")


# 挑战1示例解答：计数装饰器
def challenge_1():
    """挑战1的示例解答：计数装饰器

    功能：展示如何创建一个记录魔法咒语施展次数的装饰器
    返回值：无
    """
    print("[挑战1示例解答] 计数装饰器：")
    print(
        "\n💡 这个装饰器可以帮助我们追踪每个魔法咒语的使用频率，非常适合魔法研究！"
    )

    def magic_counter(spell):
        """记录魔法咒语施展次数的装饰器

        魔法功能：为魔法咒语添加计数器，自动记录并显示每次咒语的使用次数

        参数：
            spell (function): 要被装饰的魔法咒语函数
        返回值：
            function: 带有计数功能的装饰后函数

        示例：
            >>> @magic_counter
            ... def teleport_spell(location):
            ...     return f"🌀 已传送到{location}！"
            >>> teleport_spell("森林")
            📊 魔法teleport_spell已被施展1次
            '🌀 已传送到森林！'
            >>> teleport_spell("城市")
            📊 魔法teleport_spell已被施展2次
            '🌀 已传送到城市！'
        """

        @functools.wraps(spell)
        def wrapper(*args, **kwargs):
            wrapper.cast_count += 1
            print(f"📊 魔法{spell.__name__}已被施展{wrapper.cast_count}次")
            return spell(*args, **kwargs)

        wrapper.cast_count = 0  # 初始化计数器
        return wrapper

    @magic_counter
    def teleport_spell(location):
        """传送魔法

        参数：
            location (str): 目标地点
        返回值：
            str: 传送结果描述
        """
        return f"🌀 已传送到{location}！"

    # 测试计数装饰器
    print(teleport_spell("森林"))
    print(teleport_spell("城市"))
    print(teleport_spell("海岛"))

    # 互动问答环节
    input("\n✨ 想知道这个装饰器的工作原理吗？按下回车键继续...\n")
    print("💡 装饰器工作原理：")
    print("1. 装饰器接收一个函数作为参数（这里是teleport_spell）")
    print("2. 在装饰器内部定义一个wrapper函数来包装原函数")
    print("3. wrapper函数在执行原函数前后可以添加额外的功能（这里是计数）")
    print("4. 最后返回wrapper函数，替换原函数\n")


# 挑战2示例解答：成功率测量装饰器
def challenge_2():
    """挑战2的示例解答：成功率测量装饰器

    功能：展示如何创建一个测量魔法咒语成功率的装饰器
    返回值：无
    """
    print("[挑战2示例解答] 成功率测量装饰器：")
    print(
        "\n💡 这个装饰器可以帮助我们评估魔法咒语的稳定性和可靠性，非常适合危险魔法的测试！"
    )

    def success_rate_tracker(spell):
        """跟踪魔法咒语成功率的装饰器

        魔法功能：为魔法咒语添加成功率跟踪系统，自动记录并显示魔法的成功率、成功次数和失败次数

        参数：
            spell (function): 要被装饰的魔法咒语函数
        返回值：
            function: 带有成功率跟踪功能的装饰后函数

        示例：
            >>> @success_rate_tracker
            ... def risky_illusion_spell(target, difficulty=50):
            ...     if random.randint(1, 100) > difficulty:
            ...         raise ValueError("幻术被识破！")
            ...     return f"✨ 成功对{target}施展幻术！"
            >>> risky_illusion_spell("敌人", difficulty=70)
            📊 魔法risky_illusion_spell的成功率: 100% (1/1)
            '✨ 成功对敌人施展幻术！'
        """

        @functools.wraps(spell)
        def wrapper(*args, **kwargs):
            wrapper.total_attempts += 1
            try:
                result = spell(*args, **kwargs)
                wrapper.successful_attempts += 1
                success_rate = (
                    wrapper.successful_attempts / wrapper.total_attempts
                ) * 100
                print(
                    f"✅ 魔法{spell.__name__}施展成功！当前成功率：{success_rate:.1f}%"
                )
                return result
            except Exception as e:
                print(f"❌ 魔法{spell.__name__}施展失败：{str(e)}")
                raise

        # 初始化统计数据
        wrapper.total_attempts = 0
        wrapper.successful_attempts = 0
        return wrapper

    @success_rate_tracker
    def risky_illusion_spell(target, difficulty=50):
        """一个有失败风险的幻术魔法

        参数：
            target (str): 目标对象
            difficulty (int): 难度值(1-100)，值越高越容易成功
        返回值：
            str: 幻术施展结果
        异常：
            ValueError: 当幻术被目标识破时抛出
        """
        # 模拟魔法失败的可能性
        if random.randint(1, 100) > difficulty:
            raise ValueError("幻术魔法失败，目标识破了你的魔法！")
        return f"✨ 成功对{target}施展了幻术魔法！"

    # 测试成功率装饰器
    print("让我们尝试施展几次有风险的幻术魔法，看看成功率如何...")
    for _ in range(5):
        try:
            risky_illusion_spell("敌人", difficulty=70)
        except ValueError:
            pass

    # 互动问答环节
    input(
        "\n✨ 你想知道如何调整这个装饰器来记录更多统计数据吗？按下回车键继续...\n"
    )
    print("💡 装饰器扩展建议：")
    print("1. 可以添加记录每次成功/失败的详细信息")
    print("2. 可以实现成功率可视化功能，生成魔法性能图表")
    print("3. 可以添加自动调整魔法参数的功能，优化成功率\n")


# 挑战3示例解答：随机效果装饰器
def challenge_3():
    """挑战3的示例解答：随机效果装饰器

    功能：展示如何创建一个为魔法咒语添加随机增强效果的装饰器
    返回值：无
    """
    print("[挑战3示例解答] 随机效果装饰器：")
    print(
        "\n💡 这个装饰器可以给魔法咒语增加随机性和趣味性，让战斗更加变幻莫测！"
    )

    def random_enhancement(spell):
        """为魔法咒语添加随机增强效果的装饰器

        魔法功能：为魔法咒语注入混沌魔法元素，每次施法时随机获得一种特殊增强效果

        参数：
            spell (function): 要被装饰的魔法咒语函数
        返回值：
            function: 带有随机增强效果的装饰后函数

        示例：
            >>> @random_enhancement
            ... def variable_power_spell(target, power=10):
            ...     return f"🎯 对{target}造成了{power}点伤害！"
            >>> variable_power_spell("黑暗生物", power=20)
            ✨ 魔法variable_power_spell获得了🔥 火焰强化！攻击力从20提升到24
            '🎯 对黑暗生物造成了24点伤害！'
        """
        enhancements = [
            ("🔥 火焰强化", 1.2),
            ("💨 风之加速", 1.1),
            ("💧 水流增幅", 1.3),
            ("⚡ 雷电冲击", 1.4),
            ("🌿 自然祝福", 1.25),
            ("无特殊效果", 1.0),
        ]

        @functools.wraps(spell)
        def wrapper(*args, **kwargs):
            # 随机选择一个增强效果
            enhancement_name, multiplier = random.choice(enhancements)

            # 如果有攻击力参数，进行增强
            if "power" in kwargs:
                original_power = kwargs["power"]
                enhanced_power = int(original_power * multiplier)
                kwargs["power"] = enhanced_power
                print(
                    f"✨ 魔法{spell.__name__}获得了{enhancement_name}！攻击力从{original_power}提升到{enhanced_power}"
                )
            else:
                print(f"✨ 魔法{spell.__name__}获得了{enhancement_name}！")

            return spell(*args, **kwargs)

        return wrapper

    @random_enhancement
    def variable_power_spell(target, power=10):
        """一个可以随机获得增强效果的可变威力魔法

        参数：
            target (str): 目标生物
            power (int): 基础攻击力
        返回值：
            str: 攻击结果描述
        """
        return f"🎯 对{target}造成了{power}点伤害！"

    # 测试随机效果装饰器
    print("让我们看看这个魔法会获得什么随机效果...")
    for _ in range(3):
        print(variable_power_spell("黑暗生物", power=20))

    # 互动问答环节
    input("\n✨ 你想设计一个属于自己的随机效果装饰器吗？按下回车键继续...\n")
    print("💡 创意挑战：")
    print("1. 尝试添加负面效果的可能性，让魔法更加真实")
    print("2. 可以根据不同类型的魔法，定制专属的增强效果池")
    print("3. 可以设计一个随时间变化的动态效果系统\n")


# 完成挑战后的结束语
def magic_completion():
    """显示挑战完成后的结束语

    功能：向成功完成挑战的学徒表示祝贺并提供下一步学习建议
    返回值：无
    """
    print("=" * 50)
    print("🌟 恭喜你完成了魔法学院装饰器挑战室的所有任务！ 🌟")
    print(
        "🏆 你现在已经掌握了强大的装饰器魔法，可以为任何普通函数赋予神奇的能力！"
    )
    print("=" * 50)
    print("\n📚 下一步学习建议：")
    print("1. 尝试在你的实际项目中应用装饰器魔法")
    print("2. 探索更多高级装饰器模式和最佳实践")
    print("3. 研究Python标准库中使用的装饰器实现\n")
    print(
        "✨ 记住，真正的魔法在于不断地实践和创新！继续努力吧，年轻的魔法师！\n"
    )


if __name__ == "__main__":
    """装饰器互动挑战入口点

    功能：启动装饰器互动挑战，依次展示并运行三个装饰器挑战示例
    包含：挑战介绍、互动问答、清屏功能和知识小测试
    """
    show_challenges()

    # 等待用户准备就绪
    input("准备好了吗？按下回车键开始挑战...\n")
    clear_screen()

    challenge_1()
    input("\n✨ 准备好进行下一个挑战了吗？按下回车键继续...\n")
    clear_screen()

    challenge_2()
    input("\n✨ 最后一个挑战！按下回车键继续...\n")
    clear_screen()

    challenge_3()

    # 显示完成信息
    magic_completion()

    # 魔法知识小测试
    print("🧪 魔法知识小测试：")

    # 问题1
    print("\n问题1：装饰器的核心设计思想是什么？")
    print("1. 直接修改原函数代码")
    print("2. 在不改变原函数代码的前提下，动态地给函数添加功能")
    print("3. 替换原函数为新函数")

    answer1 = input("请输入你的答案(1/2/3): ")
    if answer1 == "2":
        print(
            "🎉 回答正确！装饰器的核心就是在不修改原函数代码的情况下增强其功能！"
        )
    else:
        print(
            "💡 正确答案是2。装饰器的核心是在不改变原函数代码的前提下，动态地增强函数功能。"
        )

    # 问题2
    print("\n问题2：以下哪个不是装饰器的常见应用场景？")
    print("1. 性能测试")
    print("2. 输入验证")
    print("3. 替换函数核心逻辑")

    answer2 = input("请输入你的答案(1/2/3): ")
    if answer2 == "3":
        print("🎉 回答正确！装饰器不应该替换函数的核心逻辑，只是增强其功能！")
    else:
        print("💡 正确答案是3。装饰器的目的是增强功能而非替换核心逻辑。")

    # 问题3
    print("\n问题3：functools.wraps装饰器的作用是什么？")
    print("1. 增加函数的执行速度")
    print("2. 保留原函数的元数据（如函数名、文档字符串等）")
    print("3. 使函数能够接收更多参数")

    answer3 = input("请输入你的答案(1/2/3): ")
    if answer3 == "2":
        print("🎉 回答正确！functools.wraps可以保留原函数的重要元数据！")
    else:
        print(
            "💡 正确答案是2。functools.wraps的主要作用是保留原函数的元数据。"
        )

    # 计算得分
    score = 0
    if answer1 == "2":
        score += 1
    if answer2 == "3":
        score += 1
    if answer3 == "2":
        score += 1

    print(f"\n🏆 你的测试得分：{score}/3")
    if score == 3:
        print("✨ 太棒了！你是装饰器魔法大师！")
    elif score >= 2:
        print("✨ 表现不错！再多加练习就能成为装饰器专家！")
    else:
        print("✨ 别灰心！继续学习，装饰器魔法的奥秘等着你去探索！")

    print(
        "\n感谢参加魔法学院装饰器挑战室！期待下次与你一起探索更多Python魔法！\n"
    )
