"""魔法师的入门宝典：Python基础综合魔法

学习目标：
- 综合运用Python基础魔法知识
- 理解程序的基本结构和执行流程
- 感受Python编程的乐趣和创造力

学徒注意事项：
- 仔细观察每个魔法咒语的效果
- 尝试修改代码中的内容，体验不同的魔法效果
- 思考如何将这些基础魔法组合成更强大的魔法
"""
import time  # 导入time模块，用于添加炫酷的魔法效果

# 魔法开场动画
def show_magic_intro():
    """展示一段炫酷的魔法学院开场动画"""
    print("\n正在启动魔法学院系统...")
    for i in range(3):
        print("🔮 魔法能量加载中" + "." * (i+1), end="\r")
        time.sleep(0.5)
    print("\n✨ 欢迎来到Python魔法学院！✨\n")

show_magic_intro()

# 第一部分：基础输出魔法 📢
print("# 第一部分：基础输出魔法 📢")
print("🌟 Hello, Python Magic World! 🌟")  # 魔法师的入门仪式
print("=" * 50)  # 魔法分隔线

# ⏳ 魔法准备中...
for i in range(3):
    print("🧙‍♂️ 魔法师正在准备下一个魔法" + "." * (i+1))
    time.sleep(0.5)

# 第二部分：个性化问候魔法 🎭
print("\n# 第二部分：个性化问候魔法 🎭")
magician_name = "魔法学徒"
print(f"👋 你好, {magician_name}！欢迎加入Python的魔法世界！")

# 第三部分：魔法卷轴制作 📜
print("\n# 第三部分：魔法卷轴制作 📜")
magic_scroll = """🎨 Python是一门充满创造力的魔法语言
🚀 它可以帮助你实现各种奇思妙想和魔法创意
🧩 从简单的魔法咒语到复杂的魔法应用，无所不能
💡 让我们一起开启这段精彩的魔法编程旅程吧！"""
print("\n" + magic_scroll)

# 第四部分：数学魔法运算 🧮
print("\n# 第四部分：数学魔法运算 🧮")
print(f"🔢 数学魔法：1 + 1 = {1 + 1}")  # 基础加法魔法
print(f"🔢 数学魔法：10 * 10 = {10 * 10}")  # 进阶乘法魔法

# 第五部分：魔法函数创建 🎉
print("\n# 第五部分：魔法函数创建 🎉")

def welcome_to_magic_academy():
    """这个魔法会给你一个热烈的Python魔法学院欢迎仪式！
    
    魔法效果：
    - 展示华丽的魔法欢迎界面
    - 给予魔法学徒鼓励和信心
    - 激发学习Python魔法的热情
    
    施法步骤：
    只需调用welcome_to_magic_academy()魔法咒语即可
    """
    print("\n" + "✨" * 30)
    print("🎉 恭喜你成功运行了第一个Python魔法程序！ 🎉")
    print("🚀 你的Python魔法学习之旅已经正式启航！ 🚀")
    print("💪 每一行代码都是进步的阶梯，继续加油魔法师！ 💪")
    print("🧠 魔法编程的乐趣在于创造和解决问题，享受这个过程吧！ 🧠")
    print("👨‍🏫 你已经迈出了成为Python魔法师的第一步，非常棒！ 👩‍🏫")
    print("✨" * 30)

# 🚀 施展最终欢迎魔法，开始精彩的魔法编程之旅！
welcome_to_magic_academy()

# 魔法结束语
print("\n🧙‍♂️ 记住：每一位伟大的魔法师都是从最简单的咒语开始学习的！")
print("📚 继续学习，你将掌握更强大的Python魔法！")
print("💫 我们的魔法学院之旅，才刚刚开始...")

# 💬 尝试一下互动吧！让程序记住你的名字
try:
    # ⏳ 添加一点期待感...
    print("\n🙋 等一下，我还不知道你叫什么名字呢？")
    time.sleep(1)
    
    # 🎤 询问用户的名字
    user_name = input("请输入你的名字: ")
    
    # 🎨 为不同的名字创建个性化的欢迎信息
    if user_name:
        # 🎭 添加一些有趣的个性化反应
        special_names = {
            "小明": "哇！小明是一个很常见但很亲切的名字呢！",
            "小红": "小红你好！很高兴认识你！",
            "张三": "你好，张三同学！欢迎学习Python！",
            "李四": "李四你好！Python编程很有趣，对吧？"
        }
        
        print(f"\n👋 你好, {user_name}！很高兴认识你！")
        if user_name in special_names:
            print(f"💬 {special_names[user_name]}")
        
        print(f"🎯 {user_name}，让我们一起在Python的世界里探索吧！")
        
        # 🎆 添加一个炫酷的名字动画效果
        print("\n✨ 让我为你制作一个专属的欢迎横幅！ ✨")
        time.sleep(1)
        banner = f"🎊 欢迎 {user_name} 加入Python编程大家庭！ 🎊"
        print("*" * len(banner))
        print(banner)
        print("*" * len(banner))
except EOFError:
    # ⚠️ 在某些无法使用input的环境中，提供一个友好的备选方案
    print("\n😊 看起来我们暂时无法互动，但这没关系！")
    print("💡 当你在本地Python环境中运行这个程序时，就可以和我互动啦！")

# 📝 最后的小贴士
print("\n📚 小贴士：")
print("1. 尝试修改代码中的名字和消息，看看会发生什么！")
print("2. 学习编程最好的方法就是多写代码，多实践！")
print("3. 遇到问题不要害怕，每一个程序员都是从新手走过来的！")

# 🎬 结束动画
print("\n" + "🎬" * 3 + " 程序即将结束 " + "🎬" * 3)
for i in range(5):
    print("🚀", end=" ")
    time.sleep(0.3)

print("\n\n🌈 期待与你在Python的世界里再次相遇！ 🌈")