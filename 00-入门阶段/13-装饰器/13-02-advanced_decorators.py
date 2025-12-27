# -*- coding: utf-8 -*-
"""魔法主题标题：中级魔法符文师 - 高级装饰器咒语

学习目标：
- 掌握带参数的装饰器的编写方法
- 理解多个装饰器叠加的执行顺序
- 学会使用functools.wraps保留原函数的元数据
- 了解装饰器的高级应用技巧

学徒注意事项：
- 带参数的装饰器本质上是一个返回装饰器的函数
- 多个装饰器叠加时，执行顺序是从下到上(从内到外)
- functools.wraps可以帮助保留原函数的名称、文档字符串等元数据
"""

import functools
import os
import sys
import time


# 清屏函数
def clear_screen():
    """清理屏幕的魔法

    根据操作系统类型执行不同的清屏命令
    """
    # Windows系统
    if os.name == "nt":
        os.system("cls")
    # Linux/Mac系统
    else:
        os.system("clear")


# 魔法开场动画
def show_magic_intro():
    """显示魔法学院的欢迎动画"""
    print("\n" + "=" * 50)
    print("🌟 欢迎来到装饰器魔法学院 🌟")
    print("🧙‍♂️ 中级魔法符文师训练课程 🧙‍♀️")
    print("=" * 50)

    for i in range(3):
        sys.stdout.write("\r正在准备魔法书... " + "✨" * (i + 1))
        sys.stdout.flush()
        time.sleep(0.5)
    print("\n\n")


# 1. 带参数的装饰器魔法符文
def repeat_magic(times):
    """一个可以重复施展多次的魔法符文

    魔法功能：让任何魔法咒语重复施展指定次数

    参数:
        times: 魔法咒语重复施展的次数

    返回:
        decorator: 一个装饰器函数

    示例:
        >>> @repeat_magic(3)
        ... def ice_shard_spell(target):
        ...     return f"❄️ 对{target}释放冰锥魔法！"
        ...
        >>> ice_shard_spell("火焰怪")
        🔄 第1次施展魔法 ice_shard_spell
        🔄 第2次施展魔法 ice_shard_spell
        🔄 第3次施展魔法 ice_shard_spell
        ['❄️ 对火焰怪释放冰锥魔法！', '❄️ 对火焰怪释放冰锥魔法！', '❄️ 对火焰怪释放冰锥魔法！']
    """

    def decorator(spell):
        def magic_wrapper(*args, **kwargs):
            results = []
            for i in range(times):
                print(f"🔄 第{i+1}次施展魔法 {spell.__name__}")
                results.append(spell(*args, **kwargs))
            return results

        return magic_wrapper

    return decorator


@repeat_magic(3)
def ice_shard_spell(target):
    """释放冰锥魔法

    参数:
        target: 魔法目标

    返回:
        str: 魔法施展结果
    """
    return f"❄️ 对{target}释放冰锥魔法！"


# 2. 多个装饰器的叠加效果
def power_enhancer(spell):
    """增强魔法威力的装饰器

    魔法功能：为任何魔法咒语添加额外的力量增幅

    参数:
        spell: 要增强威力的魔法咒语函数

    返回:
        wrapper: 包装后的魔法咒语函数

    示例:
        >>> @power_enhancer
        ... def fire_ball(target):
        ...     return f"🔥 对{target}释放火球！"
        ...
        >>> fire_ball("敌人")
        💪 魔法力量增强中...
        '🔥 对敌人释放火球！ 【力量增强版】'
    """

    def wrapper(*args, **kwargs):
        print("💪 魔法力量增强中...")
        result = spell(*args, **kwargs)
        return result + " 【力量增强版】"

    return wrapper


def protection_spell(spell):
    """为施法者添加保护的装饰器

    魔法功能：在施法前开启保护盾，施法后关闭保护盾

    参数:
        spell: 要添加保护的魔法咒语函数

    返回:
        wrapper: 包装后的魔法咒语函数

    示例:
        >>> @protection_spell
        ... def risky_spell():
        ...     return "⚡ 释放高风险魔法！"
        ...
        >>> risky_spell()
        🛡️ 开启魔法保护盾...
        '⚡ 释放高风险魔法！'
        🛡️ 魔法保护盾关闭
    """

    def wrapper(*args, **kwargs):
        print("🛡️ 开启魔法保护盾...")
        result = spell(*args, **kwargs)
        print("🛡️ 魔法保护盾关闭")
        return result

    return wrapper


@power_enhancer
@protection_spell
def ultimate_dragon_spell(target):
    """终极龙焰魔法

    参数:
        target: 魔法目标

    返回:
        str: 魔法施展结果
    """
    print("🐉 召唤远古巨龙的力量！")
    return f"🔥 对{target}释放终极龙焰！"


# 3. 保留魔法原信息的记忆咒
def memory_preserver(spell):
    """保留魔法原信息的记忆咒

    魔法功能：使用functools.wraps保留原函数的元数据（名称、文档等）

    参数:
        spell: 要保留元数据的魔法咒语函数

    返回:
        wrapper: 保留了原函数元数据的包装函数

    示例:
        >>> @memory_preserver
        ... def my_spell():
        ...     '''这是一个测试魔法'''
        ...     return "✨ 魔法生效！"
        ...
        >>> my_spell.__name__
        'my_spell'
        >>> my_spell.__doc__
        '这是一个测试魔法'
    """

    @functools.wraps(spell)  # 关键魔法：保留原函数信息
    def wrapper(*args, **kwargs):
        print(f"🧠 使用记忆咒保存魔法信息...")
        return spell(*args, **kwargs)

    return wrapper


@memory_preserver
def legendary_spell():
    """这是一个具有传奇色彩的古老魔法

    功能:
        释放一个传说级别的魔法咒语

    返回:
        str: 魔法施展结果
    """
    return "🏆 传奇魔法已激活！"


# 测试高级装饰器效果
def test_advanced_decorators():
    """测试所有高级装饰器的效果

    功能：通过互动式演示，展示高级装饰器的各种魔法效果
    """
    clear_screen()
    show_magic_intro()

    print("📜 第二章：中级魔法符文师 - 高级装饰器咒语\n")
    print("欢迎，中级魔法学徒！在这一章节，我们将学习更高级的装饰器魔法，")
    print(
        "包括带参数的装饰器、多个装饰器叠加的效果，以及如何保留原函数的元数据！\n"
    )

    input("🧙‍♂️ 准备好开始高级魔法学习了吗？按回车键继续...")
    clear_screen()

    # 测试带参数的装饰器效果
    print("[示例4] 带参数的装饰器效果：\n")
    print("🔮 魔法奥秘：带参数的装饰器本质上是一个返回装饰器的函数！")
    print("让我们看看'repeat_magic'魔法如何让冰锥术连续释放3次：\n")

    results = ice_shard_spell("火焰怪")
    print(f"\n最终魔法结果：{results}")
    print("\n" + "-" * 50 + "\n")

    input("💡 想再看一次冰锥术的连续释放效果吗？按回车键继续...")
    clear_screen()

    # 测试多个装饰器叠加效果
    print("[示例5] 多个装饰器叠加效果：\n")
    print("🔮 魔法奥秘：多个装饰器叠加时，执行顺序是从下到上（从内到外）！")
    print(
        "让我们看看'protection_spell'和'power_enhancer'如何共同增强终极龙焰魔法：\n"
    )

    result = ultimate_dragon_spell("黑暗城堡")
    print(f"\n最终魔法效果: {result}")
    print("\n" + "-" * 50 + "\n")

    input("🧙‍♂️ 想了解更多装饰器叠加的奥秘吗？按回车键继续...")
    clear_screen()

    # 测试保留原函数元信息的装饰器
    print("[示例6] 保留原函数元信息的装饰器：\n")
    print(
        "🔮 魔法奥秘：使用functools.wraps可以保留原函数的名称、文档字符串等元数据！"
    )
    print("让我们看看'memory_preserver'魔法如何保留传奇魔法的信息：\n")

    print(f"魔法名称: {legendary_spell.__name__}")
    doc_first_line = legendary_spell.__doc__.split("\n")[0]
    print(f"魔法描述: {doc_first_line}")  # 只显示第一行描述
    print(legendary_spell())
    print("\n" + "-" * 50 + "\n")

    # 高级装饰器的工作原理详解
    print("\n💡 高级装饰器的工作原理详解：\n")
    print("1. 参数化装饰器：通过外层函数接收参数，内层返回真正的装饰器\n")
    print(
        "   例如：@repeat_magic(3) 实际上是调用 repeat_magic(3)(ice_shard_spell)\n"
    )
    print(
        "2. 装饰器叠加：从下到上执行，相当于 decorator1(decorator2(function))\n"
    )
    print(
        "   例如：@power_enhancer @protection_spell 相当于 power_enhancer(protection_spell(function))\n"
    )
    print("3. functools.wraps：保留原函数的名称、文档等元数据\n")
    print("   这对于调试和保持代码可读性非常重要！\n")

    print("\n🎉 高级装饰器模块学习完成！\n")

    # 互动知识小测试
    input(
        "🧪 现在让我们来测试一下你的高级魔法知识掌握程度吧！按回车键开始测试..."
    )
    clear_screen()

    print("📝 装饰器魔法知识小测试：\n")

    # 问题1
    answer1 = input(
        "1. 多个装饰器叠加时，执行顺序是什么？(A. 从下到上 B. 从上到下): "
    )
    if answer1.lower() == "a":
        print(
            "✅ 回答正确！多个装饰器叠加时，执行顺序是从下到上，就像洋葱一样从内到外。\n"
        )
    else:
        print(
            "❌ 回答错误！正确答案是A. 从下到上。装饰器的执行顺序就像穿衣服一样，先穿内层再穿外层。\n"
        )

    # 问题2
    answer2 = input(
        "2. 如何保留原函数的元数据？(A. 使用functools.wraps B. 手动复制): "
    )
    if answer2.lower() == "a":
        print(
            "✅ 回答正确！使用functools.wraps这个魔法咒语可以保留原函数的元数据。\n"
        )
    else:
        print(
            "❌ 回答错误！正确答案是A. 使用functools.wraps。这个魔法能帮你保留函数的'记忆'。\n"
        )

    # 问题3
    answer3 = input(
        "3. 带参数的装饰器本质是什么？(A. 函数 B. 返回装饰器的函数): "
    )
    if answer3.lower() == "b":
        print("✅ 回答正确！带参数的装饰器本质上是一个返回装饰器的函数。\n")
    else:
        print(
            "❌ 回答错误！正确答案是B. 返回装饰器的函数。它就像一个能定制魔法效果的魔法卷轴工厂。\n"
        )

    # 问题4
    answer4 = input(
        "4. 下面哪个装饰器应用会先执行？(A. @decorator1 @decorator2 B. @decorator2 @decorator1): "
    )
    if answer4.lower() == "a":
        print(
            "✅ 回答正确！@decorator1 @decorator2会先执行decorator2，然后执行decorator1。\n"
        )
    else:
        print(
            "❌ 回答错误！正确答案是A. @decorator1 @decorator2。记住装饰器是从下到上执行的。\n"
        )

    # 计算得分
    score = 0
    if answer1.lower() == "a":
        score += 1
    if answer2.lower() == "a":
        score += 1
    if answer3.lower() == "b":
        score += 1
    if answer4.lower() == "a":
        score += 1

    print(f"\n🏆 你的魔法知识得分：{score}/4")
    if score == 4:
        print("✨ 太棒了！你已经掌握了高级装饰器魔法的精髓！")
    elif score >= 3:
        print("✨ 表现不错！你离高级魔法符文师只有一步之遥！")
    else:
        print("✨ 别灰心！继续练习，魔法的奥秘会逐渐向你展现！")

    print("\n🎓 装饰器魔法知识小测试完成！\n")

    input("\n按回车键继续学习下一模块...")

    # 清理屏幕，准备进入下一章节
    clear_screen()


# 魔法学院仪式：当作为主程序运行时
if __name__ == "__main__":
    """当模块作为主程序运行时，启动高级装饰器魔法学习"""
    clear_screen()
    print("🌟 欢迎来到中级魔法符文师训练课程 🌟\n")
    print("在这个神奇的学习室里，你将掌握高级装饰器的魔法奥秘！\n")
    print("准备好了吗？让我们开始这段奇妙的魔法旅程...\n")
    input("🧙‍♂️ 按回车键开启高级装饰器魔法学习...")
    test_advanced_decorators()
