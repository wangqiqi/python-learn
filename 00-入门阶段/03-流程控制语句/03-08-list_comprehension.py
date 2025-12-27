"""
✨ 列表推导式魔法：Python一行代码的艺术

学习目标：
- 理解列表推导式的基本概念和语法结构
- 掌握基本列表推导式的创建方法
- 学会使用带条件的列表推导式
- 了解多层循环列表推导式的应用
- 掌握在列表推导式中使用if-else条件判断
- 理解列表推导式的性能特点和适用场景

学徒注意事项：
- 优先使用列表推导式简化循环代码
- 复杂逻辑不适合使用列表推导式，会降低可读性
- 多层嵌套的列表推导式应谨慎使用
- 记住列表推导式比传统循环更高效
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
    animate_text("欢迎来到Python魔法学院 - 列表推导式魔法课堂！", 0.05)
    time.sleep(0.5)
    animate_text("在这里，你将学习如何用一行代码创造魔法般的效果！", 0.05)
    time.sleep(0.5)
    animate_text(
        "列表推导式是Python的优雅魔法，让你的代码更简洁、更高效！", 0.05
    )
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")


# 启动魔法课程
show_magic_intro()

show_title("🔍 什么是列表推导式？")
print_with_delay("列表推导式是Python中创建列表的一种简洁方法：")
print_with_delay("✅ 使用一行代码完成原本需要for循环和条件判断才能完成的任务")
print_with_delay("✅ 语法：[表达式 for 变量 in 可迭代对象 if 条件]")
print_with_delay("✅ 可以替代传统的for循环，使代码更加简洁易读")
print_with_delay("✅ 通常比传统的for循环效率更高")

# 基本的列表推导式
show_title("✨ 基本的列表推导式")
print_with_delay("让我们从最基本的列表推导式开始学习。")

# 示例1：创建数字列表
print_with_delay("\n示例1：创建数字列表")
print_with_delay("传统方法：使用for循环创建列表")
squares_traditional = []
for i in range(1, 6):
    squares_traditional.append(i * i)
print_with_delay(f"  结果：{squares_traditional}")

print_with_delay("\n列表推导式方法：")
squares_comprehension = [i * i for i in range(1, 6)]
print_with_delay(f"  结果：{squares_comprehension}")

# 示例2：转换字符串中的字符
print_with_delay("\n示例2：转换字符串中的字符")
magic_word = "python"

print_with_delay("传统方法：将字符串中的每个字符转换为大写")
upper_chars_traditional = []
for char in magic_word:
    upper_chars_traditional.append(char.upper())
print_with_delay(f"  结果：{upper_chars_traditional}")

print_with_delay("\n列表推导式方法：")
upper_chars_comprehension = [char.upper() for char in magic_word]
print_with_delay(f"  结果：{upper_chars_comprehension}")

# 带条件的列表推导式
show_title("✨ 带条件的列表推导式")
print_with_delay("列表推导式可以包含条件判断，筛选出符合条件的元素。")

# 示例3：筛选偶数
print_with_delay("\n示例3：筛选偶数")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print_with_delay("传统方法：筛选出列表中的偶数")
evens_traditional = []
for num in numbers:
    if num % 2 == 0:
        evens_traditional.append(num)
print_with_delay(f"  结果：{evens_traditional}")

print_with_delay("\n列表推导式方法：")
evens_comprehension = [num for num in numbers if num % 2 == 0]
print_with_delay(f"  结果：{evens_comprehension}")

# 示例4：筛选并转换
print_with_delay("\n示例4：筛选并转换")
print_with_delay("筛选出大于5的数字，并计算它们的平方")

print_with_delay("传统方法：")
results_traditional = []
for num in numbers:
    if num > 5:
        results_traditional.append(num * num)
print_with_delay(f"  结果：{results_traditional}")

print_with_delay("\n列表推导式方法：")
results_comprehension = [num * num for num in numbers if num > 5]
print_with_delay(f"  结果：{results_comprehension}")

# 多层循环的列表推导式
show_title("✨ 多层循环的列表推导式")
print_with_delay("列表推导式支持多层循环，可以处理更复杂的数据结构。")

# 示例5：生成笛卡尔积
print_with_delay("\n示例5：生成笛卡尔积")
colors = ["红", "绿", "蓝"]
sizes = ["小", "中", "大"]

print_with_delay("传统方法：生成颜色和尺寸的所有组合")
combinations_traditional = []
for color in colors:
    for size in sizes:
        combinations_traditional.append(f"{color}{size}")
print_with_delay(f"  结果：{combinations_traditional}")

print_with_delay("\n列表推导式方法：")
combinations_comprehension = [
    f"{color}{size}" for color in colors for size in sizes
]
print_with_delay(f"  结果：{combinations_comprehension}")

# 示例6：处理二维列表
print_with_delay("\n示例6：处理二维列表")
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print_with_delay("传统方法：将二维列表展平为一维列表")
flattened_traditional = []
for row in matrix:
    for num in row:
        flattened_traditional.append(num)
print_with_delay(f"  结果：{flattened_traditional}")

print_with_delay("\n列表推导式方法：")
flattened_comprehension = [num for row in matrix for num in row]
print_with_delay(f"  结果：{flattened_comprehension}")

# if-else与列表推导式
show_title("✨ if-else与列表推导式")
print_with_delay("列表推导式中可以同时使用if-else条件判断。")

# 示例7：条件转换
print_with_delay("\n示例7：条件转换")
print_with_delay("将列表中的数字转换为'偶数'或'奇数'")

print_with_delay("传统方法：")
results_traditional = []
for num in numbers:
    if num % 2 == 0:
        results_traditional.append("偶数")
    else:
        results_traditional.append("奇数")
print_with_delay(f"  结果：{results_traditional}")

print_with_delay("\n列表推导式方法：")
results_comprehension = ["偶数" if num % 2 == 0 else "奇数" for num in numbers]
print_with_delay(f"  结果：{results_comprehension}")

# 示例8：根据条件进行不同的计算
print_with_delay("\n示例8：根据条件进行不同的计算")
print_with_delay("偶数保持不变，奇数加倍")

print_with_delay("传统方法：")
modified_traditional = []
for num in numbers:
    if num % 2 == 0:
        modified_traditional.append(num)
    else:
        modified_traditional.append(num * 2)
print_with_delay(f"  结果：{modified_traditional}")

print_with_delay("\n列表推导式方法：")
modified_comprehension = [num if num % 2 == 0 else num * 2 for num in numbers]
print_with_delay(f"  结果：{modified_comprehension}")

# 列表推导式的实际应用场景
show_title("💡 列表推导式的实际应用场景")
print_with_delay("让我们看看列表推导式在实际编程中的应用场景！")

# 示例9：数据清洗
print_with_delay("\n示例9：数据清洗")
print_with_delay("清理包含空值和无效值的列表")
raw_data = ["apple", "", "banana", None, "cherry", "   ", "date"]

print_with_delay(f"原始数据：{raw_data}")
print_with_delay("清理后的数据（去除空字符串和None值）：")
clean_data = [item for item in raw_data if item and item.strip()]
print_with_delay(f"  结果：{clean_data}")

# 示例10：数据转换
print_with_delay("\n示例10：数据转换")
print_with_delay("将温度从摄氏度转换为华氏度")
celsius_temps = [0, 10, 20, 30, 40, 50]

print_with_delay(f"摄氏度：{celsius_temps}")
print_with_delay("转换为华氏度：")
fahrenheit_temps = [(temp * 9 / 5) + 32 for temp in celsius_temps]
print_with_delay(f"  结果：{fahrenheit_temps}")

# 示例11：文本处理
print_with_delay("\n示例11：文本处理")
print_with_delay("提取句子中的单词并转换为小写")
sentence = "Python Is A Powerful Programming Language"

print_with_delay(f"原始句子：{sentence}")
print_with_delay("提取单词并转为小写：")
words = [word.lower() for word in sentence.split()]
print_with_delay(f"  结果：{words}")

# 列表推导式的优缺点
show_title("⚖️ 列表推导式的优缺点")
print_with_delay(
    "列表推导式是Python的一个强大特性，了解它的优缺点有助于我们更好地使用它："
)

print_with_delay("\n优点：")
print_with_delay("✅ 代码更加简洁易读，可以用一行代码代替多行循环")
print_with_delay("✅ 通常比传统的for循环效率更高")
print_with_delay("✅ 减少了出错的可能性")
print_with_delay("✅ 符合Python的'简洁胜于复杂'的设计哲学")

print_with_delay("\n缺点：")
print_with_delay("⚠️ 对于过于复杂的逻辑，可能会降低代码的可读性")
print_with_delay("⚠️ 初学者可能需要时间适应这种语法")
print_with_delay("⚠️ 多层嵌套的列表推导式可能难以理解和维护")

# 总结
show_title("📝 列表推导式总结")
print_with_delay("通过本示例，你已经学会了：")
print_with_delay("✅ 列表推导式的基本语法和用法")
print_with_delay("✅ 如何创建基本的列表推导式")
print_with_delay("✅ 如何在列表推导式中使用条件判断")
print_with_delay("✅ 如何使用多层循环的列表推导式")
print_with_delay("✅ 如何在列表推导式中使用if-else条件")
print_with_delay("✅ 列表推导式的实际应用场景")
print_with_delay("✅ 列表推导式的优缺点")

print_with_delay("\n现在，你已经掌握了使用列表推导式的能力！")
print_with_delay("这个强大的Python特性可以让你的代码更加优雅和高效！ 🚀")
