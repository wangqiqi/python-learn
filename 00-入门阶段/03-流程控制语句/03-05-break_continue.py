"""
🛑 循环控制魔法：break和continue的灵活运用

学习目标：
- 理解break和continue语句的基本概念和作用
- 掌握在for循环中使用break和continue的方法
- 学会在while循环中使用break和continue控制流程
- 了解break和continue的实际应用场景
- 掌握循环控制语句的使用时机和注意事项

学徒注意事项：
- break语句只退出当前所在循环，不会退出外层循环
- continue语句只跳过当前循环剩余部分，进入下一次循环
- 过度使用可能使代码逻辑复杂，应谨慎使用
- 注意与条件判断的合理结合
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
    animate_text("欢迎来到Python魔法学院 - 循环控制魔法课堂！", 0.05)
    time.sleep(0.5)
    animate_text(
        "在这里，你将学习如何使用break和continue来掌控循环的魔法流程！", 0.05
    )
    time.sleep(0.5)
    animate_text("掌握这些魔法咒语，让你的循环更加灵活和强大！", 0.05)
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")


# 启动魔法课程
show_magic_intro()

show_title("🔍 什么是循环控制语句？")
print_with_delay("循环控制语句可以改变循环的正常执行流程：")
print_with_delay("✅ break：立即退出整个循环，不再执行循环体中的任何代码")
print_with_delay("✅ continue：跳过当前循环的剩余部分，直接进入下一次循环")
print_with_delay("✅ 它们可以让你的循环更加灵活，应对各种特殊情况")

# break语句的使用
show_title("🛑 break语句的使用")
print_with_delay("break语句用于立即退出循环，不再执行循环体中的任何代码。")
print_with_delay("当你找到需要的结果或满足特定条件时，可以使用break语句。")

# 示例1：使用break查找第一个满足条件的元素
print_with_delay("\n示例1：查找第一个大于10的数字")
numbers = [3, 8, 15, 7, 22, 9, 16]
print_with_delay(f"数字列表：{numbers}")

for num in numbers:
    print_with_delay(f"  正在检查：{num}")
    if num > 10:
        print_with_delay(f"  🎉 找到了第一个大于10的数字：{num}")
        break  # 找到后立即退出循环

# 示例2：使用break结束无限循环
print_with_delay("\n示例2：使用break结束无限循环")
print_with_delay("想象我们有一个永远运行的程序，直到用户输入'退出'命令")

print_with_delay("模拟用户输入：")
commands = ["开始", "设置", "状态", "退出"]

for cmd in commands:
    print_with_delay(f"  > 用户输入：{cmd}")

    if cmd == "开始":
        print_with_delay("  🚀 程序开始运行...")
    elif cmd == "设置":
        print_with_delay("  ⚙️ 打开设置菜单...")
    elif cmd == "状态":
        print_with_delay("  ✅ 显示系统状态...")
    elif cmd == "退出":
        print_with_delay("  👋 收到退出命令，正在退出程序...")
        break  # 退出循环，结束程序

    print_with_delay("  等待下一个命令...")

# continue语句的使用
show_title("🚶 continue语句的使用")
print_with_delay(
    "continue语句用于跳过当前循环的剩余部分，直接进入下一次循环。"
)
print_with_delay(
    "当你想跳过某些特定情况，但不想完全结束循环时，可以使用continue语句。"
)

# 示例3：使用continue跳过特定元素
print_with_delay("\n示例3：跳过偶数，只处理奇数")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print_with_delay(f"数字列表：{numbers}")
print_with_delay("我们只处理奇数，跳过偶数：")

for num in numbers:
    if num % 2 == 0:
        print_with_delay(f"  ⏭️ 跳过偶数：{num}")
        continue  # 跳过当前循环的剩余部分，进入下一次循环

    # 如果是奇数，执行下面的代码
    print_with_delay(f"  🔢 处理奇数：{num}")

# 示例4：使用continue过滤不符合条件的数据
print_with_delay("\n示例4：过滤不及格的成绩")
scores = [65, 45, 88, 72, 55, 90, 35, 82]
print_with_delay(f"成绩列表：{scores}")
print_with_delay("我们只关注及格的成绩（≥60分）：")

for score in scores:
    if score < 60:
        print_with_delay(f"  ❌ 成绩{score}不及格，不记录")
        continue  # 跳过不及格的成绩

    # 如果成绩及格，执行下面的代码
    print_with_delay(f"  ✅ 成绩{score}及格，已记录")

# break和continue在while循环中的应用
show_title("🔄 break和continue在while循环中的应用")
print_with_delay(
    "break和continue同样适用于while循环，可以帮助你控制while循环的执行流程。"
)

# 示例5：在while循环中使用break
print_with_delay("\n示例5：在while循环中使用break")
print_with_delay("模拟一个简单的登录系统，最多尝试3次")

max_attempts = 3
attempt = 1

while attempt <= max_attempts:
    print_with_delay(f"\n第{attempt}次尝试登录：")

    # 模拟用户输入
    if attempt == 3:
        username = "admin"
        password = "123456"
    else:
        username = "guest"
        password = "wrong"

    print_with_delay(f"  用户名：{username}")
    print_with_delay(f"  密码：{'*' * len(password)}")

    # 验证用户名和密码
    if username == "admin" and password == "123456":
        print_with_delay("  🎉 登录成功！")
        break  # 登录成功，退出循环
    else:
        print_with_delay("  ❌ 用户名或密码错误！")
        if attempt < max_attempts:
            print_with_delay(f"  你还有{max_attempts - attempt}次尝试机会")
        else:
            print_with_delay("  你已经用完了所有尝试机会")

    attempt += 1

# 示例6：在while循环中使用continue
print_with_delay("\n示例6：在while循环中使用continue")
print_with_delay("模拟一个简单的游戏，只接受有效的移动命令")

valid_commands = ["上", "下", "左", "右", "退出"]
command_count = 0
max_commands = 5

print_with_delay("游戏开始！请输入移动命令（上/下/左/右/退出）：")

while command_count < max_commands:
    command_count += 1

    # 模拟用户输入
    if command_count == 1:
        command = "上"
    elif command_count == 2:
        command = "跳"
    elif command_count == 3:
        command = "右"
    elif command_count == 4:
        command = "退出"

    print_with_delay(f"\n> 你的命令是：{command}")

    if command == "退出":
        print_with_delay("  👋 退出游戏，再见！")
        break  # 退出游戏
    elif command not in valid_commands:
        print_with_delay("  ❌ 无效命令！请重新输入。")
        continue  # 跳过无效命令，等待下一个命令

    # 处理有效命令
    print_with_delay(f"  ✅ 执行移动：{command}")

# 实际应用场景
show_title("💡 break和continue的实际应用场景")
print_with_delay("让我们看看break和continue在实际编程中的应用场景！")

# 示例7：查找特定文件
print_with_delay("\n示例7：在文件列表中查找特定文件")
files = [
    "README.md",
    "config.json",
    "data.csv",
    "app.py",
    "notes.txt",
    "main.py",
]
search_file = "app.py"

print_with_delay(f"在以下文件列表中查找'{search_file}'：")
print_with_delay(f"{files}")

found = False
for file in files:
    print_with_delay(f"  检查文件：{file}")
    if file == search_file:
        print_with_delay(f"  🎉 找到文件：{file}！")
        found = True
        break  # 找到后立即退出循环

if not found:
    print_with_delay(f"  ❌ 未找到文件：{search_file}")

# 示例8：处理数据时跳过错误值
print_with_delay("\n示例8：处理数据时跳过错误值")
data = [10, 15, -5, 20, 25, -10, 30]
print_with_delay(f"数据列表：{data}")
print_with_delay("我们只处理正数，跳过负数和零：")

sum_positive = 0
count_positive = 0

for num in data:
    if num <= 0:
        print_with_delay(f"  ⏭️ 跳过非正数：{num}")
        continue  # 跳过非正数

    # 处理正数
    print_with_delay(f"  🔢 处理正数：{num}")
    sum_positive += num
    count_positive += 1

if count_positive > 0:
    average = sum_positive / count_positive
    print_with_delay(f"\n✨ 正数的总和：{sum_positive}")
    print_with_delay(f"✨ 正数的个数：{count_positive}")
    print_with_delay(f"✨ 正数的平均值：{average}")
else:
    print_with_delay("\n❌ 没有找到正数数据")

# 注意事项
show_title("⚠️ break和continue的注意事项")
print_with_delay("使用break和continue时，需要特别注意以下几点：")
print_with_delay("✅ break语句只会退出当前所在的循环，不会退出外层循环")
print_with_delay("✅ continue语句只会跳过当前循环的剩余部分，不会跳过外层循环")
print_with_delay(
    "✅ 过度使用break和continue可能会使代码逻辑变得复杂，应谨慎使用"
)
print_with_delay(
    "✅ 在某些情况下，可以使用其他方式（如条件判断）代替break和continue"
)

# 总结
show_title("📝 break和continue总结")
print_with_delay("通过本示例，你已经学会了：")
print_with_delay("✅ break语句的作用：立即退出整个循环")
print_with_delay(
    "✅ continue语句的作用：跳过当前循环的剩余部分，进入下一次循环"
)
print_with_delay("✅ 如何在for循环中使用break和continue")
print_with_delay("✅ 如何在while循环中使用break和continue")
print_with_delay("✅ break和continue的实际应用场景")
print_with_delay("✅ 使用break和continue的注意事项")

print_with_delay("\n现在，你已经掌握了使用break和continue控制循环流程的能力！")
print_with_delay("下一课，我们将学习如何使用循环中的else子句！ 🚀")
