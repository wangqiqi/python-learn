"""🧩 模块导入：打开魔法书库的不同方式

学习目标：
- 理解Python模块的基本概念
- 掌握不同的模块导入方式
- 能够正确使用导入的模块功能

学徒注意事项：
- 重点关注不同导入语法的区别
- 练习时注意模块名称的正确性
- 可尝试导入标准库中的不同模块
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨ 欢迎来到模块导入的魔法世界！✨")
    for i in range(3):
        time.sleep(0.5)
        print("... 正在打开魔法书库 ...")


show_magic_intro()

time.sleep(0.8)
print("\n===== 📚 魔法书库探秘 =====")
print(
    "在Python魔法学院里，模块就像是一本本魔法书，里面装满了各种有用的魔法咒语！"
)
print("今天，我们学习如何打开这些魔法书并使用里面的咒语！")

# 示例1：导入整个魔法书（模块）
time.sleep(1)
print("\n🧪 示例1：打开整本魔法书")
print("📚 正在打开数学魔法书...")

# 导入整个math模块
import math

# 使用模块中的函数，格式为：模块名.函数名
time.sleep(0.8)
print("\n🧙‍♂️ 使用数学魔法书中的咒语：")
print(f"🔵 魔法常数π的值是：{math.pi:.4f}")
print(f"🔶 施展'平方根'魔法：√16 = {math.sqrt(16)}")
print(f"🟢 施展'阶乘'魔法：5! = {math.factorial(5)}")
print(f"🟡 施展'正弦'魔法：sin(π/2) = {math.sin(math.pi/2)}")

# 示例2：只取需要的咒语（导入特定函数）
time.sleep(1)
print("\n🧪 示例2：只取需要的魔法咒语")
print("🧰 从魔法书中只取出特定的咒语...")

# 从math模块中只导入特定的函数
from math import pi, pow, cos

# 直接使用导入的函数，不需要加模块名前缀
time.sleep(0.8)
print("\n🧙‍♂️ 使用取出的特定魔法：")
print(f"🔵 再次使用π的值：{pi:.4f}")
print(f"⚡ 施展'幂运算'魔法：2^10 = {pow(2, 10)}")
print(f"🔷 施展'余弦'魔法：cos(0) = {cos(0)}")

# 但其他没有导入的函数不能直接使用
# 下面这行代码如果取消注释会报错
# print(sqrt(4))  # 错误：因为我们没有导入sqrt函数

# 示例3：给魔法书起小名（使用别名）
time.sleep(1)
print("\n🧪 示例3：给魔法书起一个容易记住的小名")
print("🧙‍♂️ 为了方便使用，我们可以给魔法书起个小名...")

# 使用as关键字给模块起别名
import random as r
import datetime as dt

# 使用别名调用模块中的函数
time.sleep(0.8)
print("\n🧙‍♂️ 使用别名施展魔法：")
print(f"🎲 随机魔法：生成一个1-10之间的随机数：{r.randint(1, 10)}")
print(f"📅 时间魔法：当前时间是：{dt.datetime.now()}")

# 示例4：给魔法咒语起小名
time.sleep(1)
print("\n🧪 示例4：给魔法咒语也起个小名")
print("🪄 我们也可以给特定的魔法咒语起小名...")

# 给函数起别名
from math import factorial as fact
from random import choice as pick

# 使用函数别名
time.sleep(0.8)
print("\n🧙‍♂️ 使用咒语别名施展魔法：")
print(f"🟢 计算5的阶乘：{fact(5)}")

# 从列表中随机选择一个元素
spells = ["火球术", "闪电术", "冰冻术", "治愈术"]
print(f"🎯 随机选择一个咒语：{pick(spells)}")

# 示例5：导入魔法书中的所有咒语（不推荐）
time.sleep(1)
print("\n🧪 示例5：一次性取出魔法书中的所有咒语")
print("⚠️ 注意：这种方式不推荐在正式魔法中使用，因为可能会引起咒语冲突！")

# 不推荐的导入方式
from math import *

# 现在可以直接使用math模块中的所有函数
time.sleep(0.8)
print("\n🧙‍♂️ 使用*导入的所有魔法：")
print(f"🔵 π的值：{pi:.4f}")
print(f"🔶 平方根：√25 = {sqrt(25)}")
print(f"🟢 阶乘：6! = {factorial(6)}")

# 示例6：同时导入多个模块
time.sleep(1)
print("\n🧪 示例6：同时打开多本魔法书")
print("📚 高级魔法师可以同时打开多本魔法书...")

# 同时导入多个模块
import math, random, sys

# 从不同模块中使用函数
time.sleep(0.8)
print("\n🧙‍♂️ 同时使用多本魔法书中的咒语：")
print(f"🔢 数学魔法：π的近似值是：{math.pi:.4f}")
print(f"🎲 随机魔法：一个0到1之间的随机数：{random.random():.4f}")
print(f"💻 系统魔法：Python版本是：{sys.version.split()[0]}")

print("\n===== 🧙‍♂️ 模块导入魔法总结 =====")
print("1. 导入整个模块：import module_name")
print("2. 导入特定函数：from module_name import function_name")
print("3. 给模块起别名：import module_name as alias")
print("4. 给函数起别名：from module_name import function_name as alias")
print("5. 导入所有函数：from module_name import * （不推荐）")
print("6. 同时导入多个模块：import module1, module2, ...")

print("\n🏆 恭喜！你已经掌握了模块导入的各种方法！")
print("下一关：学习如何创建自己的魔法书（自定义模块）！✨")
