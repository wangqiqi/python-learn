# -*- coding: utf-8 -*-
"""
魔法主题标题：迭代器和生成器实战应用 - Python数据流控制的实际案例

学习目标：
- 学习在大型文件处理中应用生成器
- 掌握如何构建高效的数据处理管道
- 理解如何使用迭代器和生成器模拟无限数据流
- 学习实现状态机和监控系统

学徒注意事项：
- 注意在处理大型文件时生成器的内存优势
- 理解数据管道中每个组件的责任分离
- 练习设计自己的数据处理流水线
- 了解如何处理数据流中的异常情况
"""
import os
import random
import sys
import time
from collections import deque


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
print("在这个神奇的魔法系中，我们将学习迭代器和生成器的实战应用魔法！\n")

# 加载实战应用魔法
magic_loader("迭代器和生成器实战应用魔法")

print("# ✨ 实战魔法：迭代器和生成器的实际应用\n")
print("## 📜 实战应用的魔法原理\n")
print("迭代器和生成器在实际开发中有广泛的应用场景，特别是在以下方面：")
print("- **大数据处理**：高效处理大量数据而不占用过多内存")
print("- **数据管道**：构建流式数据处理流程")
print("- **异步编程基础**：实现简单的异步操作")
print("- **惰性计算**：按需计算数据，提高程序效率\n")

print("## 🧪 魔法实战1：大型文件处理\n")


# 模拟大文件处理
def process_large_file(file_path):
    """高效处理大型文件的生成器"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, 1):
                # 按行处理文件，不会一次性加载整个文件到内存
                yield line_num, line.strip()
    except FileNotFoundError:
        print(f"文件 {file_path} 不存在！")


# 测试大文件处理
print("创建一个模拟的大型魔法书文件：")

# 创建一个临时大文件
with open("large_spell_book.txt", "w", encoding="utf-8") as f:
    for i in range(1, 101):
        spell_type = random.choice(
            ["火焰", "冰冻", "闪电", "治愈", "暗影", "光明"]
        )
        spell_level = random.choice(["初级", "中级", "高级", "终极"])
        spell_suffix = random.choice(
            ["球", "箭", "盾", "术", "链", "墙", "雨"]
        )
        spell_name = f"{spell_type}{spell_suffix}"
        f.write(
            f"{i}. {spell_level}{spell_name}: {spell_type}属性魔法，攻击力{random.randint(10, 100)}\n"
        )

print("大型魔法书文件已创建（100行咒语）！")
print("使用生成器逐行处理大型魔法书：")

# 统计不同属性魔法的数量
spell_stats = {}
line_count = 0
start_time = time.time()

for line_num, line in process_large_file("large_spell_book.txt"):
    # 提取魔法属性
    if "火焰" in line:
        spell_type = "火焰"
    elif "冰冻" in line:
        spell_type = "冰冻"
    elif "闪电" in line:
        spell_type = "闪电"
    elif "治愈" in line:
        spell_type = "治愈"
    elif "暗影" in line:
        spell_type = "暗影"
    elif "光明" in line:
        spell_type = "光明"
    else:
        spell_type = "其他"

    # 更新统计信息
    spell_stats[spell_type] = spell_stats.get(spell_type, 0) + 1
    line_count += 1

    # 每处理10行显示一次进度
    if line_num % 10 == 0:
        print(f"📊 已处理第 {line_num} 行...")

end_time = time.time()

print(
    f"\n魔法书处理完成！共处理 {line_count} 行，耗时 {end_time - start_time:.4f} 秒"
)
print("不同属性魔法的统计结果：")
for spell_type, count in spell_stats.items():
    print(f"🔥 {spell_type}: {count} 个")
print()

print("## 🧪 魔法实战2：魔法数据管道\n")

# 魔法数据管道示例
print("创建一个魔法数据处理管道：")


def read_spell_book(file_path):
    """读取魔法书的每一行咒语"""
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            yield line.strip()


def filter_fire_spells(spells):
    """过滤火属性魔法咒语"""
    for spell in spells:
        if "火焰" in spell:
            yield spell


def enhance_spells(spells):
    """强化魔法咒语"""
    for spell in spells:
        yield "[增强版] " + spell


# 构建并运行魔法数据管道
print("构建魔法数据管道：读取 -> 过滤 -> 增强")
spell_book = read_spell_book("large_spell_book.txt")
fire_spells = filter_fire_spells(spell_book)
enhanced_spells = enhance_spells(fire_spells)

print("\n运行魔法数据管道，处理结果：")
for i, spell in enumerate(enhanced_spells, 1):
    print(f"✨ {i}. {spell}")
print()

print("## 🧪 魔法实战3：无限数据流模拟\n")


# 无限数据流模拟
def infinite_magic_energy():
    """模拟无限的魔法能量流"""
    energy_level = 0
    while True:
        # 随机波动的魔法能量
        energy_level += random.uniform(-5, 10)
        # 确保能量值在合理范围内
        energy_level = max(0, min(100, energy_level))
        yield energy_level
        time.sleep(0.1)  # 模拟实时数据采集


# 测试无限数据流
print("创建无限魔法能量流（我们只采集10个样本）：")
energy_stream = infinite_magic_energy()

print("采集魔法能量数据：")
for i in range(10):
    energy = next(energy_stream)
    print(f"🔋 样本 {i+1}: {energy:.2f}% 魔法能量")
print()

print("## 🧪 魔法实战4：自定义迭代器实现有限队列\n")


# 自定义迭代器实现有限队列
class MagicQueueIterator:
    """魔法队列迭代器"""

    def __init__(self, magic_queue):
        """初始化魔法队列迭代器"""
        self.queue = magic_queue.queue
        self.index = 0

    def __iter__(self):
        """返回迭代器自身"""
        return self

    def __next__(self):
        """返回队列中的下一个元素"""
        if self.index >= len(self.queue):
            raise StopIteration("魔法队列已空！")

        item = self.queue[self.index]
        self.index += 1
        return item


class LimitedMagicQueue:
    """有限容量的魔法队列"""

    def __init__(self, max_size):
        """初始化有限魔法队列"""
        self.queue = deque(maxlen=max_size)
        self.max_size = max_size

    def add_spell(self, spell):
        """添加魔法咒语到队列"""
        if len(self.queue) >= self.max_size:
            print(f"⚠️ 魔法队列已满，{self.queue.popleft()} 已被挤出队列！")
        self.queue.append(spell)
        print(f"✨ 已添加魔法: {spell}")

    def __iter__(self):
        """返回迭代器"""
        return MagicQueueIterator(self)


# 测试有限魔法队列
print("创建一个容量为5的有限魔法队列：")
magic_queue = LimitedMagicQueue(5)

print("添加6个魔法咒语（超过容量）：")
magic_queue.add_spell("火焰球")
magic_queue.add_spell("冰冻术")
magic_queue.add_spell("闪电链")
magic_queue.add_spell("治愈术")
magic_queue.add_spell("隐身术")
magic_queue.add_spell("火球术")  # 此时第一个魔法将被挤出

print("\n遍历魔法队列中的所有咒语：")
for i, spell in enumerate(magic_queue, 1):
    print(f"📜 {i}. {spell}")
print()

print("## 🧪 魔法实战5：生成器实现状态机\n")


# 生成器实现状态机
def magic_state_machine():
    """使用生成器实现的简单魔法状态机"""
    print("✨ 魔法状态机已启动！")
    state = "待机"

    while True:
        # 生成当前状态并等待命令
        command = yield state

        if command == "激活":
            if state == "待机":
                state = "激活"
                print("🔮 魔法已激活！")
            else:
                print("⚠️ 魔法已经处于激活状态！")
        elif command == "释放":
            if state == "激活":
                state = "释放中"
                print("💥 魔法正在释放！")
            elif state == "充能":
                state = "超级释放"
                print("💫 超级魔法释放！")
            else:
                print("⚠️ 无法释放魔法，请先激活！")
        elif command == "充能":
            if state == "激活":
                state = "充能"
                print("⚡ 魔法正在充能！")
            else:
                print("⚠️ 请先激活魔法再充能！")
        elif command == "重置":
            state = "待机"
            print("🔄 魔法已重置为待机状态！")
        elif command == "停止":
            print("🛑 魔法状态机已停止！")
            break
        else:
            print(f"❓ 未知命令: {command}")


# 测试魔法状态机
print("创建魔法状态机：")
state_machine = magic_state_machine()

print("\n初始化状态机：")
initial_state = next(state_machine)
print(f"当前状态: {initial_state}")

print("\n发送'激活'命令：")
state = state_machine.send("激活")
print(f"当前状态: {state}")

print("\n发送'释放'命令：")
state = state_machine.send("释放")
print(f"当前状态: {state}")

print("\n发送'重置'命令：")
state = state_machine.send("重置")
print(f"当前状态: {state}")

print("\n发送'激活'命令：")
state = state_machine.send("激活")
print(f"当前状态: {state}")

print("\n发送'充能'命令：")
state = state_machine.send("充能")
print(f"当前状态: {state}")

print("\n发送'释放'命令（此时应该触发超级释放）：")
state = state_machine.send("释放")
print(f"当前状态: {state}")

print("\n发送'停止'命令：")
try:
    state_machine.send("停止")
except StopIteration:
    print("魔法状态机已正常停止")

print()

# 魔法师的最佳实践
print("## 💡 魔法师的最佳实践\n")
print("在实际魔法项目中使用迭代器和生成器时，记住以下几点：")
print(
    "1. **优先使用生成器表达式**：对于简单的数据转换，生成器表达式比生成器函数更简洁"
)
print(
    "2. **内存效率**：处理大数据集时，优先使用迭代器和生成器而不是创建完整列表"
)
print("3. **错误处理**：在生成器中使用try/finally块确保资源正确释放")
print("4. **管道设计**：利用生成器的特性构建高效的数据处理管道")
print("5. **状态管理**：使用生成器的send()方法实现复杂的状态管理\n")

print("### 魔法实践6：综合应用 - 魔法能量监控系统\n")


# 综合应用：魔法能量监控系统
class MagicEnergyMonitor:
    """魔法能量监控系统"""

    def __init__(self, threshold=80):
        """初始化魔法能量监控系统"""
        self.threshold = threshold
        self.alert_count = 0

    def monitor_energy(self, energy_stream):
        """监控魔法能量流"""
        print(f"🔔 魔法能量监控系统已启动，阈值设置为 {self.threshold}%")

        for level in energy_stream:
            if level > self.threshold:
                self.alert_count += 1
                yield f"⚠️ 警报！魔法能量过高: {level:.2f}% (警报次数: {self.alert_count})"
            elif level < 20:
                yield f"🔋 警告！魔法能量过低: {level:.2f}%"
            else:
                yield f"✅ 魔法能量正常: {level:.2f}%"


# 测试魔法能量监控系统
print("创建魔法能量监控系统：")
monitor = MagicEnergyMonitor(70)  # 设置较低的阈值以便更容易触发警报
energy_stream = infinite_magic_energy()

print("\n启动监控系统，监控15个魔法能量样本：")
monitor_stream = monitor.monitor_energy(energy_stream)

for _ in range(15):
    alert = next(monitor_stream)
    print(alert)

print(f"\n监控结束！共触发 {monitor.alert_count} 次警报")
print()

# 魔法师的总结
print("# 📝 魔法师的学习笔记\n")
print(
    "1. **大型文件处理**：使用生成器按行处理大型文件，避免一次性加载全部内容到内存"
)
print("2. **数据管道**：将多个生成器连接起来，构建高效的数据处理流水线")
print("3. **无限数据流**：使用生成器模拟无限数据流，按需获取数据")
print(
    "4. **自定义迭代器**：通过实现__iter__()和__next__()方法创建自定义迭代器"
)
print("5. **状态机实现**：利用生成器的特性实现简单的状态机")
print(
    "6. **综合应用**：结合以上技术构建复杂的应用系统，如监控系统、数据处理系统等\n"
)

# 关闭魔法学院数据流动系
print("# 正在关闭魔法学院数据流动系...")


def magic_ender():
    for i in range(10):
        time.sleep(0.1)
        sys.stdout.write(f"\r✨ 魔法卸载中 {'▓' * i}{'░' * (10 - i)} {i*10}% ")
        sys.stdout.flush()
    print("\n✅ 魔法学院数据流动系已关闭！")


magic_ender()
