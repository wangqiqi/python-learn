# -*- coding: utf-8 -*-
"""
魔法主题标题：高级生成器方法魔法 - Python生成器的高级应用

学习目标：
- 学习生成器的高级方法：send(), throw(), close()
- 实现与生成器的双向通信
- 探索生成器在协程中的应用
- 理解生成器的异常处理机制

学徒注意事项：
- 注意send()方法的首次调用需要特殊处理
- 理解throw()方法如何向生成器发送异常
- 掌握close()方法的正确使用时机
- 练习构建基于生成器的协程模型
"""
import time
import sys
import random

# 魔法加载动画
def magic_loader(title):
    """魔法加载动画效果"""
    print(f"\n正在加载{title}...")
    for i in range(10):
        time.sleep(0.1)
        sys.stdout.write(f"\r✨ 魔法加载中 {'▓' * i}{'░' * (10 - i)} {i*10}% ")
        sys.stdout.flush()
    print("\n✅ 魔法加载完成！\n")

# 欢迎来到魔法学院数据流动系
print("# 🧙‍♂️ 欢迎来到Python魔法学院数据流动系\n")
print("在这个神奇的魔法系中，我们将学习生成器的高级魔法方法！\n")

# 加载高级生成器方法魔法
magic_loader("高级生成器方法魔法")

print("# ✨ 高级魔法：生成器的特殊方法\n")
print("## 📜 高级生成器方法的魔法原理\n")
print("除了基本的迭代功能外，生成器对象还提供了三个高级方法：")
print("1. `send(value)`: 向生成器发送数据，并继续执行到下一个yield语句")
print("2. `throw(type, value=None, traceback=None)`: 向生成器抛出异常")
print("3. `close()`: 关闭生成器，清理资源\n")

print("## 🧪 魔法实践：使用send()方法\n")

print("### 魔法实践1：双向通信的生成器\n")

# 使用send()方法的生成器示例
def magic_power_adjuster():
    """可以接收外部调整参数的魔法能量生成器"""
    print("魔法能量调节器已启动！")
    power = 10  # 初始魔法能量
    adjustment = yield power  # 生成初始能量并等待调整值
    
    while True:
        if adjustment is not None:
            print(f"✨ 接收调整值: {adjustment}")
            power += adjustment
            if power < 0:
                power = 0
                print("⚠️ 魔法能量已降至最低！")
            elif power > 100:
                power = 100
                print("💥 魔法能量已达到最大值！")
        
        adjustment = yield power  # 生成调整后的能量并等待下一个调整值

# 测试send()方法
print("创建魔法能量调节器：")
magic_adjuster = magic_power_adjuster()

print("\n初始化生成器（调用next()启动）：")
initial_power = next(magic_adjuster)
print(f"初始魔法能量: {initial_power}")

print("\n发送+20的调整值：")
new_power = magic_adjuster.send(20)
print(f"调整后的魔法能量: {new_power}")

print("\n发送+30的调整值：")
new_power = magic_adjuster.send(30)
print(f"调整后的魔法能量: {new_power}")

print("\n发送-15的调整值：")
new_power = magic_adjuster.send(-15)
print(f"调整后的魔法能量: {new_power}")

print("\n发送+50的调整值（超过最大值）：")
new_power = magic_adjuster.send(50)
print(f"调整后的魔法能量: {new_power}")

print("\n发送-120的调整值（低于最小值）：")
new_power = magic_adjuster.send(-120)
print(f"调整后的魔法能量: {new_power}")
print()

print("### 魔法实践2：交互式魔法咒语生成器\n")

# 交互式魔法咒语生成器
def interactive_spell_creator():
    """可以根据外部输入调整咒语强度的生成器"""
    print("交互式魔法咒语生成器已启动！")
    base_spell = "火焰球"
    intensity = 1  # 初始强度
    
    # 生成第一个咒语
    spell = f"{base_spell} - 强度等级 {intensity}"
    feedback = yield spell
    
    while True:
        if feedback is not None:
            if feedback == "增强":
                intensity += 1
                print(f"✨ 咒语强度提升至 {intensity} 级！")
            elif feedback == "减弱" and intensity > 1:
                intensity -= 1
                print(f"✨ 咒语强度降低至 {intensity} 级！")
            elif feedback == "改变咒语":
                base_spell = "冰冻术"
                print(f"✨ 咒语已更改为: {base_spell}！")
            else:
                print(f"❓ 未知指令: {feedback}")
        
        # 生成新的咒语
        spell = f"{base_spell} - 强度等级 {intensity}"
        feedback = yield spell

# 测试交互式魔法咒语生成器
print("创建交互式魔法咒语生成器：")
spell_gen = interactive_spell_creator()

print("\n初始化生成器：")
first_spell = next(spell_gen)
print(f"生成的第一个咒语: {first_spell}")

print("\n发送'增强'指令：")
second_spell = spell_gen.send("增强")
print(f"生成的新咒语: {second_spell}")

print("\n发送'增强'指令：")
third_spell = spell_gen.send("增强")
print(f"生成的新咒语: {third_spell}")

print("\n发送'减弱'指令：")
fourth_spell = spell_gen.send("减弱")
print(f"生成的新咒语: {fourth_spell}")

print("\n发送'改变咒语'指令：")
fifth_spell = spell_gen.send("改变咒语")
print(f"生成的新咒语: {fifth_spell}")

print("\n发送'增强'指令：")
sixth_spell = spell_gen.send("增强")
print(f"生成的新咒语: {sixth_spell}")
print()

print("## 🧪 魔法实战：使用throw()和close()方法\n")

print("### 魔法实践3：异常处理与资源清理\n")

# 包含异常处理的生成器
def resource_managed_generator():
    """展示异常处理和资源清理的生成器"""
    print("📦 生成器资源已分配")
    try:
        for i in range(5):
            print(f"✨ 生成值: {i}")
            yield i
    except Exception as e:
        print(f"⚠️ 生成器捕获到异常: {e}")
        # 可以在这里进行异常处理或资源清理
    finally:
        print("🧹 生成器资源已清理")

# 测试throw()和close()方法
print("创建资源管理生成器：")
resource_gen = resource_managed_generator()

print("\n正常迭代：")
print(next(resource_gen))
print(next(resource_gen))

print("\n向生成器抛出异常：")
try:
    resource_gen.throw(ValueError, "魔法值无效")
except StopIteration:
    print("生成器已终止")
print()

print("测试close()方法：")
resource_gen2 = resource_managed_generator()
print(next(resource_gen2))
print("手动关闭生成器：")
resource_gen2.close()
print()

print("## 🧪 魔法挑战：高级魔法应用\n")

print("### 魔法实践4：魔法数据管道\n")

# 模拟魔法数据处理管道
def data_source():
    """数据源头生成器"""
    print("📥 数据源开始发送魔法数据...")
    for i in range(1, 6):
        data = random.randint(1, 100)
        print(f"📤 发送数据: {data}")
        processing_feedback = yield data
        if processing_feedback:
            print(f"📝 收到处理反馈: {processing_feedback}")
    print("📥 数据源已结束")


def data_processor(source_gen):
    """数据处理器生成器"""
    print("🔄 数据处理器已启动")
    try:
        while True:
            # 从数据源获取数据
            data = next(source_gen)
            # 处理数据
            processed_data = data * 2
            print(f"🔧 处理数据: {data} -> {processed_data}")
            # 将处理结果发送给下一个环节，并接收反馈
            feedback = yield processed_data
            # 将反馈传递给数据源
            if feedback:
                source_gen.send(feedback)
    except StopIteration:
        print("🔄 数据处理器已停止")
        raise

# 测试魔法数据管道
print("创建魔法数据管道：")
source = data_source()
processor = data_processor(source)

print("\n启动数据管道并获取处理结果：")
for _ in range(3):
    result = next(processor)
    print(f"✅ 最终结果: {result}")
    # 发送反馈给处理器
    if _ == 1:
        processor.send(f"结果满意，继续保持！")

print("\n关闭数据管道：")
processor.close()
print()

# 高级生成器方法的应用场景
print("## 💼 魔法师的实用技巧：高级生成器方法的应用场景\n")
print("高级生成器方法在以下场景特别有用：")
print("- **交互式应用**：需要与生成器进行双向通信的场景")
print("- **资源管理**：确保资源在生成器结束时被正确释放")
print("- **数据流处理**：构建复杂的数据处理管道")
print("- **状态控制**：动态调整生成器的行为\n")

# 魔法实践：协程的简单实现
print("### 魔法实践5：简单的协程实现\n")

# 使用生成器实现简单的协程
print("使用生成器实现简单的协程通信：")

def coroutine_a(coroutine_b):
    """协程A"""
    print("👨‍💻 协程A已启动")
    message = "你好，协程B！"
    print(f"👨‍💻 协程A发送: {message}")
    response = coroutine_b.send(message)
    print(f"👨‍💻 协程A收到: {response}")
    
    message = "我们来交换魔法知识吧！"
    print(f"👨‍💻 协程A发送: {message}")
    response = coroutine_b.send(message)
    print(f"👨‍💻 协程A收到: {response}")
    
    coroutine_b.close()


def coroutine_b():
    """协程B"""
    print("👩‍💻 协程B已启动")
    # 启动协程
    message = yield
    while True:
        if message == "你好，协程B！":
            response = "你好，协程A！很高兴认识你！"
        elif message == "我们来交换魔法知识吧！":
            response = "好主意！我精通元素魔法！"
        else:
            response = "抱歉，我不太明白你的意思。"
        
        message = yield response

# 测试协程通信
print("创建协程B：")
b = coroutine_b()
# 启动协程B
next(b)

print("\n启动协程A并开始通信：")
coroutine_a(b)
print()

# 魔法师的总结
print("# 📝 魔法师的学习笔记\n")
print("1. **send()方法**：向生成器发送数据，返回下一个yield语句产生的值")
print("2. **throw()方法**：向生成器抛出异常，可以在生成器内部捕获和处理")
print("3. **close()方法**：关闭生成器，触发finally块执行资源清理")
print("4. **双向通信**：使用send()方法可以实现与生成器的双向通信")
print("5. **协程基础**：生成器的高级方法是Python中协程实现的基础\n")

# 关闭魔法学院数据流动系
print("# 正在关闭魔法学院数据流动系...")
def magic_ender():
    for i in range(10):
        time.sleep(0.1)
        sys.stdout.write(f"\r✨ 魔法卸载中 {'▓' * i}{'░' * (10 - i)} {i*10}% ")
        sys.stdout.flush()
    print("\n✅ 魔法学院数据流动系已关闭！")

magic_ender()