"""⚖️ 逻辑魔法镜：布尔值与比较运算符

学习目标：
- 掌握Python中布尔值（bool）的表示和使用
- 理解逻辑运算符（and、or、not）的魔法规则
- 学会使用比较运算符进行魔法判断
- 理解布尔值在魔法决策中的重要作用

学徒注意事项：
- 重点关注布尔值与逻辑运算的结合使用
- 练习时注意比较运算符的优先级
- 可尝试将布尔逻辑应用于实际问题判断
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示神秘的魔法学院开场动画"""
    print("\n✨✨✨ 欢迎来到Python逻辑魔法学院！ ✨✨✨\n")
    time.sleep(0.5)
    print("正在擦亮逻辑魔镜...")
    time.sleep(0.8)
    print(" 🧙‍♂️ 准备探索布尔值与比较运算符的奇妙世界 🧙‍♂️")
    time.sleep(0.8)
    print("\n" + "*" * 40)
    time.sleep(0.5)


# 工具函数 - 让输出更有魔法感
def print_with_delay(text, delay=0.8):
    """以一定延迟打印文本，使输出更有节奏感"""
    print(text)
    time.sleep(delay)


def show_title(title):
    """显示带装饰的标题"""
    print("\n" + "*" * 50)
    print(f"🚨 {title} 🚨")
    print("*" * 50 + "\n")


# 启动魔法开场动画
show_magic_intro()

# 4. 布尔值（bool） - 逻辑的魔法
show_title("⚖️ 布尔值类型 - 逻辑的魔法")
is_student = True
is_raining = False

has_book = True
can_read = has_book and is_student  # 逻辑与
will_go_out = not is_raining  # 逻辑非

print_with_delay(f"✨ 是学生: {is_student}")
print_with_delay(f"✨ 在下雨: {is_raining}")
print_with_delay(f"✨ 有书且是学生: {can_read}")
print_with_delay(f"✨ 可以出去: {will_go_out}")
print_with_delay(f"✨ 布尔值类型: {type(is_student)}")
print_with_delay("布尔值就像判断魔法，帮助程序做出正确的决策！")

# 9. 比较运算符 - 判断魔法
show_title("🔍 比较运算符 - 判断魔法")
a = 10
b = 3
print_with_delay(f"让我们比较 {a} 和 {b} 的大小关系！")
print_with_delay(f"✨ {a} > {b} = {a > b} (10大于3吗？)")
print_with_delay(f"✨ {a} < {b} = {a < b} (10小于3吗？)")
print_with_delay(f"✨ {a} == {b} = {a == b} (10等于3吗？)")
print_with_delay(f"✨ {a} != {b} = {a != b} (10不等于3吗？)")
print_with_delay(f"✨ {a} >= {b} = {a >= b} (10大于等于3吗？)")
print_with_delay(f"✨ {a} <= {b} = {a <= b} (10小于等于3吗？)")
