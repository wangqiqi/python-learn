"""🧩 自定义模块：创建你自己的魔法书

学习目标：
- 理解自定义模块的创建方法
- 掌握如何在不同文件间共享代码
- 了解模块的导入和使用过程

学徒注意事项：
- 重点关注模块的创建和导入过程
- 练习时注意文件名和模块名的对应关系
- 可尝试创建包含多个函数的复杂模块
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨ 欢迎来到自定义模块的魔法工坊！✨")
    for i in range(3):
        time.sleep(0.5)
        print("... 正在准备魔法书制作材料 ...")


show_magic_intro()

time.sleep(0.8)
print("\n===== 📚 制作自己的魔法书 =====")
print("在前一节，我们学习了如何使用其他魔法师写的魔法书（模块）。")
print("现在，让我们学习如何编写自己的魔法书，记录下你创造的魔法咒语！")

# 第一步：创建魔法书的概念
time.sleep(1)
print("\n🧪 步骤1：了解魔法书的结构")
print("📝 在Python中，一个简单的.py文件就是一本魔法书（模块）！")
print("\n让我们创建一个想象中的魔法书，里面包含各种实用的魔法咒语：")

# 展示魔法书的结构
print("\n📖 魔法书（module_spellbook.py）的内容示例：")
print("'''")
print("# 这是一本魔法咒语书")
print("\n# 定义一个火球术魔法")
print("def fireball(target):")
print("    print(f'🔥 向{target}释放火球术！')")
print("    ")
print("# 定义一个治愈术魔法")
print("def heal(target, amount=10):")
print("    print(f'💖 对{target}释放治愈术，恢复{amount}点生命值！')")
print("    ")
print("# 定义一个魔法常数")
print("MAX_MANA = 100")
print("'''")

# 第二步：使用自己的魔法书
time.sleep(1)
print("\n🧪 步骤2：使用自己的魔法书")
print("📚 一旦创建了魔法书，我们就可以像使用其他魔法书一样使用它！")

# 为了演示，我们这里模拟导入和使用
print("\n🧙‍♂️ 打开并使用我们的魔法书：")
print("import module_spellbook")
print("\n# 使用魔法书中的魔法")
print("module_spellbook.fireball('敌人')")
print("module_spellbook.heal('队友', 20)")
print("\n# 访问魔法书中的魔法常数")
print(f"魔法书的最大魔力值是：{100}")  # 这里硬编码模拟

# 第三步：创建真实的魔法书
time.sleep(1)
print("\n🧪 步骤3：创建真实的魔法书文件")
print("📝 现在，让我们来创建一些简单的魔法书文件，然后导入使用它们！")
print("\n首先，我们需要创建两个辅助魔法书文件：")
print("1. module_elemental_spells.py - 包含元素魔法")
print("2. module_healing_spells.py - 包含治疗魔法")

# 模拟创建这些文件
print("\n正在创建 module_elemental_spells.py 文件...")
time.sleep(0.5)
print("正在创建 module_healing_spells.py 文件...")
time.sleep(0.5)

# 第四步：使用多个魔法书
time.sleep(1)
print("\n🧪 步骤4：同时使用多本魔法书")
print("🧙‍♂️ 高级魔法师可以同时打开和使用多本魔法书！")

# 模拟导入多个模块
print("\nimport module_elemental_spells as elemental")
print("import module_healing_spells as healing")

# 模拟使用多个模块的功能
print("\n# 先用元素魔法攻击敌人")
print("elemental.lightning_bolt('敌人巫师')")
print("\n# 然后治疗受伤的队友")
print("healing.mass_heal('所有队友')")

# 第五步：从魔法书中导入特定魔法
time.sleep(1)
print("\n🧪 步骤5：只导入需要的魔法咒语")
print("🎯 有时我们只需要魔法书中的特定咒语，不需要整个魔法书。")

# 模拟部分导入
print("\nfrom module_elemental_spells import fireball, ice_shield")
print("from module_healing_spells import heal as cure")

# 模拟使用部分导入的功能
print("\n# 直接使用导入的魔法，不需要加魔法书名称")
print("fireball('敌人军队')")
print("ice_shield('自己')")
print("cure('受伤的村民')")  # 使用别名

# 第六步：魔法书中的主程序
time.sleep(1)
print("\n🧪 步骤6：魔法书的自我测试")
print("🔍 魔法书也可以包含自己的测试代码，只在直接运行时执行。")

# 展示如何添加自我测试代码
print("\n📖 在魔法书中添加测试代码的方法：")
print("'''")
print("# 这是魔法书中的测试代码")
print("if __name__ == '__main__':")
print("    # 当直接运行这本魔法书时，这些代码会执行")
print("    print('正在测试魔法书...')")
print("    fireball('测试目标')")
print("    heal('测试盟友')")
print("'''")

# 解释__name__变量的作用
time.sleep(0.8)
print("\n🤔 什么是 __name__ == '__main__'？")
print("- 当我们直接运行一个Python文件时，__name__变量会被设置为'__main__'")
print("- 当这个文件被导入为模块时，__name__变量会被设置为模块的名称")
print("- 这样我们就可以区分文件是直接运行还是被导入使用")

# 第七步：包（魔法书架）的概念
time.sleep(1)
print("\n🧪 步骤7：魔法书架（包）的概念")
print("📚 当我们有很多魔法书时，可以把它们整理到魔法书架（包）中！")

# 解释包的概念
print(
    "\n在Python中，包是一个包含多个模块的目录，并且必须包含一个名为 __init__.py 的文件："
)
print("📁 magic_spells/             # 魔法书架（包）")
print("  ├── __init__.py           # 标识这是一个包的特殊文件")
print("  ├── elemental_spells.py   # 元素魔法书")
print("  ├── healing_spells.py     # 治疗魔法书")
print("  └── utility_spells.py     # 实用魔法书")

# 如何导入包中的模块
time.sleep(0.8)
print("\n🧙‍♂️ 导入魔法书架中的魔法书：")
print("import magic_spells.elemental_spells")
print("from magic_spells import healing_spells")
print("from magic_spells.utility_spells import teleport")

print("\n===== 🧙‍♂️ 自定义模块魔法总结 =====")
print("1. 一个.py文件就是一个Python模块（魔法书）")
print("2. 模块可以包含函数、变量和类（各种魔法咒语）")
print("3. 使用import语句导入和使用模块")
print("4. 使用if __name__ == '__main__'添加测试代码")
print("5. 多个相关模块可以组织成一个包（魔法书架）")
print("6. 包必须包含一个__init__.py文件")

print("\n🏆 恭喜！你现在可以创建和使用自己的魔法书（模块）了！")
print("下一关：探索魔法书中的秘密（函数嵌套与递归）！✨")
