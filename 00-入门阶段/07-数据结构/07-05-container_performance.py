# -*- coding: utf-8 -*-
"""魔法容器性能竞技场：比较列表、集合和字典的性能差异

学习目标：
- 了解不同数据结构在查找、添加和删除操作的性能差异
- 掌握使用time模块进行简单性能测试的方法
- 理解为什么集合和字典在查找操作上速度更快
- 学会根据性能需求选择合适的数据结构

学徒注意事项：
- 重点关注性能测试的方法和结果分析
- 练习时注意运行环境对性能测试的影响
- 可尝试自行设计其他操作的性能测试
"""
import random
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法容器性能竞技场！✨")
    print("正在准备魔法测试...")
    for i in range(5):
        print("🔮" * (i + 1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 魔法测试准备完毕！\n")


show_magic_intro()

# =======================================================
# 📜 第五部分：魔法容器性能比较
# =======================================================
print("===== 📜 魔法容器性能比较：速度与效率的对决 ======")
time.sleep(1)

# 5.1 准备魔法材料
print("\n🧙‍♂️ 5.1 准备魔法材料")
time.sleep(0.5)

# 创建不同大小的魔法数据集
print("\n✨ 材料准备咒语：创建不同大小的魔法数据集！")
time.sleep(0.5)

sizes = [100, 1000, 10000, 100000]


def prepare_data(size):
    """准备特定大小的数据集"""
    data = list(range(size))
    random.shuffle(data)
    return data


# 5.2 查找元素的速度对决
print("\n🧙‍♂️ 5.2 查找元素的速度对决")
time.sleep(0.5)

print("\n✨ 查找咒语测试：测试不同容器的查找速度！")
time.sleep(0.5)
print("\n数据集大小 | 列表查找时间(秒) | 集合查找时间(秒) | 字典查找时间(秒)")
print("---------|--------------|-------------|-------------")

for size in sizes:
    # 准备数据
    data = prepare_data(size)
    target = data[-1]  # 查找最后一个元素（最坏情况）

    # 创建不同的容器
    data_list = data
    data_set = set(data)
    data_dict = {i: i for i in data}

    # 测试列表查找
    start_time = time.time()
    result = target in data_list
    list_time = time.time() - start_time

    # 测试集合查找
    start_time = time.time()
    result = target in data_set
    set_time = time.time() - start_time

    # 测试字典查找
    start_time = time.time()
    result = target in data_dict
    dict_time = time.time() - start_time

    # 打印结果
    print(
        f"{size:10} | {list_time:14.8f} | {set_time:13.8f} | {dict_time:13.8f}"
    )

print("\n✨ 查找速度结论：")
print("1. 列表的查找速度随数据集大小线性增长")
print("2. 集合和字典的查找速度几乎不受数据集大小影响，始终保持极快")
print("3. 对于频繁查找操作，应优先使用集合或字典")

time.sleep(1)

# 5.3 添加和删除元素的速度对决
print("\n🧙‍♂️ 5.3 添加和删除元素的速度对决")
time.sleep(0.5)

print("\n✨ 增删咒语测试：测试不同容器的添加和删除速度！")
time.sleep(0.5)

# 测试添加元素速度
print("\n===== 添加元素速度测试 =====")
print("\n数据集大小 | 列表添加时间(秒) | 集合添加时间(秒) | 字典添加时间(秒)")
print("---------|--------------|-------------|-------------")

for size in sizes:
    # 准备数据
    data = prepare_data(size)

    # 测试列表添加
    data_list = []
    start_time = time.time()
    for item in data:
        data_list.append(item)
    list_add_time = time.time() - start_time

    # 测试集合添加
    data_set = set()
    start_time = time.time()
    for item in data:
        data_set.add(item)
    set_add_time = time.time() - start_time

    # 测试字典添加
    data_dict = {}
    start_time = time.time()
    for item in data:
        data_dict[item] = item
    dict_add_time = time.time() - start_time

    # 打印结果
    print(
        f"{size:10} | {list_add_time:14.8f} | {set_add_time:13.8f} | {dict_add_time:13.8f}"
    )

# 测试删除元素速度
print("\n===== 删除元素速度测试 =====")
print("\n数据集大小 | 列表删除时间(秒) | 集合删除时间(秒) | 字典删除时间(秒)")
print("---------|--------------|-------------|-------------")

for size in sizes:
    # 准备数据
    data = prepare_data(size)

    # 测试列表删除（最坏情况：从开头删除）
    data_list = data.copy()
    start_time = time.time()
    for _ in range(min(1000, size)):  # 对大集合限制删除次数
        if data_list:
            del data_list[0]
    list_del_time = time.time() - start_time

    # 测试集合删除
    data_set = set(data)
    start_time = time.time()
    for item in data[: min(1000, size)]:  # 对大集合限制删除次数
        if item in data_set:
            data_set.remove(item)
    set_del_time = time.time() - start_time

    # 测试字典删除
    data_dict = {i: i for i in data}
    start_time = time.time()
    for item in data[: min(1000, size)]:  # 对大集合限制删除次数
        if item in data_dict:
            del data_dict[item]
    dict_del_time = time.time() - start_time

    # 打印结果
    print(
        f"{size:10} | {list_del_time:14.8f} | {set_del_time:13.8f} | {dict_del_time:13.8f}"
    )

time.sleep(1)

# 5.4 内存占用比较
print("\n🧙‍♂️ 5.4 魔法容器的内存占用比较")
time.sleep(0.5)

print("\n✨ 内存占用测试：比较不同容器的内存占用情况！")
time.sleep(0.5)

# 实际应用中，我们可以使用sys.getsizeof()函数来测量内存占用
# 但这里我们只做概念性介绍，因为在魔法学院里，我们更关注实际应用

print("\n✨ 内存占用结论：")
print("1. 列表是最节省内存的容器（简单存储元素）")
print("2. 集合和字典需要额外的内存来存储哈希表结构")
print("3. 字典比集合占用更多内存（存储键值对）")
print(
    "4. 随着数据量增加，集合和字典的内存优势（虽然绝对占用更大，但查找效率更高）更为明显"
)

time.sleep(1)

# 5.5 魔法容器选择指南
print("\n🧙‍♂️ 5.5 魔法容器选择指南")
time.sleep(0.5)

print("\n✨ 容器选择咒语：根据任务选择最合适的魔法容器！")
time.sleep(0.5)

print("\n📜 魔法容器选择指南：")
print("\n1. 当你需要:")
print("   - 按顺序存储元素 ✅ 选择列表")
print("   - 频繁添加或删除末尾元素 ✅ 选择列表")
print("   - 保持元素的插入顺序 ✅ 选择列表")
print("   - 元素可以重复 ✅ 选择列表")
print("\n2. 当你需要:")
print("   - 快速查找元素 ✅ 选择集合或字典")
print("   - 自动去重 ✅ 选择集合")
print("   - 执行集合运算（并集、交集等） ✅ 选择集合")
print("\n3. 当你需要:")
print("   - 通过键快速访问值 ✅ 选择字典")
print("   - 存储键值对数据 ✅ 选择字典")
print("   - 映射关系 ✅ 选择字典")

time.sleep(1)

# =======================================================
# 🎉 魔法容器性能学习完成！
# =======================================================
print("\n\n✨✨✨ 恭喜你完成了魔法容器性能比较的学习！ ✨✨✨")
print("\n你已经掌握了不同魔法容器的性能特点和选择策略：")
print("⚡ 列表：顺序存储，适合频繁增删末尾元素")
print("⚡ 集合：快速查找，自动去重，高效集合运算")
print("⚡ 字典：键值映射，极快的键查找速度")
print("\n记住：选择正确的魔法容器，可以让你的魔法程序运行得更快、更高效！")

print("\n🎓 下一课我们将学习魔法学院学生管理系统的实际应用！ 🎓")
