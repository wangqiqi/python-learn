"""
🔄 持续魔法：Python while循环详解

学习目标：
- 掌握while循环的基本语法和工作原理
- 理解while循环的条件控制机制
- 学会使用break语句跳出循环
- 了解while循环与for循环的区别与适用场景
- 能够在实际编程中灵活运用while循环

学徒注意事项：
- 确保循环条件最终会变为False，避免无限循环
- 在循环体内正确更新循环变量
- 已知循环次数时优先使用for循环
- 复杂条件下注意逻辑的清晰性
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
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    animate_text("欢迎来到Python魔法学院 - 持续魔法课堂！", 0.05)
    time.sleep(0.5)
    animate_text("在这里，你将学习如何使用while循环让代码持续执行！", 0.05)
    time.sleep(0.5)
    animate_text("掌握持续魔法，让你的程序拥有持久运行的能力！", 0.05)
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")

# 启动魔法课程
show_magic_intro()

show_title("🔍 什么是while循环？")
print_with_delay("while循环是一种条件循环，它的特点是：")
print_with_delay("✅ 只要条件为真，就会一直执行循环体中的代码")
print_with_delay("✅ 适合于不确定循环次数，但知道循环结束条件的情况")
print_with_delay("✅ 格式：while 条件: 循环体")

# while循环基本示例
show_title("✅ while循环基本示例")
print_with_delay("让我们从简单的例子开始，看看while循环是如何工作的！")

# 示例1：打印从1到5的数字
print_with_delay("\n打印从1到5的数字：")
count = 1
while count <= 5:
    print_with_delay(f"  🔢 {count}")
    count += 1  # 不要忘记增加计数器，否则会陷入死循环！

# 示例2：计算1到10的和
print_with_delay("\n计算1到10的和：")
count = 1
sum_result = 0

while count <= 10:
    sum_result += count
    print_with_delay(f"  现在加到 {count}，总和是 {sum_result}")
    count += 1

print_with_delay(f"\n✨ 1到10的和是：{sum_result}")

# while循环的条件变化
show_title("✅ while循环的条件变化")
print_with_delay("while循环的条件可以是任何能返回布尔值的表达式！")

# 示例3：倒计时
print_with_delay("\n让我们来一个倒计时：")
seconds = 5
while seconds > 0:
    print_with_delay(f"  ⏰ {seconds}...")
    seconds -= 1
print_with_delay("  🎉 时间到！")

# 示例4：猜数字游戏的简化版
print_with_delay("\n简单的猜数字游戏：")
guess_count = 0
max_guesses = 3
secret_number = 7

print_with_delay("我想了一个1到10之间的数字，你有3次机会来猜它！")
print_with_delay("（为了演示，我直接告诉你答案是7）")

while guess_count < max_guesses:
    # 在实际游戏中，这里应该让用户输入猜测的数字
    # 但为了演示，我们直接使用预设的值
    guess = 7  # 假设用户猜对了
    guess_count += 1
    
    print_with_delay(f"\n第{guess_count}次猜测：")
    print_with_delay(f"  你猜的是：{guess}")
    
    if guess == secret_number:
        print_with_delay(f"  🎉 恭喜你猜对了！答案就是{secret_number}。")
        print_with_delay(f"  你一共猜了{guess_count}次。")
        break  # 猜对了，跳出循环
    else:
        remaining_guesses = max_guesses - guess_count
        print_with_delay(f"  ❌ 猜错了！")
        if remaining_guesses > 0:
            print_with_delay(f"  你还有{remaining_guesses}次机会。")
        else:
            print_with_delay(f"  你已经用完了所有{max_guesses}次机会！")
            print_with_delay(f"  正确的数字是：{secret_number}")

# 无限循环与break语句
show_title("⚠️ 无限循环与break语句")
print_with_delay("如果while的条件永远为真，就会形成无限循环！")
print_with_delay("我们可以使用break语句来跳出无限循环。")

# 示例5：使用break跳出无限循环
print_with_delay("\n演示如何使用break跳出无限循环：")
print_with_delay("（我们将模拟一个简单的命令行界面）")

command = ""
print_with_delay("输入'quit'退出程序：")

# 为了演示，我们只执行3次循环
loop_count = 0
while True:
    # 在实际应用中，这里应该让用户输入命令
    # 但为了演示，我们使用预设的命令
    loop_count += 1
    if loop_count == 1:
        command = "help"
    elif loop_count == 2:
        command = "status"
    else:
        command = "quit"
    
    print_with_delay(f"\n> 你输入的命令是：{command}")
    
    if command == "help":
        print_with_delay("  📚 帮助信息：这是一个演示程序。")
    elif command == "status":
        print_with_delay("  ✅ 系统状态：一切正常。")
    elif command == "quit":
        print_with_delay("  👋 正在退出程序...")
        break  # 跳出无限循环
    else:
        print_with_delay("  ❌ 未知命令，请输入'help'获取帮助。")
    
    if loop_count >= 3:
        break  # 防止无限循环

# while循环的实际应用
show_title("💡 while循环的实际应用")
print_with_delay("让我们看看while循环在实际编程中的应用场景！")

# 示例6：模拟简单的计算器
print_with_delay("\n简单的加法计算器：")
print_with_delay("输入0结束计算。")

total = 0
while True:
    # 在实际应用中，这里应该让用户输入数字
    # 但为了演示，我们使用预设的数字
    number = 10 if total == 0 else 5 if total == 10 else 0
    
    print_with_delay(f"\n> 输入的数字是：{number}")
    
    if number == 0:
        print_with_delay("  🔄 计算结束。")
        break
    
    total += number
    print_with_delay(f"  🔢 当前总和：{total}")

print_with_delay(f"\n✨ 最终计算结果：{total}")

# 示例7：生成斐波那契数列
print_with_delay("\n生成斐波那契数列的前10个数：")

n = 10  # 要生成的斐波那契数的个数
first, second = 0, 1
count = 0

print_with_delay("斐波那契数列：")
while count < n:
    print_with_delay(f"  {first}")
    nth = first + second
    # 更新值
    first = second
    second = nth
    count += 1

# while循环的注意事项
show_title("⚠️ while循环的注意事项")
print_with_delay("使用while循环时，需要特别注意以下几点：")
print_with_delay("✅ 确保循环条件最终会变为False，否则会形成无限循环")
print_with_delay("✅ 在循环体内正确更新循环变量")
print_with_delay("✅ 考虑使用break语句来处理特殊情况")
print_with_delay("✅ 对于已知循环次数的情况，优先使用for循环")

# 总结
show_title("📝 while循环总结")
print_with_delay("通过本示例，你已经学会了：")
print_with_delay("✅ while循环的基本结构和用法")
print_with_delay("✅ 如何在循环中更新条件变量")
print_with_delay("✅ 如何使用break语句跳出循环")
print_with_delay("✅ while循环与for循环的区别")
print_with_delay("✅ while循环的实际应用场景")

print_with_delay("\n现在，你已经掌握了使用while循环的能力！")
print_with_delay("下一课，我们将学习如何使用break和continue语句控制循环的流程！ 🚀")