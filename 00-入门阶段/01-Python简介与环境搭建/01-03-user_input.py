"""魔法师的水晶球：Python用户输入魔法

学习目标：
- 掌握Python中input()魔法咒语的使用
- 理解如何处理用户输入的信息
- 学习基本的异常处理魔法

学徒注意事项：
- 注意input()魔法返回的是字符串类型
- 学习try-except结构捕获异常的方法
- 可尝试扩展互动问答的内容
"""
import time  # 导入time模块，用于添加延迟效果

# 魔法开场动画
def show_magic_intro():
    """展示一段炫酷的魔法学院开场动画"""
    print("\n正在启动魔法学院系统...")
    for i in range(3):
        print("🔮 魔法能量加载中" + "." * (i+1), end="\r")
        time.sleep(0.5)
    print("\n✨ 欢迎来到Python魔法学院！✨\n")

show_magic_intro()

# 💬 魔法师的水晶球 - 尝试与魔法世界互动吧！
try:
    # ⏳ 让水晶球预热一下...
    print("\n🙋 等一下，魔法师，我还不知道你叫什么名字呢？")
    time.sleep(1)
    
    # 🎤 水晶球开始提问
    user_name = input("请输入你的魔法师名字: ")
    
    # 🎨 为魔法师创建个性化的欢迎卷轴
    if user_name:
        print(f"\n👋 你好, {user_name}魔法师！很高兴认识你！")
        print(f"🎯 {user_name}，让我们一起在Python的魔法世界里探索吧！")
except EOFError:
    # ⚠️ 在某些魔法环境中，水晶球可能无法正常工作
    print("\n😊 看起来我们的水晶球暂时无法互动，但这没关系！")
    print("💡 当你在本地魔法环境中运行这个咒语时，就可以和我互动啦！")