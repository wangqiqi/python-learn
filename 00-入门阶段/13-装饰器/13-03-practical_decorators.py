# -*- coding: utf-8 -*-
"""魔法主题标题：高级魔法记忆大师 - 实用装饰器咒语

学习目标：
- 掌握缓存装饰器的实现和应用场景
- 理解权限验证装饰器的工作原理
- 学会使用异常防护装饰器处理潜在错误
- 了解这些实用装饰器在实际项目中的应用价值

学徒注意事项：
- 缓存装饰器适用于计算成本高且输入参数重复的场景
- 权限验证装饰器可以有效地控制函数访问权限
- 异常防护装饰器能提高程序的健壮性和用户体验
- 这些装饰器在实际开发中可以单独使用或组合使用
"""

import functools
import sys
import time
import os

# 清屏魔法
def clear_screen():
    """使用魔法清除屏幕上的所有内容"""
    # 根据不同操作系统使用不同的清屏命令
    os.system('cls' if os.name == 'nt' else 'clear')

# 魔法开场动画
def show_magic_intro():
    """显示魔法学院的欢迎动画"""
    print("\n" + "="*50)
    print("🌟 欢迎来到装饰器魔法学院 🌟")
    print("🧙‍♂️ 高级魔法记忆大师训练课程 🧙‍♀️")
    print("="*50)
    
    for i in range(3):
        sys.stdout.write("\r正在准备魔法书... " + "✨"*(i+1))
        sys.stdout.flush()
        time.sleep(0.5)
    print("\n\n")

# 1. 魔法记忆水晶：缓存装饰器
def magic_cache(spell):
    """使用魔法记忆水晶缓存魔法结果
    
    魔法功能：
        让魔法咒语记住之前的施法结果，再次使用相同参数时无需重新计算
    
    参数:
        spell: 需要缓存结果的魔法咒语函数
    
    返回:
        wrapper: 带有缓存功能的包装函数
    
    说明:
        此装饰器通过魔法记忆水晶(字典)缓存函数调用结果，
        当使用相同参数再次调用时，直接返回缓存结果而不重新计算，
        适用于计算成本高且参数重复的场景
    
    示例:
        @magic_cache
        def fibonacci_spell(n):
            if n <= 1:
                return n
            return fibonacci_spell(n-1) + fibonacci_spell(n-2)
        
        # 第一次调用会计算结果
        fibonacci_spell(10)  # 会计算并缓存结果
        
        # 第二次调用会直接使用缓存结果
        fibonacci_spell(10)  # 直接返回缓存值，不再计算
    """
    cache = {}  # 魔法记忆水晶
    
    @functools.wraps(spell)
    def wrapper(*args):
        if args not in cache:
            print(f"💎 魔法记忆水晶中无记录，正在施展魔法 {spell.__name__}{args}...")
            cache[args] = spell(*args)
        else:
            print(f"💎 魔法记忆水晶中找到记录，直接使用缓存结果！")
        return cache[args]
    
    return wrapper

@magic_cache
def fibonacci_spell(n):
    """计算斐波那契数列的魔法咒语
    
    参数:
        n: 斐波那契数列的第n项
    
    返回:
        int: 斐波那契数列的第n项值
    """
    print(f"🔢 正在计算fibonacci({n})...")
    if n <= 1:
        return n
    return fibonacci_spell(n-1) + fibonacci_spell(n-2)

# 2. 魔法权限验证咒
def permission_required(required_permission):
    """检查施法者是否有足够权限的魔法咒语
    
    魔法功能：
        为魔法咒语设置权限门槛，只有拥有特定权限的魔法师才能施展
    
    参数:
        required_permission: 施展该魔法所需的权限等级
    
    返回:
        decorator: 一个装饰器函数
    
    说明:
        此装饰器用于检查施法者是否拥有足够的权限来执行特定魔法，
        通常用于限制对敏感功能的访问
    
    示例:
        @permission_required("archmage")
        def forbidden_spell(caster):
            return f"⚡ {caster.get('name')}成功施展了禁忌魔法！"
        
        # 准备施法者信息
        archmage = {"name": "甘道夫", "permission": "archmage"}
        apprentice = {"name": "哈利波特", "permission": "apprentice"}
        
        # 有权限的施法者可以成功施法
        forbidden_spell(archmage)  # 成功执行
        
        # 无权限的施法者会触发权限错误
        forbidden_spell(apprentice)  # 抛出PermissionError
    """
    def decorator(spell):
        @functools.wraps(spell)
        def wrapper(caster, *args, **kwargs):
            if caster.get("permission") != required_permission:
                raise PermissionError(f"🚫 你没有{required_permission}权限来施展这个高级魔法！")
            return spell(caster, *args, **kwargs)
        return wrapper
    return decorator

@permission_required("archmage")
def forbidden_spell(caster):
    """一个只有大法师才能施展的禁咒
    
    参数:
        caster: 施法者对象，必须包含name和permission属性
    
    返回:
        str: 魔法施展结果
    """
    return f"⚡⚡⚡ {caster.get('name')}成功施展了禁忌魔法！整个世界为之震动！"

# 3. 魔法异常防护盾
def magic_protection_shield(spell):
    """为魔法咒语添加异常防护盾
    
    魔法功能：
        在施法过程中创建一个魔法防护盾，即使魔法失败也不会反噬施法者
    
    参数:
        spell: 需要添加异常防护的魔法咒语函数
    
    返回:
        wrapper: 带有异常处理功能的包装函数
    
    说明:
        此装饰器为魔法咒语添加一层异常防护盾，
        捕获可能发生的异常并提供友好的错误信息，
        同时保证程序不会因异常而中断
    
    示例:
        @magic_protection_shield
        def risky_alchemy_experiment(ingredient1, ingredient2):
            if ingredient2 == 0:
                raise ValueError("🧪 炼金术错误：不能使用0作为催化剂！")
            return f"✨ 实验成功！将{ingredient1}和{ingredient2}混合得到了神奇的魔法药水！"
        
        # 正常情况：实验成功
        risky_alchemy_experiment(5, 3)  # 成功执行，返回结果
        
        # 异常情况：防护盾会捕获异常并返回安全值
        risky_alchemy_experiment(5, 0)  # 抛出异常但被防护盾捕获，返回None
    """
    @functools.wraps(spell)
    def wrapper(*args, **kwargs):
        try:
            print("🛡️ 魔法防护盾已启动...")
            return spell(*args, **kwargs)
        except Exception as e:
            print(f"💥 魔法发生异常！防护盾已吸收伤害：{type(e).__name__}: {e}")
            return None  # 防护盾返回安全值
        finally:
            print("🛡️ 魔法防护盾已关闭")
    return wrapper

@magic_protection_shield
def risky_alchemy_experiment(ingredient1, ingredient2):
    """一个有风险的炼金术实验
    
    参数:
        ingredient1: 第一种魔法材料
        ingredient2: 第二种魔法材料
    
    返回:
        str: 实验结果，失败时返回None
    """
    if ingredient2 == 0:
        raise ValueError("🧪 炼金术错误：不能使用0作为催化剂！")
    return f"✨ 实验成功！将{ingredient1}和{ingredient2}混合得到了神奇的魔法药水！"

# 测试实用装饰器效果
def test_practical_decorators():
    """测试所有实用装饰器的效果，带互动学习环节"""
    clear_screen()
    show_magic_intro()
    print("📜 第三章：高级魔法记忆大师 - 实用装饰器咒语\n")
    print("在这一章节，我们将学习在实际魔法工作中非常有用的装饰器咒语，")
    print("包括缓存魔法、权限验证和异常防护等实用功能！\n")
    input("🧙‍♂️ 按回车键开始探索实用装饰器的魔法奥秘...")
    
    # 测试缓存装饰器效果
    clear_screen()
    print("[示例7] 缓存装饰器效果：\n")
    print("🌟 魔法奥秘：\n")
    print("缓存装饰器就像魔法记忆水晶，可以记住之前的魔法结果，")
    print("当再次使用相同的魔法参数时，不需要重新计算就能得到结果！\n")
    print(f"fibonacci_spell(10) = {fibonacci_spell(10)}")
    print("\n再次调用时将直接使用魔法记忆水晶中的结果：")
    print(f"fibonacci_spell(10) = {fibonacci_spell(10)}")
    print("\n" + "-"*50 + "\n")
    input("🧙‍♂️ 按回车键继续探索权限验证魔法...")
    
    # 测试权限验证装饰器效果
    clear_screen()
    print("[示例8] 权限验证装饰器效果：\n")
    print("🌟 魔法奥秘：\n")
    print("权限验证装饰器可以控制谁有权限施展特定魔法，")
    print("就像霍格沃茨的魔法书需要特定权限才能打开一样！\n")
    archmage = {"name": "甘道夫", "permission": "archmage"}
    apprentice = {"name": "哈利波特", "permission": "apprentice"}
    
    try:
        result = forbidden_spell(archmage)
        print(result)
        
        # 尝试以学徒身份施展禁咒
        forbidden_spell(apprentice)
    except PermissionError as e:
        print(f"权限错误: {e}")
    print("\n" + "-"*50 + "\n")
    input("🧙‍♂️ 按回车键继续探索异常防护魔法...")
    
    # 测试异常处理装饰器效果
    clear_screen()
    print("[示例9] 异常处理装饰器效果：\n")
    print("🌟 魔法奥秘：\n")
    print("异常防护装饰器就像魔法防护盾，能保护施法者免受魔法反噬，")
    print("即使魔法失败了，也不会对施法者造成伤害！\n")
    print(f"正常实验结果: {risky_alchemy_experiment(5, 3)}")
    print("\n尝试危险实验：")
    risky_alchemy_experiment(5, 0)  # 这将触发异常，但被防护盾捕获
    print("\n" + "-"*50 + "\n")
    input("🧙‍♂️ 按回车键进行实用装饰器知识小测试...")
    
    # 知识小测试
    clear_screen()
    print("🧙‍♂️ 实用装饰器知识小测试 🧙‍♀️\n")
    
    # 问题1
    print("问题1：缓存装饰器最适合用于什么场景？")
    print("A. 计算密集型函数")
    print("B. 所有函数")
    answer = input("请选择答案 (A/B): ")
    if answer.lower() == 'a':
        print("✅ 回答正确！缓存装饰器最适合用于计算密集型函数。\n")
    else:
        print("❌ 回答错误！正确答案是A. 计算密集型函数。\n")
    
    # 问题2
    print("问题2：哪个装饰器可以控制函数的访问权限？")
    print("A. magic_cache")
    print("B. permission_required")
    print("C. magic_protection_shield")
    answer = input("请选择答案 (A/B/C): ")
    if answer.lower() == 'b':
        print("✅ 回答正确！permission_required可以控制函数的访问权限。\n")
    else:
        print("❌ 回答错误！正确答案是B. permission_required。\n")
    
    # 问题3
    print("问题3：异常防护装饰器的主要作用是什么？")
    print("A. 加速函数执行")
    print("B. 捕获和处理异常")
    print("C. 控制访问权限")
    answer = input("请选择答案 (A/B/C): ")
    if answer.lower() == 'b':
        print("✅ 回答正确！异常防护装饰器可以捕获和处理异常。\n")
    else:
        print("❌ 回答错误！正确答案是B. 捕获和处理异常。\n")
    
    # 实用装饰器的工作原理和应用场景总结
    print("\n📚 实用装饰器魔法总结：\n")
    print("1. 缓存装饰器：通过记忆已计算过的结果提高效率，适用于计算密集型函数\n")
    print("2. 权限验证装饰器：控制对特定功能的访问，适用于需要权限管理的系统\n")
    print("3. 异常防护装饰器：捕获和处理异常，提高程序的稳定性和用户体验\n")
    print("4. 这些装饰器可以单独使用，也可以组合使用，为你的魔法程序提供更多功能\n")
    
    print("\n🎉 实用装饰器模块学习完成！\n")
    input("\n按回车键继续学习下一模块...")
    
    # 清理屏幕
    clear_screen()

# 魔法学院仪式：当作为主程序运行时
if __name__ == "__main__":
    """当模块作为主程序运行时，启动实用装饰器魔法学习"""
    clear_screen()
    print("🌟 欢迎来到高级魔法记忆大师训练课程 🌟\n")
    print("在这里，你将掌握三种强大的实用装饰器魔法：\n")
    print("1. 魔法记忆水晶 - 缓存装饰器\n")
    print("2. 权限验证咒语 - 控制谁可以施展魔法\n")
    print("3. 异常防护盾 - 保护施法者免受魔法反噬\n")
    print("准备好了吗？让我们开始这段奇妙的魔法旅程...\n")
    input("🧙‍♂️ 按回车键开启实用装饰器魔法学习...")
    test_practical_decorators()