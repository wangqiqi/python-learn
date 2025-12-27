"""
🧠 魔法知识考验：Python数据类型小测验

学习目标：
- 检验对Python基本数据类型的理解程度
- 识别常见数据类型的特征和区别
- 巩固数据类型相关的概念和知识
- 为进一步学习Python编程打下坚实基础

学徒注意事项：
- 仔细阅读题目和选项，理解每个问题的考点
- 答题时注意区分相似但不同的数据类型
- 完成测验后，针对错误的题目进行复习
- 可以多次尝试，直到完全掌握相关知识点
"""

# 导入必要的魔法卷轴
import time


# 魔法开场动画
def show_magic_intro():
    """展示神秘的魔法开场动画"""
    magic_sparks = ["✨", "🌟", "💫", "⚡"]
    for spark in magic_sparks * 2:
        print(spark, end=" ", flush=True)
        time.sleep(0.2)
    print()
    time.sleep(0.5)
    print("📜 欢迎来到Python魔法学院的知识考验！")
    print("这个小测验将检验你对Python基本数据类型的掌握程度，")
    print("只有通过考验的学徒，才能继续学习更高级的魔法！\n")
    time.sleep(1)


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


def ask_question(question, options, correct_answer):
    """提出问题并获取用户答案"""
    print_with_delay(question)

    # 显示选项
    for i, option in enumerate(options, 1):
        print_with_delay(f"{i}. {option}")

    # 获取用户输入
    while True:
        try:
            user_answer = int(input("请输入你的答案 (数字): "))
            if 1 <= user_answer <= len(options):
                break
            else:
                print_with_delay("无效的选项，请重新输入！")
        except ValueError:
            print_with_delay("请输入有效的数字！")

    # 检查答案
    is_correct = user_answer == correct_answer
    if is_correct:
        print_with_delay("✨ 恭喜你，答对了！\n")
    else:
        print_with_delay(
            f"❌ 答错了！正确答案是 {correct_answer}. {options[correct_answer-1]}\n"
        )

    return is_correct


# 启动魔法测验
show_magic_intro()

# 开始测验
show_title("🧠 Python数据类型知识小测验")

# 初始化分数
score = 0

# 问题1
question1 = "1. 以下哪个不是Python的基本数据类型？"
options1 = ["整数 (int)", "浮点数 (float)", "数组 (array)", "字符串 (str)"]
correct1 = 3
if ask_question(question1, options1, correct1):
    score += 1

# 问题2
question2 = "2. 以下哪个数据类型是不可变的？"
options2 = ["列表 (list)", "元组 (tuple)", "字典 (dict)", "集合 (set)"]
correct2 = 2
if ask_question(question2, options2, correct2):
    score += 1

# 问题3
question3 = "3. 以下哪个是创建字符串的正确方式？"
options3 = [
    "string = 'Hello'",
    "string = (Hello)",
    "string = [Hello]",
    "string = {Hello}",
]
correct3 = 1
if ask_question(question3, options3, correct3):
    score += 1

# 问题4
question4 = "4. 在Python中，布尔值有几个可能的值？"
options4 = ["1个", "2个", "3个", "4个"]
correct4 = 2
if ask_question(question4, options4, correct4):
    score += 1

# 问题5
question5 = "5. 以下哪种方式可以创建一个空字典？"
options5 = ["{}", "[]", "()", "set()"]
correct5 = 1
if ask_question(question5, options5, correct5):
    score += 1

# 显示成绩
show_title("📊 测验结果")
print_with_delay(f"你的得分是: {score}/5")

# 根据分数给出反馈
if score == 5:
    print_with_delay("🎉 太棒了！你对Python数据类型的掌握非常出色！")
elif score >= 3:
    print_with_delay("👍 不错！你已经基本掌握了Python数据类型的知识。")
else:
    print_with_delay("💪 继续努力！再复习一下Python数据类型的相关知识吧。")

print_with_delay("\n感谢参加这次测验！继续加油，你会成为Python魔法师的！")
