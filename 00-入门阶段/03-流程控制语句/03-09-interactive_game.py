"""
🎮 魔法猜数字游戏：Python流程控制实战

学习目标：
- 理解并掌握if语句的实际应用
- 学会使用while循环控制游戏流程
- 掌握条件判断在实际项目中的运用
- 了解如何使用数据结构存储游戏历史
- 学习如何综合运用流程控制语句构建完整程序
- 培养解决实际问题的编程思维

学徒注意事项：
- 关注游戏中的条件判断逻辑
- 理解循环控制的实现方式
- 学习如何组织复杂的程序结构
- 尝试思考如何扩展游戏功能
- 注意代码中的注释和函数设计
"""

# 导入必要的魔法卷轴
import time
import random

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

def print_magical_divider():
    """打印魔法风格的分隔线"""
    print("\n✨" + "✧" * 40 + "✨\n")

def get_random_quote():
    """获取随机的魔法励志语录"""
    quotes = [
        "魔法的力量来自于实践和探索！",
        "每个错误都是进步的阶梯！",
        "坚持练习，你将成为伟大的魔法师！",
        "耐心是成功的关键！",
        "编程的魅力在于创造！"
    ]
    return random.choice(quotes)

# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    animate_text("欢迎来到Python魔法学院 - 魔法猜数字游戏！", 0.05)
    time.sleep(0.5)
    animate_text("在这个神秘的魔法世界里，你需要运用智慧猜出隐藏的魔法数字...", 0.05)
    time.sleep(0.5)
    animate_text("准备好了吗？让我们开始这场魔法冒险吧！", 0.05)
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")

# 启动魔法游戏
show_magic_intro()

show_title("🎮 游戏规则")
print_with_delay("🎯 游戏目标：猜出魔法书隐藏的神秘数字")
print_with_delay("🔢 数字范围：1到100之间的整数")
print_with_delay("💡 游戏提示：系统会根据你的猜测给出'太大了'或'太小了'的提示")
print_with_delay("🏆 胜利条件：在限定的次数内猜对数字")
print_with_delay("⏱️ 游戏难度：你可以选择不同难度，影响猜测次数")

# 定义游戏难度
show_title("⚔️ 选择难度")
difficulties = {
    1: {"name": "魔法学徒", "attempts": 10},
    2: {"name": "高级魔法师", "attempts": 7},
    3: {"name": "大魔导师", "attempts": 5}
}

print_with_delay("请选择你的魔法师等级（输入对应数字）：")
for level, info in difficulties.items():
    print_with_delay(f"  {level}. {info['name']} - {info['attempts']}次猜测机会")

# 模拟用户选择难度（实际游戏中应该让用户输入）
# 为了演示，我们默认选择魔法学徒难度
user_choice = 1
selected_difficulty = difficulties[user_choice]

print_with_delay(f"\n你选择了：{selected_difficulty['name']}级别")
print_with_delay(f"你将拥有{selected_difficulty['attempts']}次猜测机会")

# 生成神秘的魔法数字
secret_number = random.randint(1, 100)
print_with_delay("\n📜 魔法书正在生成一个神秘数字...")
print_with_delay("💫 数字已锁定在1到100之间")
print_with_delay("🎯 准备开始你的猜测吧！")

# 开始游戏
attempts_left = selected_difficulty['attempts']
guesses = []
game_over = False

while attempts_left > 0 and not game_over:
    print_magical_divider()
    print_with_delay(f"🌟 第{selected_difficulty['attempts'] - attempts_left + 1}轮猜测 🌟")
    print_with_delay(f"剩余猜测次数：{attempts_left}")
    
    # 模拟用户输入猜测的数字（实际游戏中应该让用户输入）
    # 为了演示，我们使用预设的猜测值
    if selected_difficulty['name'] == "魔法学徒":
        # 魔法学徒难度的预设猜测值
        if len(guesses) == 0:
            guess = 50
        elif len(guesses) == 1:
            guess = 75
        elif len(guesses) == 2:
            guess = 63
        elif len(guesses) == 3:
            guess = secret_number  # 第四次猜测正确
    else:
        # 其他难度也设置为在有限次数内猜对
        if len(guesses) < selected_difficulty['attempts'] - 1:
            guess = random.randint(1, 100)
        else:
            guess = secret_number
    
    print_with_delay(f"你猜测的数字是：{guess}")
    
    # 将猜测添加到历史记录
    guesses.append(guess)
    
    # 检查猜测是否正确
    if guess < secret_number:
        print_with_delay("📉 太小了！魔法数字比这更大")
        attempts_left -= 1
    elif guess > secret_number:
        print_with_delay("📈 太大了！魔法数字比这更小")
        attempts_left -= 1
    else:
        print_with_delay("🎉 恭喜你！你猜对了魔法数字！")
        print_with_delay(f"✨ 神秘的魔法数字就是：{secret_number}")
        print_with_delay(f"你用了{len(guesses)}次就找到了答案！")
        
        # 根据猜测次数给予评价
        if len(guesses) == 1:
            print_with_delay("🏆 太厉害了！你是天生的魔法师！")
        elif len(guesses) <= 3:
            print_with_delay("💎 非常棒！你的魔法感知力很强！")
        elif len(guesses) <= 5:
            print_with_delay("👍 做得不错！继续努力！")
        else:
            print_with_delay("✅ 恭喜你完成了挑战！")
        
        game_over = True
        
        # 显示魔法格言
        print_with_delay("\n📜 魔法格言：")
        print_with_delay(f"  '{get_random_quote()}'")

# 如果用完了所有猜测机会
if attempts_left == 0 and not game_over:
    print_magical_divider()
    print_with_delay("😢 很遗憾！你用完了所有的猜测机会")
    print_with_delay(f"✨ 神秘的魔法数字是：{secret_number}")
    print_with_delay("📚 不要灰心，继续练习你的魔法感知能力！")
    
    # 显示魔法鼓励
    print_with_delay("\n💪 魔法鼓励：")
    print_with_delay("  '失败是成功之母，每一次尝试都是魔法能量的积累！'")

# 显示游戏统计信息
show_title("📊 游戏统计")
print_with_delay(f"你总共猜测了{len(guesses)}次")
print_with_delay(f"你的猜测记录：{guesses}")

# 计算猜测的准确度
if game_over:
    # 计算平均每次猜测接近目标的程度
    accuracy_sum = 0
    for i, g in enumerate(guesses[:-1]):  # 排除最后一次正确的猜测
        accuracy_sum += abs(g - secret_number)
    
    if len(guesses) > 1:
        average_distance = accuracy_sum / (len(guesses) - 1)
        print_with_delay(f"平均每次猜测与目标的距离：{average_distance:.1f}")
        
        # 根据平均距离给予评价
        if average_distance <= 5:
            print_with_delay("🎯 你的魔法感知力非常精准！")
        elif average_distance <= 15:
            print_with_delay("🎯 你的魔法感知力不错！")
        else:
            print_with_delay("🎯 继续练习，你的魔法感知力会越来越强！")

# 询问是否再玩一次
show_title("🎲 再玩一次？")
print_with_delay("如果你想再玩一次，只需要重新运行这个程序！")
print_with_delay("每一次游戏都会生成一个新的神秘数字！")

# 游戏结束
print_magical_divider()
print_with_delay("👋 感谢你体验魔法猜数字游戏！")
print_with_delay("🧙‍♂️ 希望你在Python魔法学院的学习之旅愉快！")
print_with_delay("✨ 下次再见！")

# 展示本游戏中使用的流程控制知识
show_title("🧠 游戏中使用的流程控制知识")
print_with_delay("在这个魔法猜数字游戏中，我们综合运用了以下流程控制知识：")
print_with_delay("✅ if语句：用于判断猜测的数字与神秘数字的大小关系")
print_with_delay("✅ while循环：控制游戏的进行，直到猜对或用完猜测次数")
print_with_delay("✅ 条件判断：检查游戏是否结束、猜测是否正确等")
print_with_delay("✅ 循环控制：通过减少剩余次数来控制循环的结束")
print_with_delay("✅ 数据存储：使用列表存储猜测历史记录")

print_with_delay("\n现在，你可以尝试自己修改这个游戏，添加更多有趣的功能！")
print_with_delay("例如：增加多个关卡、添加特殊道具、实现多人对战等。")
print_with_delay("发挥你的创造力，打造属于你自己的魔法游戏吧！ 🚀")