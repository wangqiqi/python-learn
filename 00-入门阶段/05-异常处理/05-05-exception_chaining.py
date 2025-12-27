# -*- coding: utf-8 -*-
"""🔗 异常链魔法与实际应用

学习目标：
- 掌握异常链的创建和使用方法
- 理解异常链在调试中的作用
- 学会在实际应用中使用异常处理

学徒注意事项：
- 学习使用'raise ... from'语法创建异常链
- 理解异常的__cause__属性的使用
- 练习在实际项目中应用异常处理"""

import math
import time


# 魔法开场动画
def show_magic_intro():
    print("🔮 欢迎来到Python异常处理魔法学院！")
    for i in range(5):
        print("✨ " * (i + 1), end="\r")
        time.sleep(0.3)
    print("✨✨✨✨✨\n")

    print(
        "🧙‍♂️ 今天我们将学习异常链魔法，\n这是一种能保留完整异常线索的高级技巧！\n"
    )


show_magic_intro()

print("===== 🔗 异常链魔法 =====")
print("这是一种将多个异常连接起来的高级魔法，可以保留异常的完整线索！\n")

# 示例9：异常链（Python 3中引入）
print("📜 正在施展'异常追踪'高级魔法...")


def cast_complex_spell():
    try:
        # 尝试施展一个复杂的魔法
        1 / 0  # 这里会引发ZeroDivisionError
    except ZeroDivisionError as e:
        # 在抛出新异常的同时保留原始异常信息
        raise ValueError("魔法咒语计算错误！") from e


try:
    cast_complex_spell()
except ValueError as e:
    print(f"🔍 捕获到值错误：{e}")
    # 访问原始异常，就像追踪魔法的源头一样
    print(f"🔍 发现原始异常：{e.__cause__}")

print("\n===== 🏆 实际应用示例：魔法水晶球面积计算 =====")
print("让我们用异常处理魔法来解决一个实际问题吧！\n")

# 示例10：实际应用示例
import math

print("📜 正在施展'水晶球面积计算'实用魔法...")


def calculate_crystal_ball_area(radius):
    """计算魔法水晶球的面积，包含严格的魔法参数校验"""
    # 检查参数类型
    if not isinstance(radius, (int, float)):
        raise TypeError("❌ 魔法错误：水晶球半径必须是数字类型！")
    # 检查参数值
    if radius <= 0:
        raise ValueError(
            "❌ 魔法错误：水晶球半径必须是正数！否则魔法能量无法聚集！"
        )
    # 计算面积（使用魔法常数π）
    area = math.pi * radius**2
    return area


try:
    print("\n🧪 测试不同的水晶球：")
    # area1 = calculate_crystal_ball_area("large")  # 类型错误，不能用字符串
    # area2 = calculate_crystal_ball_area(-10)  # 值错误，不能是负数
    area3 = calculate_crystal_ball_area(10)  # 正常的水晶球
    print(f"✨ 成功计算水晶球面积！半径：10，面积：{area3:.2f} 平方单位")
    print("🎊 魔法水晶球制作成功！")
except TypeError as e:
    print(f"🛡️ 类型错误：{e}")
except ValueError as e:
    print(f"🛡️ 值错误：{e}")
except Exception as e:
    print(f"🛡️ 未知错误：{e}")

print("\n🏆 异常链魔法总结：")
print("- 使用'raise ... from 异常'语法可以创建异常链")
print("- 异常链保留了异常的完整上下文，便于调试")
print("- 通过异常对象的__cause__属性可以访问原始异常")
print("- 在实际应用中，异常处理可以提供友好的错误信息和参数验证")
