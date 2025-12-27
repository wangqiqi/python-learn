# -*- coding: utf-8 -*-
"""🧙‍♂️ 魔法师的挑战任务解答：上下文管理器实战技巧

学习目标：
- 掌握三种不同类型的上下文管理器实现方法
- 理解如何使用上下文管理器处理异常、管理资源和改变环境
- 能够设计并实现自己的上下文管理器来解决实际问题

学徒注意事项：
- 重点关注每个上下文管理器的适用场景
- 练习时尝试修改参数，观察不同效果
- 可尝试组合使用多个上下文管理器
"""

import os
import time
from contextlib import contextmanager

# 魔法开场动画
def show_magic_intro():
    """展示魔法学院开场动画"""
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    print("    🧙‍♂️ 欢迎来到Python魔法学院 🧙‍♀️")
    print("      上下文管理器挑战任务解答")
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    time.sleep(1)  # 短暂停顿增加仪式感

# 清屏魔法
def clear_screen():
    """清除屏幕的魔法函数"""
    os.system('cls' if os.name == 'nt' else 'clear')

# 执行魔法开场
show_magic_intro()

# ======================== 魔法师的挑战任务解答 ========================
print("\n🧙‍♂️ 魔法师的挑战任务解答\n")

# 挑战1：沉默术（初级）解答
class SilentSpirit:
    """沉默精灵：消除所有异常的魔法守卫
    
    魔法功能：
    - 在魔法执行过程中，自动捕获并消除所有异常
    - 让魔法师的咒语执行过程更加安全
    
    使用示例：
    ```python
    with SilentSpirit():
        # 这里执行的任何可能引发异常的魔法都会被消除
        result = 1 / 0
    ```
    """
    def __enter__(self):
        # 准备沉默魔法
        print('🤫 沉默精灵：已准备好沉默魔法...')
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        # 施展沉默魔法，消除所有异常
        print(f'🤫 沉默精灵：已消除一个{exc_type.__name__}魔法事故')
        return True  # 返回True表示消除异常

# 测试沉默精灵
print("\n🧪 挑战1: 沉默精灵")
print('🧙‍♂️ 魔法师：准备施展危险咒语...')
with SilentSpirit():
    result = 1 / 0  # 这里会引发除零魔法事故，但会被沉默精灵消除
    print('这行咒语不会生效')

print('🧙‍♂️ 魔法师：感谢沉默精灵的保护！')

# 挑战2：空间转换术（中级）解答
@contextmanager
def SpaceTransformer(target_location):
    """空间转换精灵：改变工作目录的魔法咒语
    
    魔法功能：
    - 将魔法师传送到指定的目录位置
    - 在魔法结束时自动返回原位置
    
    参数说明：
    - target_location: 目标目录位置
    
    使用示例：
    ```python
    with SpaceTransformer('/path/to/directory'):
        # 在目标目录中执行操作
        files = os.listdir('.')
    # 自动回到原目录
    ```
    """
    # 记住当前位置
    original_location = os.getcwd()
    print(f'🌀 空间精灵：准备将你传送到「{target_location}」...')
    
    try:
        # 施展空间转换魔法
        os.chdir(target_location)
        yield  # 将控制权交给魔法师
    finally:
        # 无论发生什么，都要返回原位置
        print(f'🌀 空间精灵：正在将你传送回「{original_location}」...')
        os.chdir(original_location)

# 测试空间转换精灵
print("\n🧪 挑战2: 空间转换精灵")
print(f'🏠 当前位置: {os.getcwd()}')
try:
    # 选择一个肯定存在的目录
    test_directory = 'C:/' if os.name == 'nt' else '/'
    with SpaceTransformer(test_directory):
        print(f'🗺️ 临时位置: {os.getcwd()}')
        # 可以在这里进行一些在目标位置的操作
finally:
    print(f'🏠 回到原位: {os.getcwd()}')

# 挑战3：资源守护师（高级）解答
class ResourceGuardian:
    """资源守护师：管理和保护魔法资源的守护者
    
    魔法功能：
    - 跟踪和管理魔法师创建的所有资源
    - 提供资源统计和监控功能
    
    使用方法：
    - 创建资源守护师实例
    - 在魔法圈中添加资源
    - 资源守护师会自动记录所有资源
    
    使用示例：
    ```python
    with ResourceGuardian() as guardian:
        resource = MagicObject()
        guardian.add_resource(resource)
    ```
    """
    def __init__(self):
        self.resources = []
        self.count = 0
        print('🛡️ 资源守护师：我将保护你的所有资源！')
    
    def __enter__(self):
        return self  # 将守护师交给魔法师使用
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f'🛡️ 资源守护师：魔法圈结束，总共创造了 {self.count} 个资源')
        return False  # 不消除异常
    
    def add_resource(self, resource):
        """添加一个资源到守护者的管理列表中
        
        参数说明：
        - resource: 要管理的资源对象
        """
        self.resources.append(resource)
        self.count += 1
        print(f'✨ 资源守护师：已登记第{self.count}个资源')

# 测试资源守护师
print("\n🧪 挑战3: 资源守护师")
class MagicResource:
    def __init__(self, name):
        self.name = name
        print(f'💎 创造资源：{name}')

with ResourceGuardian() as guardian:
    r1 = MagicResource('火焰符文')
    guardian.add_resource(r1)
    
    r2 = MagicResource('冰霜结晶')
    guardian.add_resource(r2)
    
    r3 = MagicResource('闪电精华')
    guardian.add_resource(r3)
    
    print(f'📊 当前资源数量: {guardian.count}')

# 运行指南
print("\n📝 运行指南：")
print("1. 这个示例提供了三个挑战任务的解答")
print("2. 沉默精灵展示了如何创建一个能捕获并抑制异常的上下文管理器")
print("3. 空间转换精灵展示了如何在代码块执行前后切换工作目录")
print("4. 资源守护师展示了如何创建一个更复杂的上下文管理器，管理多个资源")
print("5. 尝试自己实现这些挑战，然后与解答对比！")

# 互动小问题
def test_your_knowledge():
    """测试你的上下文管理器知识"""
    print("\n🧪 知识小测试：上下文管理器挑战")
    print("你准备好了吗？让我们测试一下你的魔法知识！")
    
    # 简单的小测试问题
    questions = [
        {
            "question": "1. 沉默精灵的主要功能是什么？",
            "options": [
                "A. 记录异常",
                "B. 消除异常",
                "C. 增强异常"
            ],
            "answer": "B"
        },
        {
            "question": "2. 空间转换精灵使用了哪种上下文管理器实现方式？",
            "options": [
                "A. 类实现",
                "B. 装饰器实现",
                "C. 函数实现"
            ],
            "answer": "B"
        },
        {
            "question": "3. 资源守护师的__exit__方法返回False意味着什么？",
            "options": [
                "A. 不消除异常",
                "B. 消除异常",
                "C. 抛出新异常"
            ],
            "answer": "A"
        }
    ]
    
    score = 0
    
    for q in questions:
        print(f"\n{q['question']}")
        for opt in q['options']:
            print(opt)
        
        # 获取用户输入
        user_answer = input("请输入你的答案 (A/B/C): ").strip().upper()
        
        # 检查答案
        if user_answer == q['answer']:
            print("✅ 正确！你真是一位聪明的魔法师！")
            score += 1
        else:
            print(f"❌ 答错了，正确答案是 {q['answer']}")
    
    # 显示得分
    print(f"\n🏆 你的得分：{score}/{len(questions)}")
    
    if score == len(questions):
        print("🎉 完美！你已经完全掌握了上下文管理器的魔法！")
    elif score >= len(questions) // 2:
        print("💪 不错！继续练习，你会成为伟大的魔法师！")
    else:
        print("📚 继续学习，魔法知识需要不断积累！")

# 如果直接运行此文件，则显示互动测试
if __name__ == "__main__":
    # 调用互动测试函数
    test_your_knowledge()
    
    # 询问用户是否要清屏
    input("\n按Enter键继续...")
    clear_screen()
    print("🧙‍♂️ 谢谢你参加上下文管理器的魔法学习！")
    print("✨ 期待在下次的魔法课程中见到你！✨")