#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Matplotlib模块基础代码示例
"""

import matplotlib.pyplot as plt
import numpy as np

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False  # 正确显示负号

# =============== 基本绘图流程 ===============
print("=" * 50)
print("基本绘图流程")
print("=" * 50)

# 1. 准备数据
x = np.linspace(0, 10, 100)
y = np.sin(x)

# 2. 创建画布和子图
plt.figure(figsize=(8, 6))  # 创建一个8x6英寸的画布

# 3. 绘制图表
plt.plot(x, y, label='sin(x)')

# 4. 添加标签、标题、图例等
plt.title('正弦函数图像')
plt.xlabel('x轴')
plt.ylabel('y轴')
plt.grid(True)  # 添加网格
plt.legend()  # 添加图例

# 5. 显示图表
print("显示基本绘图流程示例图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# =============== 常见图表类型 ===============
print("=" * 50)
print("常见图表类型")
print("=" * 50)

# 1. 折线图
print("绘制折线图示例")

# 准备数据
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# 创建图表
plt.figure(figsize=(10, 6))
plt.plot(x, y1, 'r-', linewidth=2, label='sin(x)')  # 红色实线
plt.plot(x, y2, 'b--', linewidth=2, label='cos(x)')  # 蓝色虚线

# 添加装饰
plt.title('正弦和余弦函数图像', fontsize=15)
plt.xlabel('x轴', fontsize=12)
plt.ylabel('y轴', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=12)
plt.xlim(0, 10)  # 设置x轴范围
plt.ylim(-1.2, 1.2)  # 设置y轴范围

# 显示图表
print("显示折线图示例图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# 2. 散点图
print("绘制散点图示例")

# 准备数据
np.random.seed(42)  # 设置随机种子，保证结果可复现
x = np.random.randn(100)  # 生成100个服从正态分布的随机数
y = x * 2 + np.random.randn(100) * 0.5  # y与x大致呈线性关系，但有一些噪声
colors = np.random.rand(100)  # 生成100个随机颜色
sizes = np.abs(y) * 30  # 根据y值设置点的大小

# 创建图表
plt.figure(figsize=(10, 6))
scatter = plt.scatter(x, y, c=colors, s=sizes, alpha=0.7, cmap='viridis')

# 添加装饰
plt.title('散点图示例', fontsize=15)
plt.xlabel('x值', fontsize=12)
plt.ylabel('y值', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.colorbar(scatter, label='颜色值')  # 添加颜色条

# 显示图表
print("显示散点图示例图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# 3. 柱状图
print("绘制柱状图示例")

# 准备数据
categories = ['A', 'B', 'C', 'D', 'E']
values1 = [23, 45, 37, 19, 31]
values2 = [17, 35, 29, 21, 25]

# 创建图表
plt.figure(figsize=(10, 6))
width = 0.35  # 柱子的宽度
x = np.arange(len(categories))  # 类别在x轴上的位置

# 绘制柱状图
plt.bar(x - width/2, values1, width, label='数据1')
plt.bar(x + width/2, values2, width, label='数据2')

# 添加装饰
plt.title('柱状图示例', fontsize=15)
plt.xlabel('类别', fontsize=12)
plt.ylabel('数值', fontsize=12)
plt.xticks(x, categories)  # 设置x轴刻度标签
plt.grid(True, linestyle='--', alpha=0.7, axis='y')  # 只在y轴添加网格
plt.legend(fontsize=12)

# 在柱子上添加数值标签
def add_labels(bars):
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                '%d' % int(height), ha='center', va='bottom')

add_labels(plt.gca().patches[:len(values1)])  # 为数据1添加标签
add_labels(plt.gca().patches[len(values1):])  # 为数据2添加标签

# 显示图表
print("显示柱状图示例图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# 4. 直方图
print("绘制直方图示例")

# 准备数据
np.random.seed(42)
# 生成1000个服从正态分布的随机数（均值为100，标准差为15）
data = np.random.normal(100, 15, 1000)

# 创建图表
plt.figure(figsize=(10, 6))

# 绘制直方图
bins = 30  # 直方图的箱数
plt.hist(data, bins=bins, alpha=0.7, color='skyblue', edgecolor='black')

# 添加装饰
plt.title('直方图示例', fontsize=15)
plt.xlabel('数值', fontsize=12)
plt.ylabel('频率', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7, axis='y')

# 显示图表
print("显示直方图示例图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# 5. 饼图
print("绘制饼图示例")

# 准备数据
labels = ['A', 'B', 'C', 'D']
sizes = [15, 30, 45, 10]  # 各部分的比例
colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']  # 各部分的颜色
explode = (0, 0.1, 0, 0)  # 突出显示第二部分

# 创建图表
plt.figure(figsize=(8, 8))

# 绘制饼图
plt.pie(sizes, explode=explode, labels=labels, colors=colors,
        autopct='%1.1f%%', shadow=True, startangle=90)

# 设置饼图为正圆形
plt.axis('equal')

# 添加标题
plt.title('饼图示例', fontsize=15)

# 显示图表
print("显示饼图示例图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# 6. 箱线图
print("绘制箱线图示例")

# 准备数据
np.random.seed(42)
data1 = np.random.normal(100, 10, 200)
data2 = np.random.normal(90, 20, 200)
data3 = np.random.normal(80, 15, 200)
data4 = np.random.normal(70, 5, 200)
data = [data1, data2, data3, data4]

# 创建图表
plt.figure(figsize=(10, 6))

# 绘制箱线图
boxplot = plt.boxplot(data, labels=['数据集1', '数据集2', '数据集3', '数据集4'],
                      patch_artist=True, showmeans=True)

# 自定义箱线图的颜色
colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']
for patch, color in zip(boxplot['boxes'], colors):
    patch.set_facecolor(color)

# 添加装饰
plt.title('箱线图示例', fontsize=15)
plt.xlabel('数据集', fontsize=12)
plt.ylabel('数值', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7, axis='y')

# 显示图表
print("显示箱线图示例图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# =============== 子图布局 ===============
print("=" * 50)
print("子图布局")
print("=" * 50)

# 准备数据
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.tan(x)
y4 = np.exp(x/10)

# 创建画布和子图
fig, axes = plt.subplots(2, 2, figsize=(12, 10))  # 创建2x2的子图布局

# 在第一个子图中绘制折线图
axes[0, 0].plot(x, y1, 'r-')
axes[0, 0].set_title('正弦函数')
axes[0, 0].set_xlabel('x轴')
axes[0, 0].set_ylabel('y轴')
axes[0, 0].grid(True)

# 在第二个子图中绘制折线图
axes[0, 1].plot(x, y2, 'b-')
axes[0, 1].set_title('余弦函数')
axes[0, 1].set_xlabel('x轴')
axes[0, 1].set_ylabel('y轴')
axes[0, 1].grid(True)

# 在第三个子图中绘制折线图
axes[1, 0].plot(x, y3, 'g-')
axes[1, 0].set_title('正切函数')
axes[1, 0].set_xlabel('x轴')
axes[1, 0].set_ylabel('y轴')
axes[1, 0].set_ylim(-10, 10)  # 设置y轴范围，避免无穷大值
axes[1, 0].grid(True)

# 在第四个子图中绘制折线图
axes[1, 1].plot(x, y4, 'm-')
axes[1, 1].set_title('指数函数')
axes[1, 1].set_xlabel('x轴')
axes[1, 1].set_ylabel('y轴')
axes[1, 1].grid(True)

# 添加总标题
fig.suptitle('不同函数的图像', fontsize=16)

# 调整子图之间的间距
plt.tight_layout(rect=[0, 0, 1, 0.96])  # rect参数用于调整总标题的位置

# 显示图表
print("显示子图布局示例图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# =============== 图表样式和自定义 ===============
print("=" * 50)
print("图表样式和自定义")
print("=" * 50)

# 1. 使用预定义样式
print("使用预定义样式")

# 查看所有可用的样式
print("可用的预定义样式:", plt.style.available)

# 使用预定义样式
plt.style.use('seaborn-v0_8-whitegrid')

# 准备数据
x = np.linspace(0, 10, 100)
y = np.sin(x)

# 创建图表
plt.figure(figsize=(10, 6))
plt.plot(x, y)
plt.title('使用预定义样式的图表')
plt.xlabel('x轴')
plt.ylabel('y轴')

print("显示使用预定义样式的图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# 恢复默认样式
plt.style.use('default')

# 2. 自定义颜色和线条
print("自定义颜色和线条")

# 准备数据
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# 创建图表
plt.figure(figsize=(10, 6))

# 自定义线条样式
plt.plot(x, y1, color='red', linestyle='-', linewidth=2, marker='o', markersize=5, markevery=10, label='sin(x)')
plt.plot(x, y2, color='#0066cc', linestyle='--', linewidth=2, marker='s', markersize=5, markevery=10, label='cos(x)')

# 添加装饰
plt.title('自定义颜色和线条', fontsize=15)
plt.xlabel('x轴', fontsize=12)
plt.ylabel('y轴', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=12)

print("显示自定义颜色和线条的图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# 3. 添加文本和注释
print("添加文本和注释")

# 准备数据
x = np.linspace(0, 10, 100)
y = np.sin(x)

# 创建图表
plt.figure(figsize=(10, 6))
plt.plot(x, y)

# 添加文本
plt.text(5, 0.8, '这是一段文本', fontsize=12, ha='center')

# 添加注释
plt.annotate('最大值', xy=(np.pi/2, 1), xytext=(np.pi/2+1, 1.2),
             arrowprops=dict(facecolor='black', shrink=0.05, width=1.5),
             fontsize=12)

plt.annotate('最小值', xy=(3*np.pi/2, -1), xytext=(3*np.pi/2+1, -1.2),
             arrowprops=dict(facecolor='black', shrink=0.05, width=1.5),
             fontsize=12)

# 添加装饰
plt.title('添加文本和注释', fontsize=15)
plt.xlabel('x轴', fontsize=12)
plt.ylabel('y轴', fontsize=12)
plt.grid(True)

print("显示添加文本和注释的图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# 4. 自定义刻度和刻度标签
print("自定义刻度和刻度标签")

# 准备数据
x = np.linspace(0, 10, 100)
y = np.sin(x)

# 创建图表
plt.figure(figsize=(10, 6))
plt.plot(x, y)

# 获取当前坐标轴
ax = plt.gca()

# 自定义x轴刻度
from matplotlib.ticker import MultipleLocator, FormatStrFormatter
ax.xaxis.set_major_locator(MultipleLocator(2))  # 主刻度间隔为2
ax.xaxis.set_minor_locator(MultipleLocator(0.5))  # 次刻度间隔为0.5
ax.xaxis.set_major_formatter(FormatStrFormatter('%.1f'))  # 主刻度标签格式

# 自定义y轴刻度
ax.yaxis.set_major_locator(MultipleLocator(0.5))  # 主刻度间隔为0.5
ax.yaxis.set_minor_locator(MultipleLocator(0.1))  # 次刻度间隔为0.1

# 自定义刻度标签字体
for tick in ax.xaxis.get_major_ticks():
    tick.label1.set_fontsize(12)
    tick.label1.set_color('blue')

# 添加装饰
plt.title('自定义刻度和刻度标签', fontsize=15)
plt.xlabel('x轴', fontsize=12)
plt.ylabel('y轴', fontsize=12)
plt.grid(True, which='both', linestyle='--', alpha=0.7)

print("显示自定义刻度和刻度标签的图表")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# 5. 结合Pandas数据创建图表
print("=" * 50)
print("结合Pandas数据创建图表")
print("=" * 50)

# 导入Pandas
import pandas as pd

# 创建一个简单的DataFrame
data = {
    '月份': ['1月', '2月', '3月', '4月', '5月', '6月'],
    '销售额': [1500, 2100, 1800, 2400, 2700, 3200],
    '利润': [500, 700, 600, 800, 900, 1100]
}
df = pd.DataFrame(data)

# 创建折线图
plt.figure(figsize=(10, 6))
plt.plot(df['月份'], df['销售额'], marker='o', linewidth=2, label='销售额')
plt.plot(df['月份'], df['利润'], marker='s', linewidth=2, label='利润')
plt.title('月度销售和利润趋势', fontsize=15)
plt.xlabel('月份', fontsize=12)
plt.ylabel('金额', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=12)

print("显示结合Pandas数据的折线图")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

# 创建柱状图
plt.figure(figsize=(10, 6))
width = 0.35
x = np.arange(len(df))
plt.bar(x - width/2, df['销售额'], width, label='销售额')
plt.bar(x + width/2, df['利润'], width, label='利润')
plt.title('月度销售和利润对比', fontsize=15)
plt.xlabel('月份', fontsize=12)
plt.ylabel('金额', fontsize=12)
plt.xticks(x, df['月份'])
plt.grid(True, linestyle='--', alpha=0.7, axis='y')
plt.legend(fontsize=12)

print("显示结合Pandas数据的柱状图")
# plt.show()  # 实际运行时取消注释
plt.close()  # 关闭图表，避免显示

print("=" * 50)
print("Matplotlib基础操作示例完成")
print("=" * 50)
print("提示：取消注释代码中的plt.show()语句以查看图表")