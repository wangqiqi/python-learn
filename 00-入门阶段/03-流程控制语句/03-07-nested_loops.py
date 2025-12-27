"""
🔄 循环的魔法嵌套：Python嵌套循环详解

学习目标：
- 理解嵌套循环的基本概念和工作原理
- 掌握嵌套for循环的使用方法
- 学会嵌套while循环的应用技巧
- 了解for循环和while循环的混合嵌套
- 掌握嵌套循环的实际应用场景
- 理解嵌套循环的性能考量

学徒注意事项：
- 嵌套循环的时间复杂度较高，注意性能问题
- 尽量减少嵌套层数，通常不超过3层
- 使用有意义的循环变量名提高可读性
- 考虑是否有更高效的算法替代嵌套循环
- 处理大型数据集时特别注意性能影响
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
    animate_text("欢迎来到Python魔法学院 - 循环的魔法嵌套课堂！", 0.05)
    time.sleep(0.5)
    animate_text("在这里，你将学习如何在一个循环内部使用另一个循环！", 0.05)
    time.sleep(0.5)
    animate_text(
        "掌握嵌套循环的魔法，让你的代码能够处理更复杂的数据和图案！", 0.05
    )
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")


# 启动魔法课程
show_magic_intro()

show_title("🔍 什么是嵌套循环？")
print_with_delay("嵌套循环是指在一个循环的内部再放置另一个循环：")
print_with_delay("✅ 外层循环每执行一次，内层循环会执行完整的一轮")
print_with_delay(
    "✅ 可以是for循环嵌套for循环，while循环嵌套while循环，或者混合嵌套"
)
print_with_delay("✅ 常用于处理二维数据，如矩阵、表格等")
print_with_delay("✅ 也用于生成各种模式和图形")

# 基本的嵌套for循环
show_title("🔄 基本的嵌套for循环")
print_with_delay("让我们从最简单的嵌套for循环开始学习。")

# 示例1：基本的嵌套循环结构
print_with_delay("\n示例1：基本的嵌套循环结构")
print_with_delay("外层循环控制行，内层循环控制列：")

for i in range(1, 4):  # 外层循环，控制行数（3行）
    print_with_delay(f"\n第{i}行：")
    for j in range(1, 4):  # 内层循环，控制列数（每行3个元素）
        print_with_delay(f"  元素({i},{j})", end="")
    print_with_delay("")  # 换行

# 示例2：打印乘法表
print_with_delay("\n示例2：打印5x5乘法表")
print_with_delay("这是嵌套循环的经典应用！")

# 打印表头
print_with_delay("  \t" + "\t".join([str(i) for i in range(1, 6)]))
print_with_delay("  " + "-" * 35)

# 打印乘法表内容
for i in range(1, 6):  # 外层循环，控制第一个乘数
    row = f"{i}\t|"
    for j in range(1, 6):  # 内层循环，控制第二个乘数
        row += f"\t{i * j}"
    print_with_delay(row)

# 示例3：遍历二维列表
print_with_delay("\n示例3：遍历二维列表")
print_with_delay("嵌套循环非常适合处理二维数据结构，如二维列表：")

# 定义一个二维列表（3行4列）
magic_matrix = [
    ["✨", "🔮", "🧙‍♂️", "📚"],
    ["🧪", "⚗️", "🧹", "🧙‍♀️"],
    ["🏰", "🏛️", "🔑", "🗝️"],
]

print_with_delay("遍历魔法矩阵中的所有元素：")
for i, row in enumerate(magic_matrix):
    print_with_delay(f"第{i+1}行：")
    for j, item in enumerate(row):
        print_with_delay(f"  位置({i+1},{j+1})：{item}")

# while循环的嵌套
show_title("🔄 while循环的嵌套")
print_with_delay("while循环也可以嵌套使用，处理需要动态条件的场景。")

# 示例4：使用嵌套while循环打印三角形
print_with_delay("\n示例4：使用嵌套while循环打印三角形")
print_with_delay("这是一个有趣的图案生成示例！")

rows = 5
row = 1

while row <= rows:  # 外层循环控制行数
    col = 1
    while col <= row:  # 内层循环控制每行的星星数量
        print_with_delay("*", end="")
        col += 1
    print_with_delay("")  # 换行
    row += 1

# 示例5：使用嵌套循环实现更复杂的图案
print_with_delay("\n示例5：使用嵌套循环实现更复杂的图案")
print_with_delay("让我们尝试生成一个钻石形状的图案：")

# 打印上半部分（包括中间行）
n = 3  # 钻石的半高度
for i in range(n):
    # 打印空格
    for j in range(n - i - 1):
        print_with_delay(" ", end="")
    # 打印星号
    for j in range(2 * i + 1):
        print_with_delay("*", end="")
    print_with_delay("")  # 换行

# 打印下半部分
for i in range(n - 1, 0, -1):
    # 打印空格
    for j in range(n - i):
        print_with_delay(" ", end="")
    # 打印星号
    for j in range(2 * i - 1):
        print_with_delay("*", end="")
    print_with_delay("")  # 换行

# for循环和while循环的混合嵌套
show_title("🔄 for循环和while循环的混合嵌套")
print_with_delay(
    "我们还可以混合使用for循环和while循环，根据具体需求选择合适的循环类型。"
)

# 示例6：混合嵌套循环模拟用户登录系统
print_with_delay("\n示例6：混合嵌套循环模拟用户登录系统")
print_with_delay("模拟一个多用户的登录验证过程：")

# 定义用户数据库
users = [
    {"username": "harry", "password": "potter"},
    {"username": "hermione", "password": "granger"},
    {"username": "ron", "password": "weasley"},
]

max_attempts = 3
attempt = 1

# 模拟用户登录尝试
while attempt <= max_attempts:  # 外层while循环控制尝试次数
    print_with_delay(f"\n第{attempt}次登录尝试：")

    # 模拟用户输入
    if attempt == 1:
        input_username = "draco"
        input_password = "malfoy"
    elif attempt == 2:
        input_username = "hermione"
        input_password = "wrong"
    else:
        input_username = "hermione"
        input_password = "granger"

    print_with_delay(f"  用户名：{input_username}")
    print_with_delay(f"  密码：{'*' * len(input_password)}")

    # 检查用户名和密码是否匹配
    login_successful = False
    for user in users:  # 内层for循环遍历用户数据库
        if (
            user["username"] == input_username
            and user["password"] == input_password
        ):
            print_with_delay(f"  🎉 登录成功！欢迎回来，{input_username}！")
            login_successful = True
            break  # 找到匹配的用户，退出for循环

    if login_successful:
        break  # 登录成功，退出while循环
    else:
        print_with_delay("  ❌ 用户名或密码错误！")
        if attempt < max_attempts:
            print_with_delay(f"  你还有{max_attempts - attempt}次尝试机会")
        else:
            print_with_delay("  你已经用完了所有尝试机会")

    attempt += 1

# 嵌套循环的实际应用场景
show_title("💡 嵌套循环的实际应用场景")
print_with_delay("让我们看看嵌套循环在实际编程中的应用场景！")

# 示例7：生成所有可能的组合
print_with_delay("\n示例7：生成所有可能的组合")
print_with_delay("嵌套循环常用于生成多个集合中元素的所有可能组合：")

colors = ["红", "绿", "蓝"]
sizes = ["小", "中", "大"]
styles = ["古典", "现代", "简约"]

print_with_delay(f"颜色：{colors}")
print_with_delay(f"尺寸：{sizes}")
print_with_delay(f"风格：{styles}")
print_with_delay("\n生成所有可能的产品组合：")

combinations = []
for color in colors:
    for size in sizes:
        for style in styles:
            combination = f"{color}{size}{style}"
            combinations.append(combination)
            print_with_delay(f"  ✨ {combination}")

print_with_delay(f"\n总共生成了{len(combinations)}种组合")

# 示例8：图像处理的简化模型
print_with_delay("\n示例8：图像处理的简化模型")
print_with_delay("在图像处理中，嵌套循环常用于遍历图像的每个像素：")

# 模拟一个简单的3x3图像
image = [
    [[255, 0, 0], [0, 255, 0], [0, 0, 255]],  # 第一行：红、绿、蓝
    [[255, 255, 0], [255, 0, 255], [0, 255, 255]],  # 第二行：黄、紫、青
    [[128, 128, 128], [255, 255, 255], [0, 0, 0]],  # 第三行：灰、白、黑
]

print_with_delay("遍历并处理图像中的每个像素：")
for i in range(len(image)):  # 遍历图像的每一行
    for j in range(len(image[i])):  # 遍历图像的每一列
        pixel = image[i][j]  # 获取当前像素的RGB值
        # 简单处理：计算像素的亮度（简化版）
        brightness = sum(pixel) // 3
        print_with_delay(
            f"  像素({i},{j})的RGB值：{pixel}，亮度：{brightness}"
        )

# 嵌套循环的注意事项
show_title("⚠️ 嵌套循环的注意事项")
print_with_delay("使用嵌套循环时，需要特别注意以下几点：")
print_with_delay("✅ 嵌套循环的时间复杂度较高，要注意性能问题")
print_with_delay("✅ 尽量减少嵌套的层数，通常不超过3层")
print_with_delay("✅ 为循环变量使用有意义的名称，提高代码可读性")
print_with_delay("✅ 考虑是否有更高效的算法可以替代嵌套循环")
print_with_delay("✅ 在处理大型数据集时，要特别注意嵌套循环的性能影响")

# 总结
show_title("📝 嵌套循环总结")
print_with_delay("通过本示例，你已经学会了：")
print_with_delay("✅ 嵌套循环的基本概念和结构")
print_with_delay("✅ 如何使用嵌套for循环")
print_with_delay("✅ 如何使用嵌套while循环")
print_with_delay("✅ 如何混合使用for循环和while循环")
print_with_delay("✅ 嵌套循环的实际应用场景")
print_with_delay("✅ 使用嵌套循环的注意事项")

print_with_delay("\n现在，你已经掌握了使用嵌套循环的能力！")
print_with_delay("这个强大的工具可以帮助你处理各种复杂的编程问题！ 🚀")
