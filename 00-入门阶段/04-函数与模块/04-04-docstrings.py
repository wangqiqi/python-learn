"""🧩 文档字符串：魔法咒语的说明书

学习目标：
- 理解文档字符串的重要性
- 掌握文档字符串的基本格式和写法
- 能够为自己的函数编写清晰的文档

学徒注意事项：
- 重点关注三引号文档字符串的使用
- 练习时注意文档的完整性和清晰度
- 可尝试使用help()函数查看文档
"""
import time

# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨ 欢迎来到文档字符串的魔法世界！✨")
    for i in range(3):
        time.sleep(0.5)
        print("... 正在解锁文档魔法 ...")

show_magic_intro()

time.sleep(0.8)
print("\n===== 📜 魔法咒语的说明书 =====")
print("每一本魔法书都需要说明书，函数的文档字符串就是魔法咒语的说明书！")
print("它告诉其他魔法师这个咒语的作用、需要什么配料以及会产生什么效果。")

# 示例1：基本的文档字符串
time.sleep(1)
print("\n🧪 示例1：简单的魔法说明书")

def fireball_spell():
    """释放一个火球魔法"""
    print("🔥 释放火球魔法！")

# 访问文档字符串
print("📖 查看魔法咒语的说明书：")
print(fireball_spell.__doc__)

# 示例2：详细的文档字符串
time.sleep(1)
print("\n🧪 示例2：详细的魔法咒语说明书")

def create_magic_potion(primary_ingredient, secondary_ingredient, power_level=10):
    """制作一瓶魔法药水
    
    参数：
        primary_ingredient (str): 主要魔法材料
        secondary_ingredient (str): 辅助魔法材料
        power_level (int, optional): 药水的威力等级，默认为10
        
    返回：
        str: 制作完成的魔法药水名称
        
    示例：
        >>> create_magic_potion("龙涎香", "月光草", 20)
        '🌟 高级治疗药水'
    """
    print(f"⚗️ 正在制作药水：{primary_ingredient} + {secondary_ingredient}")
    print(f"✨ 注入 {power_level} 级魔法能量...")
    
    if power_level < 10:
        return "💠 初级魔法药水"
    elif power_level < 20:
        return "✨ 中级魔法药水"
    else:
        return "🌟 高级魔法药水"

# 访问详细的文档字符串
print("\n📖 查看高级魔法药水的完整说明书：")
print(create_magic_potion.__doc__)

# 示例3：使用文档字符串
time.sleep(1)
print("\n🧪 示例3：根据说明书使用魔法咒语")

# 假设我们不知道这个函数的具体用法，但可以通过文档字符串了解
def cast_illusion(name, target, duration=30):
    """施展一个 illusion（幻象）魔法
    
    参数：
        name (str): 幻象的名称
        target (str): 谁会看到这个幻象
        duration (int, optional): 幻象持续的秒数，默认为30秒
        
    效果：
        在目标面前创造一个指定名称的幻象
    """
    print(f"✨ 正在向 {target} 施展 {name} 幻象魔法...")
    print(f"👁️ {target} 看到了一个 {name} 的幻象！")
    print(f"⏱️ 幻象将持续 {duration} 秒。")

# 查看文档字符串
time.sleep(0.8)
print("\n📖 先阅读说明书：")
print(cast_illusion.__doc__)

# 根据文档字符串使用函数
time.sleep(0.8)
print("\n🧙‍♂️ 现在可以正确使用这个魔法了：")
cast_illusion("可怕的龙", "敌人", 60)

# 示例4：在实际开发中的应用
time.sleep(1)
print("\n🧪 示例4：团队协作中的文档字符串")

# 假设这是你团队成员写的函数
def teleport(location, target=None):
    """传送魔法
    
    参数：
        location (tuple): 目标位置的坐标 (x, y, z)
        target (str, optional): 要传送的目标，如果为None，则传送施法者自己
        
    返回：
        bool: 传送是否成功
        
    注意：
        - 传送距离不能超过1000米
        - 目标位置必须是安全的（没有障碍物）
    """
    # 简单的模拟实现
    if target:
        print(f"✨ 将 {target} 传送到坐标 {location}...")
    else:
        print(f"✨ 正在传送到坐标 {location}...")
    
    # 模拟距离检查
    x, y, z = location
    distance = (x**2 + y**2 + z**2)**0.5
    
    if distance > 1000:
        print("❌ 传送失败：距离太远！")
        return False
    
    print("✅ 传送成功！")
    return True

# 通过文档字符串了解如何使用这个函数
time.sleep(0.8)
print("\n📖 通过文档字符串了解团队成员的魔法：")
print(teleport.__doc__)

# 根据文档正确使用
teleport((100, 200, 0), "哈利波特")

print("\n===== 🧙‍♂️ 文档字符串魔法总结 =====")
print("1. 文档字符串是放在函数、类或模块开头的字符串说明")
print("2. 使用三引号（'''或\"""）可以创建多行文档字符串")
print("3. 文档字符串应该包含：功能描述、参数说明、返回值说明和示例")
print("4. 可以通过 __doc__ 属性访问文档字符串")
print("5. 良好的文档字符串能帮助其他魔法师理解和使用你的魔法")

print("\n🏆 恭喜！你已经掌握了文档字符串的编写和使用方法！")
print("下一关：探索魔法书库（模块的导入与使用）！✨")