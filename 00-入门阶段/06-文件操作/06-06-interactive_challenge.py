# -*- coding: utf-8 -*-
"""📜 魔法书操作：互动小挑战

学习目标：
- 综合应用文件操作的各种知识
- 培养独立编写文件操作程序的能力
- 学会设计和实现交互式文件处理程序
- 巩固文件读写和异常处理的技能

学徒注意事项：
- 尝试自己完成挑战后再查看示例代码
- 思考如何优化和扩展挑战内容
- 练习编写用户友好的交互式程序"""

import time


# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python文件操作魔法学院！")
    for i in range(5):
        print("✨ " * (i + 1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")

    print(
        "🧙‍♂️ 今天是一个魔法挑战！\n让我们创建属于自己的魔法咒语书，\n展示你学习的文件操作魔法！\n"
    )


show_magic_intro()


# 炫酷的加载动画
def loading_spell(message):
    """施展一个炫酷的加载魔法"""
    print(message, end="")
    for i in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)
    time.sleep(0.5)
    print(" ✨")


# 9. 互动小挑战：创建你自己的魔法咒语书！
print("\n===== 9. 互动小挑战：创建你自己的魔法咒语书！ 🎯 ======")
print("\n🧙‍♂️ 现在轮到你施展魔法了！请完成以下挑战：")
print("\n1. 创建一本名为'my_personal_spellbook.txt'的魔法书")
print("2. 在书中写入至少3个你自己创造的魔法咒语")
print("3. 使用不同的读取方法查看你的魔法书内容")

# 提供一个简单的示例代码框架
print("\n💡 这里有个示例代码框架，你可以参考：")
print(
    """
# 创建你的魔法咒语书
with open("my_personal_spellbook.txt", "w", encoding="utf-8") as my_spellbook:
    my_spellbook.write("✨ 我的专属魔法咒语：XXX！\n")
    my_spellbook.write("✨ 我的第二个魔法咒语：XXX！\n")
    my_spellbook.write("✨ 我的第三个魔法咒语：XXX！\n")

# 读取你的魔法咒语书
with open("my_personal_spellbook.txt", "r", encoding="utf-8") as my_spellbook:
    print("\n📜 我的魔法咒语书内容：")
    print(my_spellbook.read())
"""
)

# 结束动画
loading_spell("感谢来到魔法书图书馆")
print("\n🎉 恭喜你完成了所有魔法书操作的学习！")
print("💡 记住：每一本魔法书都有自己的秘密，需要用心去探索！")
print("\n🔮 下次我们将学习更多关于魔法数据结构的知识！再见！👋")
