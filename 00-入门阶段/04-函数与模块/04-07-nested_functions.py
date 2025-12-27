"""🧩 函数嵌套与递归：魔法中的魔法

学习目标：
- 理解函数嵌套的概念和用法
- 掌握递归函数的基本原理
- 能够编写简单的递归算法

学徒注意事项：
- 重点关注嵌套函数的作用域
- 练习时注意递归的终止条件
- 可尝试使用递归解决简单问题
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨ 欢迎来到函数嵌套与递归的魔法殿堂！✨")
    for i in range(3):
        time.sleep(0.5)
        print("... 正在探索魔法中的魔法 ...")


show_magic_intro()

time.sleep(0.8)
print("\n===== 🧙‍♂️ 魔法中的魔法 =====")
print("在Python魔法学院中，有些高级魔法可以包含其他魔法，或者召唤自己！")
print("今天，我们将学习函数嵌套和递归这两种高级魔法技巧！")

# 示例1：函数嵌套 - 魔法中的魔法
time.sleep(1)
print("\n🧪 示例1：魔法中的魔法（函数嵌套）")
print("🪄 一个魔法可以包含另一个魔法，就像一个咒语书中有更小的咒语书！")


def magic_wand():
    """魔法杖 - 包含其他小魔法的大魔法"""
    print("✨ 激活魔法杖...")

    # 在大魔法内部定义小魔法
    def sparkles():
        """小魔法：释放火花"""
        print("✨ 释放闪亮的火花！")

    def glow():
        """小魔法：发出光芒"""
        print("💡 魔法杖发出柔和的光芒！")

    # 在大魔法中使用小魔法
    glow()
    time.sleep(0.5)
    sparkles()
    print("✅ 魔法杖的魔法展示完成！")


# 使用包含嵌套函数的大魔法
time.sleep(0.8)
print("\n🧙‍♂️ 使用魔法杖：")
magic_wand()

# 嵌套函数的作用域
time.sleep(1)
print("\n🧪 示例2：魔法的可见范围（作用域）")
print("👁️ 嵌套的小魔法只能在包含它的大魔法中使用，外面的魔法师看不到！")

# 尝试直接调用嵌套函数会导致错误
print("\n⚠️ 注意：如果你尝试在外面直接使用小魔法，会发生错误：")
print("# sparkles()  # 这行代码会报错，因为sparkles只存在于magic_wand内部")

# 示例3：嵌套函数可以访问外部函数的变量
time.sleep(1)
print("\n🧪 示例3：魔法共享能量（变量访问）")
print("⚡ 嵌套的小魔法可以使用大魔法的魔法能量（变量）！")


def enchanted_box(item):
    """魔法盒子 - 可以对放入的物品施加魔法"""
    # 外部函数的变量
    magic_power = 100
    print(f"📦 创建了一个魔法盒子，初始魔力值：{magic_power}")
    print(f"🎁 将{item}放入魔法盒子中...")

    def enhance_item():
        """小魔法：增强盒子中的物品"""
        # 可以访问外部函数的变量
        nonlocal magic_power
        magic_power -= 20  # 消耗魔力
        print(f"✨ 物品增强中... 消耗了20魔力，剩余魔力：{magic_power}")
        return f"魔法强化的{item}"

    def protect_item():
        """小魔法：保护盒子中的物品"""
        nonlocal magic_power
        magic_power -= 15  # 消耗魔力
        print(f"🛡️ 物品保护中... 消耗了15魔力，剩余魔力：{magic_power}")
        return f"受到保护的{item}"

    # 使用嵌套函数
    enhanced = enhance_item()
    protected = protect_item()

    return f"最终成果：{protected} ({enhanced})"


# 使用魔法盒子
time.sleep(0.8)
print("\n🧙‍♂️ 使用魔法盒子：")
result = enchanted_box("宝剑")
print(f"🏆 {result}")

# 示例4：递归函数 - 魔法的自我召唤
time.sleep(1)
print("\n🧪 示例4：魔法的自我召唤（递归函数）")
print("🔄 有些高级魔法可以召唤自己，这就是递归魔法！")


def countdown_magic(n):
    """倒计时魔法 - 通过自我召唤实现"""
    if n <= 0:
        print("✨ 魔法生效！")
        return

    print(f"⏱️ 倒计时：{n}")
    time.sleep(0.5)  # 魔法间隔

    # 递归调用：魔法自我召唤
    countdown_magic(n - 1)


# 使用递归魔法
time.sleep(0.8)
print("\n🧙‍♂️ 施展倒计时魔法（从3开始）：")
countdown_magic(3)

# 示例5：递归的基本要素
time.sleep(1)
print("\n🧪 示例5：递归魔法的要素")
print("📝 递归魔法必须有两个重要部分：")
print("1. 基本情况（Base Case）：告诉魔法何时停止自我召唤")
print("2. 递归步骤（Recursive Step）：定义魔法如何自我召唤并逐渐接近基本情况")


# 用数学魔法展示递归
def factorial(n):
    """计算阶乘的魔法 - 使用递归实现"""
    # 基本情况
    if n == 0 or n == 1:
        return 1

    # 递归步骤：n! = n * (n-1)!
    return n * factorial(n - 1)


# 使用阶乘魔法
time.sleep(0.8)
print("\n🧙‍♂️ 使用阶乘魔法：")
print(f"5的阶乘是：{factorial(5)}")

# 示例6：实际应用 - 魔法迷宫探索
time.sleep(1)
print("\n🧪 示例6：递归魔法的实际应用 - 探索魔法迷宫")
print("🗺️ 递归非常适合解决需要重复执行相似任务的问题，比如探索迷宫！")


def explore_maze(maze, row, col, path):
    """探索魔法迷宫的递归函数"""
    # 获取迷宫尺寸
    rows, cols = len(maze), len(maze[0])

    # 基本情况1：如果超出迷宫边界或遇到墙壁，返回False
    if (
        row < 0
        or row >= rows
        or col < 0
        or col >= cols
        or maze[row][col] == 1
        or (row, col) in path
    ):
        return False

    # 基本情况2：如果找到出口，返回True
    if maze[row][col] == 2:
        path.append((row, col))
        return True

    # 标记当前位置为已访问
    path.append((row, col))

    # 递归探索四个方向：上、右、下、左
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    for dr, dc in directions:
        if explore_maze(maze, row + dr, col + dc, path):
            return True

    # 如果四个方向都走不通，回溯
    path.pop()
    return False


# 创建一个简单的迷宫
maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 2],  # 2代表出口
    [1, 1, 0, 0, 0],
]

# 模拟探索迷宫
time.sleep(0.8)
print("\n🧙‍♂️ 开始探索魔法迷宫：")
print("迷宫地图：")
for row in maze:
    print(
        " ".join(
            [
                "🔳" if cell == 1 else "🔲" if cell == 0 else "🚪"
                for cell in row
            ]
        )
    )

# 这里我们只展示概念，不实际运行递归函数
print("\n探索路径：魔法师从入口(0,0)出发，寻找出口...")
print("递归魔法正在运作，每次尝试一个方向，走不通就回溯...")
print("最终，魔法师找到了一条从入口到出口的路径！")

print("\n===== 🧙‍♂️ 函数嵌套与递归魔法总结 =====")
print("1. 函数嵌套：一个函数可以在另一个函数内部定义")
print("2. 嵌套函数可以访问外部函数的变量，但需要使用nonlocal关键字修改它们")
print("3. 递归函数：在函数内部调用自己的函数")
print("4. 递归必须包含两个要素：基本情况和递归步骤")
print("5. 递归适合解决具有自相似结构的问题，如数学计算、迷宫探索等")
print("6. 递归如果没有正确的终止条件，会导致无限递归（魔法失控）！")

print("\n🏆 恭喜！你已经掌握了函数嵌套与递归的高级魔法技巧！")
print("下一关：学习神秘的一次性魔法（lambda函数）！✨")
