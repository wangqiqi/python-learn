"""
🧠 条件判断魔法：if语句入门

学习目标：
- 掌握基本if语句的使用方法和语法
- 理解if-else语句的二选一逻辑结构
- 学会使用if-elif-else处理多种可能性的情况
- 掌握嵌套if语句的使用技巧

学徒注意事项：
- 注意条件表达式后的冒号(":")不可省略
- 代码块的缩进必须保持一致（推荐使用4个空格）
- 嵌套if语句容易导致逻辑复杂，尽量保持层级简单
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
    animate_text("欢迎来到Python魔法学院 - 条件判断魔法课堂！", 0.05)
    time.sleep(0.5)
    animate_text("在这里，你将学习如何赋予程序判断和决策的能力！", 0.05)
    time.sleep(0.5)
    animate_text("让我们开始这段奇妙的魔法之旅吧！", 0.05)
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")


# 启动魔法课程
show_magic_intro()

# 基本的if语句
show_title("✅ 基本的if语句 - 简单的决策")
print_with_delay("if语句就像一个简单的开关，条件满足时就执行某些代码！")

# 示例1：判断是否成年
age = 18
print_with_delay(f"假设你今年 {age} 岁...")
if age >= 18:
    print_with_delay("🎉 恭喜你，已经成年了！")
    print_with_delay("🚗 你可以考取驾照了。")

# 示例2：判断数字是否为正数
number = 42
print_with_delay(f"数字 {number} 是正数吗？")
if number > 0:
    print_with_delay(f"✅ {number} 是正数！")
    print_with_delay("正数可以表示很多有意义的量，比如温度、收入等。")

# if-else语句
show_title("✅ if-else语句 - 二选一的选择")
print_with_delay("if-else语句让程序在两种可能性中做出选择！")

# 示例3：判断天气情况
weather = "下雨"
print_with_delay(f"今天的天气是：{weather}")
if weather == "下雨":
    print_with_delay("☂️ 今天有雨，请带伞出门。")
    print_with_delay("🌧️ 记得穿防水的鞋子哦！")
else:
    print_with_delay("☀️ 今天天气不错，适合户外活动。")
    print_with_delay("🕶️ 别忘了擦防晒霜！")

# 示例4：判断是否通过考试
score = 75
passing_score = 60
print_with_delay(f"你的考试成绩是：{score}分")
if score >= passing_score:
    print_with_delay("✅ 恭喜你通过了考试！")
    print_with_delay("🎉 可以放松一下了。")
else:
    print_with_delay("❌ 很遗憾，你没有通过考试。")
    print_with_delay("📚 下次要更加努力哦！")

# if-elif-else语句
show_title("✅ if-elif-else语句 - 多分支的选择")
print_with_delay("当有多种可能的情况时，我们可以使用if-elif-else语句！")

# 示例5：根据分数评级
exam_score = 85
print_with_delay(f"你在考试中得了 {exam_score} 分")

if exam_score >= 90:
    print_with_delay("🏆 优秀！太棒了！")
    print_with_delay("🎊 你真是个学霸！")
elif exam_score >= 80:
    print_with_delay("👍 良好！继续保持！")
    print_with_delay("📚 再加把劲就能拿优秀了！")
elif exam_score >= 70:
    print_with_delay("⭐ 中等！还不错。")
    print_with_delay("💪 还有提升空间！")
elif exam_score >= 60:
    print_with_delay("✅ 及格！勉强过关。")
    print_with_delay("📝 下次要更加认真复习！")
else:
    print_with_delay("❌ 不及格，需要努力！")
    print_with_delay("📚 不要灰心，重新复习一定能进步！")

# 示例6：判断星期几
day_of_week = "星期六"
print_with_delay(f"今天是：{day_of_week}")

if day_of_week == "星期一":
    print_with_delay("😴 星期一，打起精神来！")
elif day_of_week == "星期五":
    print_with_delay("🎉 星期五，周末就要到了！")
elif day_of_week in ["星期六", "星期日"]:
    print_with_delay("🌟 周末愉快！好好休息！")
else:
    print_with_delay("💼 工作日，继续努力工作！")

# 嵌套的if语句
show_title("✅ 嵌套的if语句 - 层层递进的判断")
print_with_delay("有时候，我们需要在一个判断的结果里，再做另一个判断！")

# 示例7：判断是否可以进入网吧
age = 19
has_id = True

print_with_delay(f"你的年龄是：{age} 岁")
print_with_delay(f"你{'携带了' if has_id else '没有携带'}身份证")

if age >= 18:
    print_with_delay("👨‍💼 你已经成年了。")
    if has_id:
        print_with_delay("✅ 你可以进入网吧。")
        print_with_delay("🎮 但记得合理安排上网时间哦！")
    else:
        print_with_delay("❌ 请出示有效身份证件。")
        print_with_delay("🪪 下次记得带上身份证！")
else:
    print_with_delay("👶 你还未成年，不能进入网吧。")
    print_with_delay("⏳ 再等几年吧！")

# 示例8：购买商品的决策过程
has_enough_money = True
is_in_stock = False
item = "高级魔法书"

print_with_delay(f"你想买一本《{item}》")
if has_enough_money:
    print_with_delay("💰 你有足够的钱购买这本书。")
    if is_in_stock:
        print_with_delay("✅ 太好了，这本书有货！")
        print_with_delay("📚 你成功购买了这本魔法书！")
    else:
        print_with_delay("❌ 很遗憾，这本书缺货了。")
        print_with_delay("⏰ 请稍后再来查看。")
else:
    print_with_delay("💸 你没有足够的钱购买这本书。")
    print_with_delay("💪 继续努力赚钱吧！")

# 总结
show_title("📝 条件判断语句总结")
print_with_delay("通过本示例，你已经学会了：")
print_with_delay("✅ 基本的if语句：简单的条件判断")
print_with_delay("✅ if-else语句：二选一的选择")
print_with_delay("✅ if-elif-else语句：处理多种可能性")
print_with_delay("✅ 嵌套的if语句：实现复杂的条件判断")

print_with_delay("\n现在，你已经掌握了让程序做出决策的基本能力！")
print_with_delay("下一课，我们将学习如何使用逻辑运算符组合多个条件！ 🚀")
