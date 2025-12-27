# -*- coding: utf-8 -*-
"""魔法背包（列表 List）的高级用法：掌握列表的创建、操作和高级应用

学习目标：
- 掌握列表的基本概念和创建方法
- 理解并应用列表推导式进行快速数据处理
- 掌握列表的各种高级操作方法（合并、排序、反转等）
- 了解列表切片操作的灵活应用

学徒注意事项：
- 重点关注列表推导式的多种使用场景
- 练习时注意列表方法的返回值和副作用
- 可尝试使用列表实现简单的数据结构和算法
"""
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法背包的奇妙世界！✨")
    print("正在打开魔法书...")
    for i in range(5):
        print("🔮" * (i + 1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 魔法书已完全打开！\n")


show_magic_intro()

# =======================================================
# 📜 第一部分：魔法背包（列表 List）的高级用法
# =======================================================
print("===== 📜 魔法背包（列表 List）的高级用法 ======")
time.sleep(1)

# 1.1 魔法背包的快速填充咒语（列表推导式）
print("\n🧙‍♂️ 1.1 魔法背包的快速填充咒语（列表推导式）")
time.sleep(0.5)

# 基础魔法背包填充
print("\n✨ 基础填充咒语：将1到10的魔法能量转换为它们的平方！")
time.sleep(0.5)
squares = [x**2 for x in range(1, 11)]
print(f"魔法背包中的平方能量: {squares}")

# 带条件的魔法背包填充
print("\n✨ 条件填充咒语：只收集偶数的平方能量！")
time.sleep(0.5)
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"偶数平方能量背包: {even_squares}")

# 嵌套魔法背包展开
print("\n✨ 展开咒语：将三维魔法矩阵展开为一维能量流！")
time.sleep(0.5)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(f"展开后的能量流: {flattened}")

# 魔法能量配对
print("\n✨ 配对咒语：将不同魔法元素进行配对！")
time.sleep(0.5)
pairs = [(x, y) for x in [1, 2, 3] for y in [3, 1, 4] if x != y]
print(f"元素配对结果: {pairs}")

# 1.2 魔法背包的高级操作咒语
print("\n🧙‍♂️ 1.2 魔法背包的高级操作咒语")
time.sleep(0.5)

# 合并魔法背包
print("\n✨ 合并咒语：将两个魔法背包合并为一个！")
time.sleep(0.5)
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list1.extend(list2)
print(f"合并后的魔法背包: {list1}")

# 整理魔法背包
print("\n✨ 整理咒语：将魔法能量按大小排序！")
time.sleep(0.5)
numbers = [5, 2, 9, 1, 7]
numbers.sort()
print(f"升序排列的能量: {numbers}")

# 倒序整理魔法背包
print("\n✨ 倒序咒语：将魔法能量按大小倒序排列！")
time.sleep(0.5)
numbers.sort(reverse=True)
print(f"降序排列的能量: {numbers}")

# 自定义魔法背包排序
print("\n✨ 自定义排序咒语：按魔法师的法力值排序！")
time.sleep(0.5)
students = [
    {"name": "哈利波特", "score": 95},
    {"name": "赫敏格兰杰", "score": 98},
    {"name": "罗恩韦斯莱", "score": 75},
]
students.sort(key=lambda student: student["score"])
print(f"按法力值排序的魔法师: {students}")

# 反转魔法背包
print("\n✨ 反转咒语：反转魔法背包中的元素顺序！")
time.sleep(0.5)
letters = ["a", "b", "c", "d"]
letters.reverse()
print(f"反转后的魔法背包: {letters}")

# 查找魔法元素位置
print("\n✨ 定位咒语：查找特定魔法元素的位置！")
time.sleep(0.5)
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
index = fruits.index("橙子")
print(f"橙子的位置: {index}")

# 统计魔法元素数量
print("\n✨ 统计咒语：统计特定魔法元素出现的次数！")
time.sleep(0.5)
numbers = [1, 2, 3, 2, 4, 2, 5]
count = numbers.count(2)
print(f"数字2出现的次数: {count}")

# 移除魔法元素
print("\n✨ 移除咒语：从背包中移除特定魔法元素！")
time.sleep(0.5)
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
fruits.remove("橙子")
print(f"移除橙子后的背包: {fruits}")

# 弹出魔法元素
print("\n✨ 弹出咒语：从背包中弹出并获取指定位置的元素！")
time.sleep(0.5)
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
removed = fruits.pop(1)
print(f"被弹出的元素: {removed}")
print(f"弹出后的背包: {fruits}")

# 1.3 魔法背包的切片咒语
print("\n🧙‍♂️ 1.3 魔法背包的切片咒语")
time.sleep(0.5)

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"原始魔法背包: {numbers}")

# 基本切片咒语
print("\n✨ 基本切片咒语：提取背包中的一部分元素！")
time.sleep(0.5)
slice1 = numbers[1:5]  # 索引1到4（不包括5）
print(f"切片[1:5]: {slice1}")

# 从特定位置到末尾
print("\n✨ 后半段咒语：从指定位置提取到背包末尾！")
time.sleep(0.5)
slice2 = numbers[3:]
print(f"切片[3:]: {slice2}")

# 从开始到特定位置
print("\n✨ 前半段咒语：从背包开始提取到指定位置！")
time.sleep(0.5)
slice3 = numbers[:5]
print(f"切片[:5]: {slice3}")

# 使用步长的切片咒语
print("\n✨ 跳跃切片咒语：每隔一个元素提取一个！")
time.sleep(0.5)
slice4 = numbers[0:10:2]  # 每隔一个元素取一个
print(f"切片[0:10:2]: {slice4}")

# 反向切片咒语
print("\n✨ 反向咒语：将整个背包反转！")
time.sleep(0.5)
slice5 = numbers[::-1]  # 反转列表
print(f"切片[::-1]: {slice5}")

# 负索引切片咒语
print("\n✨ 尾部切片咒语：从背包尾部提取元素！")
time.sleep(0.5)
slice6 = numbers[-5:-1]  # 倒数第5个到倒数第1个（不包括倒数第1个）
print(f"切片[-5:-1]: {slice6}")

# =======================================================
# 🎉 魔法背包学习完成！
# =======================================================
print("\n\n✨✨✨ 恭喜你完成了魔法背包（列表）的学习！ ✨✨✨")
print("\n你已经掌握了魔法背包的以下高级用法：")
print("📝 列表推导式：快速创建和转换列表")
print("🔄 列表操作：合并、排序、反转等高级技巧")
print("✂️ 切片魔法：灵活提取列表的任意部分")

print("\n🎓 下一课我们将学习魔法封印盒（元组）的奇妙特性！ 🎓")
