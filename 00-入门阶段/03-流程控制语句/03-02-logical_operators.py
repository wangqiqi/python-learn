"""
⚖️ 逻辑魔法镜：Python逻辑运算符详解

学习目标：
- 掌握Python中三大逻辑运算符（and、or、not）的基本用法
- 理解逻辑运算符的短路特性及其应用场景
- 学会组合使用逻辑运算符实现复杂条件判断
- 能够在实际编程中灵活运用逻辑运算解决问题

学徒注意事项：
- 组合多个逻辑运算符时，注意使用括号明确优先级
- 逻辑运算返回的是实际值而非布尔值
- 利用短路特性可以优化代码性能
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
    animate_text("欢迎来到Python魔法学院 - 逻辑魔法镜课堂！", 0.05)
    time.sleep(0.5)
    animate_text("在这里，你将学习如何使用逻辑运算符组合多个条件！", 0.05)
    time.sleep(0.5)
    animate_text("掌握逻辑魔法，让你的程序能够做出更复杂的决策！", 0.05)
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")


# 启动魔法课程
show_magic_intro()

show_title("🔍 什么是逻辑运算符？")
print_with_delay(
    "逻辑运算符用于组合或修改条件语句，让我们可以表达更复杂的逻辑关系！"
)
print_with_delay("Python中有三种基本的逻辑运算符：")
print_with_delay("✅ and (与)：当所有条件都为真时，结果才为真")
print_with_delay("✅ or (或)：当至少有一个条件为真时，结果就为真")
print_with_delay("✅ not (非)：取反条件的结果")

# 逻辑与运算符 (and)
show_title("✅ 逻辑与运算符 (and)")
print_with_delay("只有当所有条件都满足时，才执行相应的代码块！")

# 示例1：判断是否可以进入网吧（年龄和身份证都满足）
age = 20
has_id = True

print_with_delay(f"年龄：{age} 岁 | 携带身份证：{has_id}")
if age >= 18 and has_id:
    print_with_delay("✅ 你是成年人并且携带了身份证。")
    print_with_delay("🎮 可以进入网吧愉快地玩耍了！")
else:
    print_with_delay("❌ 对不起，你不能进入网吧。")
    if age < 18:
        print_with_delay("🔞 你还未成年。")
    if not has_id:
        print_with_delay("🪪 请携带身份证。")

# 示例2：判断是否可以参加高级魔法课程
study_hard = True
has_basic_knowledge = True

print_with_delay(f"努力学习：{study_hard} | 有基础知识：{has_basic_knowledge}")
if study_hard and has_basic_knowledge:
    print_with_delay("✅ 恭喜你！你符合参加高级魔法课程的条件。")
    print_with_delay("🧙‍♂️ 准备好探索更高级的魔法世界吧！")
else:
    print_with_delay("❌ 很遗憾，你还不能参加高级魔法课程。")
    if not study_hard:
        print_with_delay("💪 请更加努力学习。")
    if not has_basic_knowledge:
        print_with_delay("📚 请先掌握基础知识。")

# 逻辑或运算符 (or)
show_title("✅ 逻辑或运算符 (or)")
print_with_delay("只要有一个条件满足，就执行相应的代码块！")

# 示例3：判断是否是休息日
weekend = False
holiday = True

print_with_delay(f"是否周末：{weekend} | 是否假期：{holiday}")
if weekend or holiday:
    print_with_delay("✅ 今天是休息日！")
    print_with_delay("⏰ 可以睡个懒觉，好好放松一下啦！")
else:
    print_with_delay("❌ 今天不是休息日。")
    print_with_delay("💼 该去上班或上学了。")

# 示例4：判断是否有资格获得奖励
won_competition = False
got_high_score = True

print_with_delay(f"赢得比赛：{won_competition} | 成绩优秀：{got_high_score}")
if won_competition or got_high_score:
    print_with_delay("🎉 恭喜你获得了奖励！")
    print_with_delay("🏆 你的努力得到了认可。")
else:
    print_with_delay("❌ 很遗憾，你没有获得奖励。")
    print_with_delay("💪 继续努力，下次一定可以！")

# 逻辑非运算符 (not)
show_title("✅ 逻辑非运算符 (not)")
print_with_delay("逻辑非运算符用于反转条件的结果！")

# 示例5：判断是否需要带伞
is_rainy = False

print_with_delay(f"是否下雨：{is_rainy}")
if not is_rainy:
    print_with_delay("☀️ 今天不会下雨。")
    print_with_delay("👕 不需要带伞，可以穿漂亮的衣服出门！")
else:
    print_with_delay("🌧️ 今天会下雨。")
    print_with_delay("☂️ 请记得带伞出门！")

# 示例6：判断是否完成所有任务
has_finished_all_tasks = False

print_with_delay(f"是否完成所有任务：{has_finished_all_tasks}")
if not has_finished_all_tasks:
    print_with_delay("📋 你还有任务没有完成。")
    print_with_delay("⏱️ 请抓紧时间完成剩余的任务！")
else:
    print_with_delay("✅ 恭喜你完成了所有任务！")
    print_with_delay("🎉 可以好好休息一下了！")

# 逻辑运算符的组合使用
show_title("🔄 逻辑运算符的组合使用")
print_with_delay("我们可以组合使用多种逻辑运算符，实现更复杂的条件判断！")

# 示例7：判断是否可以借阅特定书籍
is_member = True
age = 16
has_fine = False

print_with_delay(
    f"是否会员：{is_member} | 年龄：{age} 岁 | 有罚款：{has_fine}"
)
if is_member and (age >= 15) and not has_fine:
    print_with_delay("✅ 你可以借阅这本高级魔法书籍！")
    print_with_delay("📚 请按时归还，不要损坏书籍。")
else:
    print_with_delay("❌ 你不能借阅这本高级魔法书籍。")
    if not is_member:
        print_with_delay("👥 请先成为图书馆会员。")
    if age < 15:
        print_with_delay("🔞 你还不够年龄阅读此书。")
    if has_fine:
        print_with_delay("💸 请先缴纳罚款。")

# 示例8：判断是否可以参加魔法冒险
has_magic_skill = True
has_adventure_experience = False
has_protection_amulet = True

print_with_delay(
    f"会魔法：{has_magic_skill} | 有冒险经验：{has_adventure_experience} | 有护符：{has_protection_amulet}"
)
if has_magic_skill and (has_adventure_experience or has_protection_amulet):
    print_with_delay("✅ 你可以参加这次魔法冒险！")
    print_with_delay("🧙‍♂️ 祝你好运，勇敢的魔法师！")
else:
    print_with_delay("❌ 你还不能参加这次魔法冒险。")
    if not has_magic_skill:
        print_with_delay("✨ 请先学习基本的魔法技能。")
    if not has_adventure_experience and not has_protection_amulet:
        print_with_delay("🛡️ 请积累冒险经验或获取保护护符。")

# 短路逻辑
show_title("💡 逻辑运算符的短路特性")
print_with_delay("Python中的逻辑运算符具有短路特性，这意味着：")
print_with_delay("✅ 对于and：如果第一个条件为False，就不会检查第二个条件")
print_with_delay("✅ 对于or：如果第一个条件为True，就不会检查第二个条件")


# 示例9：演示短路逻辑
def is_expensive():
    print_with_delay("💰 正在检查价格...")
    return True


def is_beautiful():
    print_with_delay("🌸 正在检查外观...")
    return False


print_with_delay("\n演示and的短路特性：")
if False and is_expensive():
    print_with_delay("这个物品既便宜又昂贵？不可能！")
else:
    print_with_delay("由于第一个条件为False，and后面的函数没有被调用。")

print_with_delay("\n演示or的短路特性：")
if True or is_beautiful():
    print_with_delay("条件满足！")
    print_with_delay("由于第一个条件为True，or后面的函数没有被调用。")

# 总结
show_title("📝 逻辑运算符总结")
print_with_delay("通过本示例，你已经学会了：")
print_with_delay("✅ and运算符：当所有条件都为真时结果才为真")
print_with_delay("✅ or运算符：当至少有一个条件为真时结果就为真")
print_with_delay("✅ not运算符：取反条件的结果")
print_with_delay("✅ 如何组合使用逻辑运算符")
print_with_delay("✅ 逻辑运算符的短路特性")

print_with_delay("\n现在，你已经掌握了使用逻辑运算符组合多个条件的能力！")
print_with_delay("下一课，我们将学习如何使用for循环让代码重复执行！ 🚀")
