"""📜 文字魔法师：Python字符串入门

学习目标：
- 掌握Python中字符串（str）的创建方法
- 理解字符串的基本特性和表示方式
- 能够进行字符串拼接、重复等基本操作
- 学会使用字符串长度函数获取文本信息

学徒注意事项：
- 重点关注单引号、双引号和三引号的不同用途
- 练习时注意字符串拼接的多种方法
- 可尝试使用转义字符来表示特殊符号
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示神秘的魔法学院开场动画"""
    print("\n✨✨✨ 欢迎来到Python文字魔法学院！ ✨✨✨\n")
    time.sleep(0.5)
    print("正在打开魔法卷轴...")
    time.sleep(0.8)
    print(" 🧙‍♂️ 准备探索字符串的奇妙世界 🧙‍♂️")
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

# 3. 字符串（str） - 文字魔法师
show_title("📝 字符串类型 - 文字魔法师")
name = "小明"
message = "你好，欢迎学习Python！"
poem = """床前明月光，
疑是地上霜。
举头望明月，
低头思故乡。"""

print_with_delay(f"✨ 名字: {name}")
print_with_delay(f"✨ 消息: {message}")
print_with_delay(f"✨ 古诗:\n{poem}")
print_with_delay(f"✨ 字符串类型: {type(name)}")

# 字符串操作 - 施展文字魔法
show_title("🔮 字符串操作 - 文字魔法秀")
# 字符串拼接
greeting = "你好，" + name + "！欢迎来到Python世界！"
print_with_delay(f"✨ 拼接魔法: {greeting}")

# 字符串重复
stars = "⭐️" * 10
print_with_delay(f"✨ 重复魔法: {stars}")

# 字符串长度
print_with_delay(f"✨ 名字长度: {len(name)} 个字符")

# 字符串索引和切片
print_with_delay(f"✨ 第一个字符: {name[0]}")
print_with_delay(f"✨ 子字符串: {message[0:3]}")

# 更多字符串魔法
print_with_delay(f"✨ 大声说: {message.upper()}")
print_with_delay(f"✨ 小声说: {message.lower()}")
print_with_delay(f"✨ 替换文字: {message.replace('Python', '魔法编程')}")
