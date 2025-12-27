"""
🔄 循环魔法：Python for循环详解

学习目标：
- 掌握for循环的基本语法和使用方法
- 学会使用for循环遍历列表、元组、字符串等序列类型
- 理解range()函数的用法及其在循环中的应用
- 了解for循环中的else子句特性
- 能够运用for循环解决实际编程问题

学徒注意事项：
- for循环用于已知迭代次数的场景
- 遍历过程中不建议修改正在遍历的序列
- 合理使用enumerate()函数获取索引和值
"""

# 导入必要的魔法卷轴
import time


def print_with_delay(text, delay=0.8):
    """打印文本并添加延迟，让输出更加平滑"""
    print(text)
    time.sleep(delay)


def show_title(title):
    """显示带有装饰线的标题"""
    print(f"\n{'-' * 50}")
    print(f"{title}")
    print(f"{'-' * 50}")


def animate_text(text, delay=0.03):
    """逐字显示文本，创造动画效果"""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    animate_text("欢迎来到Python魔法学院 - 循环魔法课堂！", 0.05)
    time.sleep(0.5)
    animate_text("在这里，你将学习如何使用for循环让代码重复执行！", 0.05)
    time.sleep(0.5)
    animate_text("掌握循环魔法，让你的代码变得更加高效和强大！", 0.05)
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")


# 启动魔法课程
show_magic_intro()

show_title("🔍 什么是for循环？")
print_with_delay("for循环是Python中最常用的循环结构之一，它可以：")
print_with_delay("✅ 遍历列表、元组、字符串等序列类型中的每个元素")
print_with_delay("✅ 按照指定的次数重复执行代码块")
print_with_delay("✅ 让我们的代码更加简洁、高效")

# for循环遍历列表
show_title("✅ for循环遍历列表 - 依次处理每个元素")
print_with_delay("for循环就像一个传送带，依次处理列表中的每个元素！")

# 示例1：遍历水果列表
fruits = ["苹果", "香蕉", "橙子", "葡萄", "西瓜"]

print_with_delay("🍎 水果店里有：")
for fruit in fruits:
    print_with_delay(f"  - {fruit}")

print_with_delay("\n我来品尝一下这些水果：")
for fruit in fruits:
    if fruit == "苹果":
        print_with_delay(f"🍎 我喜欢吃{fruit}，又脆又甜！")
    elif fruit == "香蕉":
        print_with_delay(f"🍌 {fruit}是我的最爱，软软糯糯的！")
    elif fruit == "橙子":
        print_with_delay(f"🍊 {fruit}富含维生素C，对身体好！")
    else:
        print_with_delay(f"😋 这个{fruit}也很不错！")

# 示例2：遍历数字列表并计算总和
numbers = [1, 2, 3, 4, 5]
total = 0

print_with_delay("\n让我们计算列表中所有数字的和：")
for num in numbers:
    total += num
    print_with_delay(f"  添加 {num}，当前总和：{total}")

print_with_delay(f"\n✨ 列表中所有数字的和是：{total}")

# for循环遍历字符串
show_title("✅ for循环遍历字符串 - 逐个字符欣赏")
print_with_delay("for循环也可以用来逐个查看字符串中的每个字符！")

# 示例3：遍历单词中的每个字母
word = "Python"

print_with_delay(f"让我们逐个字母来看 '{word}' 这个单词：")
for i, char in enumerate(word):
    print_with_delay(f"  第{i+1}个字母: {char}")

# 示例4：统计字符串中某个字符出现的次数
message = "Hello, Python World!"
search_char = "o"
count = 0

print_with_delay(
    f"\n统计字符串 '{message}' 中字母 '{search_char}' 出现的次数："
)
for char in message:
    if char == search_char:
        count += 1
        print_with_delay(f"  找到第{count}个 '{search_char}'")

print_with_delay(f"\n✨ 字母 '{search_char}' 在字符串中出现了 {count} 次")

# for循环使用range函数
show_title("✅ for循环使用range函数 - 生成数字序列")
print_with_delay("range()函数可以生成一个数字序列，非常适合用于循环！")
print_with_delay("range函数的基本用法：range(start, stop, step)")
print_with_delay("- start: 开始的数字（可选，默认为0）")
print_with_delay("- stop: 结束的数字（不包含）")
print_with_delay("- step: 步长（可选，默认为1）")

# 示例5：使用range进行简单的循环
print_with_delay("\n让我们打印1到5的数字：")
for i in range(1, 6):
    print_with_delay(f"  🔢 {i}")

# 示例6：使用range进行倒计时
print_with_delay("\n让我们来倒计时：")
for i in range(5, 0, -1):
    print_with_delay(f"  🎉 {i}")
print_with_delay("  🎆 开始！")

# 示例7：使用range生成指定步长的序列
print_with_delay("\n0到10之间的偶数：")
for i in range(0, 11, 2):  # 从0开始，到11结束（不包含11），步长为2
    print_with_delay(f"  🔢 {i}")

# for循环中的else子句
show_title("✅ for循环中的else子句 - 循环正常结束的奖励")
print_with_delay("你知道吗？for循环也可以有else子句！")
print_with_delay("当循环正常结束（没有被break打断）时，就会执行else里的代码！")

# 示例8：检查列表中是否包含某个元素
magical_items = ["魔法书", "魔杖", "魔法药水", "魔法水晶"]
search_item = "魔法药水"

print_with_delay(f"\n在魔法物品列表中寻找 '{search_item}'：")
for item in magical_items:
    print_with_delay(f"  检查: {item}")
    if item == search_item:
        print_with_delay(f"  🎯 找到了 '{search_item}'！")
        break  # 找到后跳出循环
else:
    # 如果循环正常结束（没有找到），执行else块
    print_with_delay(f"  ❌ 没有找到 '{search_item}'")

# for循环的实际应用
show_title("💡 for循环的实际应用")
print_with_delay("让我们看看for循环在实际编程中的应用场景！")

# 示例9：打印九九乘法表的一部分
print_with_delay("\n打印一个简单的乘法表：")
for i in range(1, 6):
    row = ""
    for j in range(1, i + 1):
        row += f"{j} × {i} = {i * j}\t"
    print_with_delay(row)

# 示例10：处理用户输入的多个数字
print_with_delay("\n计算多个数字的平均值：")
scores = [85, 92, 78, 90, 88]
total_score = 0

for score in scores:
    total_score += score
    print_with_delay(f"  添加分数：{score}")

average = total_score / len(scores)
print_with_delay(f"\n✨ 平均分是：{average:.2f}")

# 总结
show_title("📝 for循环总结")
print_with_delay("通过本示例，你已经学会了：")
print_with_delay("✅ 使用for循环遍历列表中的元素")
print_with_delay("✅ 使用for循环遍历字符串中的字符")
print_with_delay("✅ 使用range()函数生成数字序列")
print_with_delay("✅ 理解for循环中的else子句")
print_with_delay("✅ for循环在实际编程中的应用")

print_with_delay("\n现在，你已经掌握了使用for循环让代码重复执行的能力！")
print_with_delay("下一课，我们将学习另一种循环结构 - while循环！ 🚀")
