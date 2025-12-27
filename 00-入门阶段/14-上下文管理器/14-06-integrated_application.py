# -*- coding: utf-8 -*-
"""🧙‍♂️ 魔法实践：上下文管理器综合应用

学习目标：
- 掌握多种上下文管理器的组合使用方法
- 理解如何设计和实现复杂的上下文管理系统
- 能够应用上下文管理器解决实际开发中的资源管理问题

学徒注意事项：
- 重点关注不同上下文管理器的协同工作方式
- 练习时尝试创建自己的上下文管理器组合
- 思考在实际项目中如何应用这些技术
"""

import time
import os
from contextlib import contextmanager

# 魔法开场动画
def show_magic_intro():
    """展示魔法学院开场动画"""
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    print("    🧙‍♂️ 欢迎来到Python魔法学院 🧙‍♀️")
    print("      上下文管理器综合应用实践")
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    time.sleep(1)  # 短暂停顿增加仪式感

# 清屏魔法
def clear_screen():
    """清除屏幕的魔法函数"""
    os.system('cls' if os.name == 'nt' else 'clear')

# 执行魔法开场
show_magic_intro()

# ======================== 魔法实践：综合应用 ========================
print("\n🧙‍♂️ 魔法实践：上下文管理器综合应用\n")

# 定义所需的上下文管理器
@contextmanager
def quick_timer(task_name):
    """迷你计时精灵：精确测量魔法执行时间
    
    魔法功能：
    - 记录魔法任务开始和结束的时间
    - 计算魔法施法总耗时
    - 在魔法出错时记录错误信息
    
    参数说明：
    - task_name: 魔法任务名称
    """
    print(f'⏱️ 迷你计时精灵：开始为「{task_name}」计时...')
    start_time = time.time()
    
    try:
        yield  # 将控制权交给魔法师
    except Exception as e:
        print(f'⚠️ 魔法事故：{type(e).__name__}: {e}')
        raise  # 重新引发魔法事故
    finally:
        end_time = time.time()
        print(f'⏱️ 迷你计时精灵：「{task_name}」施法完成，耗时: {end_time - start_time:.6f} 秒')

@contextmanager
def treasure_guard():
    """宝库守卫：保护珍贵魔法资源的安全卫士
    
    魔法功能：
    - 在需要时开启魔法宝库
    - 确保无论如何都会关闭宝库，防止资源泄露
    - 提供安全的资源访问环境
    """
    print('🔒 宝库守卫：正在开启魔法宝库...')
    try:
        yield
    finally:
        print('🔒 宝库守卫：已关闭魔法宝库，确保安全！')

# 环境变量魔法师
def change_magic_environment(var_name, var_value):
    """环境法师：临时改变魔法环境参数
    
    魔法功能：
    - 临时设置环境变量为指定值
    - 在魔法结束后自动恢复原有值
    - 如果是新创建的变量，则自动删除
    
    参数说明：
    - var_name: 环境变量名称
    - var_value: 临时设置的环境变量值
    
    使用示例：
    ```python
    with change_magic_environment('MAGIC_POWER', 'MAX'):
        # 在增强的魔法环境中执行操作
        cast_strong_spell()
    # 自动恢复环境
    ```
    """
    @contextmanager
    def magic_environment():
        original_value = os.environ.get(var_name)
        os.environ[var_name] = var_value
        print(f'🌍 环境法师：已将{var_name}设置为{var_value}')
        try:
            yield
        finally:
            if original_value is None:
                del os.environ[var_name]
                print(f'🌍 环境法师：已删除临时环境变量{var_name}')
            else:
                os.environ[var_name] = original_value
                print(f'🌍 环境法师：已恢复{var_name}为{original_value}')
    return magic_environment()

# 魔法仪式类
class MagicRitual:
    """魔法仪式：结构化的高级魔法执行流程
    
    魔法功能：
    - 提供按步骤执行的魔法仪式框架
    - 自动处理仪式开始和结束的标准化流程
    - 能够检测和报告仪式中的魔法事故
    
    参数说明：
    - ritual_name: 魔法仪式的名称
    
    主要方法：
    - next_step(): 执行仪式的下一步骤
    
    使用示例：
    ```python
    with MagicRitual('元素融合') as ritual:
        ritual.next_step()
        # 执行具体的魔法操作
    ```
    """
    def __init__(self, ritual_name):
        self.ritual_name = ritual_name
        self.step = 0
        
    def __enter__(self):
        print(f'🌟 开始「{self.ritual_name}」高级魔法仪式...')
        self.step = 1
        print(f'✨ 步骤{self.step}: 净化魔法空间')
        self.step += 1
        return self
    
    def next_step(self):
        """执行仪式的下一步骤"""
        print(f'✨ 步骤{self.step}: 准备魔法材料')
        self.step += 1
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f'✨ 步骤{self.step}: 清理魔法残余能量')
        if exc_type:
            print(f'❌ 魔法仪式失败: {exc_type.__name__}: {exc_val}')
            print(f'🔮 正在进行魔法修复...')
        else:
            print(f'✅ 「{self.ritual_name}」魔法仪式成功完成！')
        return False

# 清理测试文件
def cleanup_magic_trails():
    """清理魔法痕迹：移除测试过程中产生的文件"""
    print("\n🧹 正在清理魔法痕迹...")
    test_files = ['咒语大全.txt', '魔法生物图鉴.txt', '元素魔法入门.txt']
    for file in test_files:
        try:
            os.remove(file)
            print(f'✅ 已移除测试文件: {file}')
        except:
            pass

# 结合多种上下文管理器进行复杂的魔法操作
print("\n🧪 综合实践: 高级魔法仪式")
with MagicRitual('元素融合') as ritual:
    # 使用计时器来监控仪式耗时
    with quick_timer('元素融合仪式'):
        # 改变魔法环境，增强魔力
        with change_magic_environment('RITUAL_POWER', 'MAX'):
            # 开始仪式流程
            ritual.next_step()
            time.sleep(0.3)
            
            # 使用宝库守卫获取珍贵材料
            with treasure_guard():
                print('💎 获取稀有魔法水晶...')
                time.sleep(0.2)
                
            # 模拟可能的失败
            # if random.random() > 0.7:  # 30%的概率失败
            #     raise Exception("元素排斥！")
                
            print('✨ 正在融合四大元素...')
            time.sleep(0.3)
            print('🔥💧💨🌍 元素融合完成，创造出新的魔法元素！')

if __name__ == "__main__":
    try:
        # 运行综合应用示例
        pass  # 所有代码已经在上面定义并执行
    finally:
        cleanup_magic_trails()

# 运行指南
print("\n📝 运行指南：")
print("1. 这个示例展示了如何结合多种上下文管理器进行复杂操作")
print("2. 魔法仪式类提供了结构化的操作流程")
print("3. 示例中组合使用了计时器、环境变量管理器和宝库守卫")
print("4. 尝试创建你自己的上下文管理器组合，处理更复杂的任务！")

# 互动小问题
def test_your_knowledge():
    """测试你对上下文管理器综合应用的理解"""
    print("\n🧪 知识小测试：上下文管理器综合应用")
    print("准备好展示你的魔法知识了吗？")
    
    # 小测试问题
    questions = [
        {
            "question": "1. 在综合示例中，我们组合使用了多少种上下文管理器？",
            "options": [
                "A. 2种",
                "B. 3种",
                "C. 4种"
            ],
            "answer": "C"
        },
        {
            "question": "2. 魔法仪式类的next_step()方法有什么作用？",
            "options": [
                "A. 执行仪式的下一步骤",
                "B. 跳过当前步骤",
                "C. 终止整个仪式"
            ],
            "answer": "A"
        },
        {
            "question": "3. 上下文管理器的嵌套组合有什么优势？",
            "options": [
                "A. 使代码更复杂",
                "B. 可以同时管理多种资源",
                "C. 增加程序运行时间"
            ],
            "answer": "B"
        },
        {
            "question": "4. 环境法师上下文管理器的主要功能是什么？",
            "options": [
                "A. 创建新的环境变量",
                "B. 临时修改环境变量并自动恢复",
                "C. 删除不需要的环境变量"
            ],
            "answer": "B"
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
            print("✅ 正确！你对魔法的理解越来越深入了！")
            score += 1
        else:
            print(f"❌ 答错了，正确答案是 {q['answer']}")
    
    # 显示得分
    print(f"\n🏆 你的得分：{score}/{len(questions)}")
    
    if score == len(questions):
        print("🎉 完美！你已经掌握了上下文管理器的高级魔法！")
    elif score >= 3:
        print("💪 很棒！你是一位有天赋的魔法师！")
    elif score >= 2:
        print("👍 不错！继续练习，你的魔法技能会更加强大！")
    else:
        print("📚 不要灰心，继续学习魔法知识，你会进步的！")

# 额外的互动挑战
print("\n🎯 魔法师挑战任务：")
print("1. 创建一个新的上下文管理器，用于管理数据库连接")
print("2. 尝试将它与现有的上下文管理器组合使用")
print("3. 设计一个更复杂的魔法仪式，包含更多类型的上下文管理器")

# 执行互动测试
test_your_knowledge()

# 清屏并结束
input("\n按Enter键继续...")
clear_screen()
print("🧙‍♂️ 恭喜你完成了上下文管理器的全部学习！")
print("✨ 你现在已经掌握了Python中资源管理的高级魔法技巧！")
print("🏆 继续你的魔法旅程，成为一名出色的Python魔法师！")
print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")