# -*- coding: utf-8 -*-
"""魔法学院的咒语构造术：神奇的魔法方法

学习目标：
- 了解魔法方法的基本概念和命名规则
- 掌握常用魔法方法的实现和使用场景
- 学会自定义魔法方法以增强类的功能
- 理解运算符重载的实现原理

学徒注意事项：
- 重点关注__str__、__len__、__getitem__等常用魔法方法
- 练习时注意魔法方法的参数和返回值要求
- 尝试实现自己的魔法方法来扩展类的功能
"""
import time

# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法学院的咒语构造术课堂！✨")
    print("正在打开魔法书...")
    for i in range(5):
        print("🔮" * (i+1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 魔法书已完全打开！\n")

show_magic_intro()

print("\n✨ 魔法卷轴已激活！让我们开始学习神奇的魔法方法吧！\n")

# =======================================================
# 🪄 第三部分：神奇的魔法方法（魔术方法）
# =======================================================
print("🪄 第三部分：神奇的魔法方法（魔术方法）\n")

# 创建一个魔法咒语书库
class MagicSpellLibrary:
    def __init__(self):
        self.spell_books_list = []
    
    def add_spell_book(self, spell_book):
        self.spell_books_list.append(spell_book)
        print(f"{spell_book}已添加到咒语书库！")
    
    def __str__(self):
        return f"魔法咒语书库中包含{len(self.spell_books_list)}本咒语书：{', '.join(self.spell_books_list)}"
    
    def __len__(self):
        return len(self.spell_books_list)
    
    def __getitem__(self, index):
        return self.spell_books_list[index]
    
    def __setitem__(self, index, new_spell_book):
        self.spell_books_list[index] = new_spell_book
        print(f"咒语书库第{index+1}个位置已更新为{new_spell_book}！")
    
    def __delitem__(self, index):
        deleted_spell_book = self.spell_books_list[index]
        del self.spell_books_list[index]
        print(f"{deleted_spell_book}已从咒语书库中移除！")

def demonstrate_magic_methods():
    print("📚 演示魔法咒语书库的魔法方法：")
    # 创建魔法咒语书库
    hogwarts_library = MagicSpellLibrary()
    
    # 添加咒语书
    hogwarts_library.add_spell_book("标准咒语，初级版")
    hogwarts_library.add_spell_book("黑魔法防御术指南")
    hogwarts_library.add_spell_book("高级变形术")
    
    # 使用__str__魔法（直接打印对象）
    print("\n图书馆概况：")
    print(hogwarts_library)  # 输出: 魔法咒语书库中包含3本咒语书：标准咒语，初级版, 黑魔法防御术指南, 高级变形术
    
    # 使用__len__魔法（获取长度）
    print(f"图书馆中共有{len(hogwarts_library)}本咒语书")  # 输出: 图书馆中共有3本咒语书
    
    # 使用__getitem__魔法（通过索引获取元素）
    print(f"第一本咒语书是：{hogwarts_library[0]}")  # 输出: 第一本咒语书是：标准咒语，初级版
    
    # 使用__setitem__魔法（通过索引设置元素）
    print("\n更新图书馆藏书：")
    hogwarts_library[1] = "神奇动物在哪里"
    
    # 使用__delitem__魔法（通过索引删除元素）
    print("\n移除部分藏书：")
    del hogwarts_library[0]
    
    # 再次查看图书馆
    print("\n更新后的图书馆概况：")
    print(hogwarts_library)  # 输出: 魔法咒语书库中包含2本咒语书：神奇动物在哪里, 高级变形术
    print()

demonstrate_magic_methods()

# 扩展：更多常用魔法方法示例
print("🔮 更多常用魔法方法示例：\n")

class MagicPocket:
    def __init__(self, items=[]):
        self.items = items
    
    # 加法魔法：合并两个魔法口袋
    def __add__(self, another_pocket):
        return MagicPocket(self.items + another_pocket.items)
    
    # 迭代魔法：让口袋可以被遍历
    def __iter__(self):
        return iter(self.items)
    
    # 包含魔法：检查物品是否在口袋中
    def __contains__(self, item):
        return item in self.items
    
    # 表示魔法：正式字符串表示
    def __repr__(self):
        return f"魔法口袋({self.items})"

# 演示扩展的魔法方法
def demonstrate_extended_magic_methods():
    harry_pocket = MagicPocket(["魔杖", "飞天扫帚", "隐形衣"])
    hermione_pocket = MagicPocket(["时光转换器", "复方汤剂", "魔法书"])
    
    # 使用__repr__魔法
    print(f"哈利的口袋: {repr(harry_pocket)}")
    print(f"赫敏的口袋: {repr(hermione_pocket)}")
    
    # 使用__add__魔法
    merged_pocket = harry_pocket + hermione_pocket
    print(f"合并后的口袋: {repr(merged_pocket)}")
    
    # 使用__contains__魔法
    print(f"隐形衣在哈利的口袋里吗？{'隐形衣' in harry_pocket}")
    
    # 使用__iter__魔法
    print("合并口袋中的所有物品：")
    for item in merged_pocket:
        print(f"- {item}")
    print()

demonstrate_extended_magic_methods()

print("\n🎉 恭喜你完成了神奇魔法方法的学习！\n")

# 炫酷的结束动画
for i in range(3, 0, -1):
    print("🌟 " * i + "魔法卷轴即将关闭" + "..." * i)
    time.sleep(0.5)

print("\n🧙‍♂️ 记住：魔法方法让你的类具有特殊能力，使它们能够与Python的内置函数和运算符无缝协作！")