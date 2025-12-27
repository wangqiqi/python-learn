"""
🎮 Python流程控制大冒险 🎮

欢迎来到Python流程控制的奇妙世界！
在这里，我们将学习如何让程序根据不同条件做出决策，
以及如何让代码重复执行任务。
准备好开始这场冒险了吗？🚀
"""

# 导入必要的模块
import random
import time


# 添加一些动画效果的函数
def print_with_delay(text, delay=0.3):
    """打印文本并添加一点延迟，增加阅读体验"""
    print(text)
    time.sleep(delay)


def show_title(title):
    """显示带有装饰的标题"""
    print_with_delay(f"\n{'='*5} {title} {'='*5}")


def animate_text(text, delay=0.1):
    """逐字打印文本，创造打字机效果"""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


# 欢迎来到Python流程控制的奇妙世界！
print("🚀 欢迎来到Python流程控制大冒险！ 🚀")
animate_text(
    "在这个旅程中，我们将学习如何让程序做出决策和重复执行任务...", 0.05
)
print("\n想象一下：你是一个机器人，需要根据不同情况做出不同的反应！\n")

# 第一部分：条件判断 - 程序的决策能力
show_title("🧠 第一部分：条件判断 - 程序的决策能力")
print_with_delay(
    "条件判断就像给程序装上了大脑，让它能够根据不同情况做出不同的选择！"
)

# 基本的if语句
show_title("✅ 基本的if语句 - 简单的决策")
print_with_delay("if语句就像一个简单的开关，条件满足时就执行某些代码！")
age = 18

print_with_delay(f"假设你今年 {age} 岁...")
if age >= 18:
    print_with_delay("🎉 恭喜你，已经成年了！")
    print_with_delay("🚗 你可以考取驾照了。")

# if-else语句
show_title("✅ if-else语句 - 二选一的选择")
print_with_delay("if-else语句让程序在两种可能性中做出选择！")
weather_options = ["下雨", "晴天", "多云", "下雪"]
weather = random.choice(weather_options)

print_with_delay(f"今天的天气是：{weather}")
if weather == "下雨":
    print_with_delay("☂️ 今天有雨，请带伞出门。")
    print_with_delay("🌧️ 记得穿防水的鞋子哦！")
elif weather == "下雪":
    print_with_delay("❄️ 今天下雪了，路上可能很滑！")
    print_with_delay("🧤 出门一定要戴手套和围巾！")
elif weather == "晴天":
    print_with_delay("☀️ 今天天气不错，适合户外活动。")
    print_with_delay("🕶️ 别忘了擦防晒霜和戴墨镜！")
else:
    print_with_delay("☁️ 今天天气一般，但也可以出去走走。")
    print_with_delay("🎒 带上一件外套以防万一！")

# if-elif-else语句
show_title("✅ if-elif-else语句 - 多分支的选择")
print_with_delay("当有多种可能的情况时，我们可以使用if-elif-else语句！")
# 让我们用随机分数来增加趣味性
exam_score = random.randint(50, 100)
print_with_delay(f"你在考试中得了 {exam_score} 分")

if exam_score >= 90:
    print_with_delay("🏆 优秀！太棒了！")
    print_with_delay("🎊 你真是个学霸！")
elif exam_score >= 80:
    print_with_delay("👍 良好！继续保持！")
    print_with_delay("📚 再加把劲就能拿优秀了！")
elif exam_score >= 60:
    print_with_delay("✅ 及格！勉强过关。")
    print_with_delay("💪 下次要更加努力哦！")
else:
    print_with_delay("❌ 不及格，需要努力！")
    print_with_delay("📝 不要灰心，重新复习一定能进步！")

# 嵌套的if语句
show_title("✅ 嵌套的if语句 - 层层递进的判断")
print_with_delay("有时候，我们需要在一个判断的结果里，再做另一个判断！")
age = random.randint(16, 25)  # 随机年龄在16-25之间
has_id = random.choice([True, False])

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

# 复合条件判断
show_title("✅ 复合条件判断 - 使用逻辑运算符")
print_with_delay("我们可以使用逻辑运算符来组合多个条件！")
print_with_delay("常用的逻辑运算符有：and(与)、or(或)、not(非)")

# 使用and（逻辑与）连接两个条件
age = 25
has_job = True
print_with_delay(f"\n👤 年龄：{age} 岁 | 💼 有工作：{has_job}")
if age >= 18 and has_job:
    print_with_delay("✅ 你是成年人并且有工作。")
    print_with_delay("💰 经济独立的感觉真好！")

# 使用or（逻辑或）连接两个条件
weekend = False
holiday = True
print_with_delay(f"\n📅 周末：{weekend} | 🎉 假期：{holiday}")
if weekend or holiday:
    print_with_delay("✅ 今天是休息日。")
    print_with_delay("⏰ 可以睡个懒觉啦！")

# 使用not（逻辑非）取反条件
is_sunny = False
print_with_delay(f"\n☀️ 晴天：{is_sunny}")
if not is_sunny:
    print_with_delay("✅ 今天不是晴天。")
    print_with_delay("🌂 出门记得带伞哦！")

# 第二部分：循环语句 - 程序的重复能力
show_title("🔄 第二部分：循环语句 - 程序的重复能力")
print_with_delay("循环语句让程序能够重复执行某些任务，节省我们的时间和代码！")

# for循环遍历列表
show_title("🔄 for循环遍历列表 - 依次处理每个元素")
print_with_delay(
    "for循环就像一个 conveyor belt(传送带)，依次处理列表中的每个元素！"
)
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

# for循环遍历字符串
show_title("🔄 for循环遍历字符串 - 逐个字符欣赏")
print_with_delay("for循环也可以用来逐个查看字符串中的每个字符！")
word = "Python"

print_with_delay(f"让我们逐个字母来看 '{word}' 这个单词：")
for i, char in enumerate(word):
    print_with_delay(f"  第{i+1}个字母: {char}")

# for循环使用range函数
show_title("🔄 for循环使用range函数 - 生成数字序列")
print_with_delay("range()函数可以生成一个数字序列，非常适合用于循环！")

print_with_delay("让我们来倒计时：")
for i in range(5, 0, -1):
    print_with_delay(f"  🎉 {i}")
print_with_delay("  🎆 开始！")

# 使用range生成指定步长的序列
show_title("🔄 使用range生成指定步长的序列 - 跳着走")
print_with_delay("我们可以通过设置步长，让range()函数生成间隔的数字！")

print_with_delay("0到10之间的偶数：")
for i in range(0, 11, 2):  # 从0开始，到11结束（不包含11），步长为2
    print_with_delay(f"  🔢 {i}")

# while循环示例
show_title("🔄 while循环示例 - 只要条件满足就一直执行")
print_with_delay("while循环会一直执行，直到条件不再满足为止！")
print_with_delay("让我们用while循环来计算1到10的和：")

count = 1
sum_result = 0

while count <= 10:
    sum_result += count
    print_with_delay(f"  现在加到 {count}，总和是 {sum_result}")
    count += 1  # 不要忘记增加计数器，否则会陷入死循环！

print_with_delay(f"\n✨ 1到10的和是：{sum_result}")

# break语句示例
show_title("🚨 break语句示例 - 提前结束循环")
print_with_delay(
    "当我们找到想要的东西或遇到特殊情况时，可以使用break语句提前结束循环！"
)

numbers = [1, 3, 5, 7, 9, 11, 13]
target = 7

print_with_delay(f"在列表 {numbers} 中寻找第一个大于 {target} 的数：")
for number in numbers:
    print_with_delay(f"  检查数字: {number}")
    if number > target:
        print_with_delay(f"  🎯 找到第一个大于{target}的数：{number}")
        print_with_delay(f"  ✋ 使用break语句结束循环")
        break

# continue语句示例
show_title("⏭️ continue语句示例 - 跳过当前循环")
print_with_delay(
    "当我们遇到不想处理的情况时，可以使用continue语句跳过当前循环，直接进入下一轮！"
)

print_with_delay("让我们只打印1到10之间的偶数：")
for i in range(1, 11):
    if i % 2 != 0:
        print_with_delay(f"  ⏭️ 跳过奇数: {i}")
        continue  # 跳过奇数
    print_with_delay(f"  ✅ {i}是偶数")

# 循环中的else子句示例
show_title("🔄 else子句在循环中的使用 - 循环正常结束的奖励")
print_with_delay(
    "你知道吗？循环也可以有else子句！当循环正常结束（没有被break打断）时，就会执行else里的代码！"
)

# 检查是否为质数
num = random.randint(10, 50)  # 随机选一个10到50之间的数
is_prime = True

print_with_delay(f"让我们检查 {num} 是否是质数：")
for i in range(2, num):
    print_with_delay(f"  检查 {i}...")
    if num % i == 0:
        is_prime = False
        print_with_delay(f"  ❌ {num} 能被 {i} 整除，不是质数")
        break
else:
    print_with_delay(f"  ✅ 没有找到能整除 {num} 的数")
    print_with_delay(f"  🏆 {num}是质数！")

if not is_prime:
    print_with_delay(f"  ❌ {num}不是质数。")

# 嵌套循环示例
show_title("🔄 嵌套循环示例 - 循环中的循环")
print_with_delay("循环也可以嵌套，就像俄罗斯套娃一样！")
print_with_delay("让我们用嵌套循环来打印一个简易的乘法表：")

# 打印一个5x5的乘法表
for i in range(1, 6):
    row = ""
    for j in range(1, i + 1):
        row += f"{j} × {i} = {i * j}\t"
    print_with_delay(row)

# 列表推导式（高级用法，结合了循环和条件判断）
show_title("✨ 列表推导式示例 - Python的优雅语法糖")
print_with_delay(
    "列表推导式是Python中非常优雅和高效的语法，可以在一行代码中创建和转换列表！"
)
print_with_delay("它结合了循环和条件判断，让代码更加简洁！")

# 创建一个包含1-10的平方的列表
squares = [i**2 for i in range(1, 11)]
print_with_delay(f"1-10的平方: {squares}")

# 创建一个包含1-10中偶数的列表
exam_scores = [65, 82, 91, 45, 73, 88, 52, 97]
passed_scores = [score for score in exam_scores if score >= 60]
print_with_delay(f"考试成绩: {exam_scores}")
print_with_delay(f"及格的分数: {passed_scores}")

# 实际应用示例：互动猜数字游戏
show_title("🎮 实际应用示例：互动猜数字游戏")
print_with_delay("现在，让我们用所学的知识来创建一个有趣的猜数字游戏吧！")
print_with_delay(
    "游戏规则：我会随机生成一个1到10之间的整数，你有3次机会来猜它！"
)

# 这里我们模拟一个简化版的游戏
# 实际运行时，可以取消注释下面的代码进行真正的互动
print_with_delay("\n让我们来演示一下游戏的玩法：")

target_number = random.randint(1, 10)
guess_count = 0
max_guesses = 3

simulated_guesses = [
    random.randint(1, 10) for _ in range(3)
]  # 生成3个随机猜测值

for guess in simulated_guesses:
    guess_count += 1
    print_with_delay(f"\n第{guess_count}次猜测：")
    print_with_delay(f"  🤔 你猜的是：{guess}")

    if guess == target_number:
        print_with_delay(f"  🎉 恭喜你猜对了！目标数字就是{target_number}。")
        print_with_delay(f"  🏆 你一共猜了{guess_count}次。")
        break
    elif guess < target_number:
        print_with_delay(f"  ↗️ 猜小了，请再试一次。")
    else:
        print_with_delay(f"  ↘️ 猜大了，请再试一次。")

    if guess_count == max_guesses:
        print_with_delay(f"\n❌ 很遗憾，你已经用完了所有{max_guesses}次机会！")
        print_with_delay(f"  🔍 正确的数字是：{target_number}")

print("\n\n" + "*" * 50)
print("🎉🎉🎉 恭喜你完成了Python流程控制大冒险！ 🎉🎉🎉")
print("*" * 50)
print("\n你已经学会了：")
print("✅ 条件判断语句（if, if-else, if-elif-else）")
print("✅ 逻辑运算符（and, or, not）")
print("✅ 循环语句（for循环, while循环）")
print("✅ 循环控制（break, continue）")
print("✅ 列表推导式")
print("✅ 如何将这些知识应用到实际项目中")
print("\n现在，你可以用这些知识来编写更加复杂和有趣的程序了！")
print("继续加油，未来的Python编程大师！ 🚀")

# 互动挑战：让用户自己尝试编写一个简单的程序
print("\n💡 互动挑战：")
print("  尝试编写一个程序，让用户输入一个数字，")
print("  然后判断这个数字是正数、负数还是零，")
print("  并显示相应的提示信息！")
print("  你能做到吗？快去试试吧！ 💪")
