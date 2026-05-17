# Matplotlib模块基础练习

> 本练习旨在帮助你熟悉Matplotlib的基本绘图功能和自定义选项，通过实践巩固所学知识。

## 一、基础练习

### 1.1 绘制简单折线图

**任务：**
- 创建一个包含100个数据点的正弦函数图像
- 设置图表标题为"正弦函数图像"
- 添加x轴和y轴标签
- 添加网格线
- 添加图例

**提示：**
- 使用`numpy.linspace()`生成x轴数据
- 使用`numpy.sin()`计算y轴数据

**参考答案：**
```python
import matplotlib.pyplot as plt
import numpy as np

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成数据
x = np.linspace(0, 10, 100)
y = np.sin(x)

# 创建图表
plt.figure(figsize=(8, 6))
plt.plot(x, y, label='sin(x)')

# 添加装饰
plt.title('正弦函数图像')
plt.xlabel('x轴')
plt.ylabel('y轴')
plt.grid(True)
plt.legend()

# 显示图表
plt.show()
```

### 1.2 绘制散点图

**任务：**
- 生成100个随机数据点，使y值与x值大致呈线性关系但带有一些噪声
- 创建散点图，并用不同的颜色和大小表示数据点
- 添加颜色条

**提示：**
- 使用`numpy.random.randn()`生成随机数据
- 使用`plt.scatter()`的`c`和`s`参数设置颜色和大小

**参考答案：**
```python
import matplotlib.pyplot as plt
import numpy as np

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成数据
np.random.seed(42)
x = np.random.randn(100)
y = x * 2 + np.random.randn(100) * 0.5
colors = np.random.rand(100)
sizes = np.abs(y) * 30

# 创建散点图
plt.figure(figsize=(10, 6))
scatter = plt.scatter(x, y, c=colors, s=sizes, alpha=0.7, cmap='viridis')

# 添加装饰
plt.title('散点图示例')
plt.xlabel('x值')
plt.ylabel('y值')
plt.grid(True)
plt.colorbar(scatter, label='颜色值')

# 显示图表
plt.show()
```

### 1.3 绘制柱状图

**任务：**
- 创建一个显示不同类别的销售数据的柱状图
- 在柱状图上显示具体数值
- 设置合理的标题、坐标轴标签和图例

**提示：**
- 使用`plt.bar()`创建柱状图
- 使用循环在每个柱子上添加数值标签

**参考答案：**
```python
import matplotlib.pyplot as plt
import numpy as np

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 准备数据
categories = ['产品A', '产品B', '产品C', '产品D', '产品E']
values = [230, 450, 370, 190, 310]

# 创建柱状图
plt.figure(figsize=(10, 6))
bars = plt.bar(categories, values, color='skyblue')

# 添加数值标签
def add_labels(bars):
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 5,
                '%d' % int(height), ha='center', va='bottom')

add_labels(bars)

# 添加装饰
plt.title('产品销售数据')
plt.xlabel('产品类别')
plt.ylabel('销售额（元）')
plt.grid(True, linestyle='--', alpha=0.7, axis='y')

# 显示图表
plt.show()
```

## 二、进阶练习

### 2.1 子图布局

**任务：**
- 创建一个2x2的子图布局
- 在每个子图中绘制不同的函数图像（sin, cos, tan, exp）
- 为每个子图添加标题和坐标轴标签
- 添加整体标题

**提示：**
- 使用`plt.subplots()`创建子图布局
- 使用索引访问每个子图（如`axes[0, 0]`）
- 使用`plt.tight_layout()`调整子图间距

**参考答案：**
```python
import matplotlib.pyplot as plt
import numpy as np

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成数据
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.tan(x)
y4 = np.exp(x/10)

# 创建子图布局
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# 绘制每个子图
axes[0, 0].plot(x, y1, 'r-')
axes[0, 0].set_title('正弦函数')
axes[0, 0].set_xlabel('x轴')
axes[0, 0].set_ylabel('y轴')
axes[0, 0].grid(True)

axes[0, 1].plot(x, y2, 'b-')
axes[0, 1].set_title('余弦函数')
axes[0, 1].set_xlabel('x轴')
axes[0, 1].set_ylabel('y轴')
axes[0, 1].grid(True)

axes[1, 0].plot(x, y3, 'g-')
axes[1, 0].set_title('正切函数')
axes[1, 0].set_xlabel('x轴')
axes[1, 0].set_ylabel('y轴')
axes[1, 0].set_ylim(-10, 10)  # 限制y轴范围
axes[1, 0].grid(True)

axes[1, 1].plot(x, y4, 'm-')
axes[1, 1].set_title('指数函数')
axes[1, 1].set_xlabel('x轴')
axes[1, 1].set_ylabel('y轴')
axes[1, 1].grid(True)

# 添加总标题和调整布局
fig.suptitle('不同函数图像对比', fontsize=16)
plt.tight_layout(rect=[0, 0, 1, 0.96])

# 显示图表
plt.show()
```

### 2.2 自定义图表样式

**任务：**
- 绘制一个折线图，自定义线条颜色、样式、宽度和标记
- 添加文本注释，指向图中的重要点
- 自定义刻度和刻度标签格式
- 保存图表为PNG文件

**提示：**
- 使用`plt.plot()`的参数自定义线条样式
- 使用`plt.annotate()`添加注释
- 使用`ax.xaxis.set_major_locator()`自定义刻度
- 使用`plt.savefig()`保存图表

**参考答案：**
```python
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator, FormatStrFormatter

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成数据
x = np.linspace(0, 10, 100)
y = np.sin(x)

# 创建图表
plt.figure(figsize=(10, 6))
plt.plot(x, y, color='#FF5733', linestyle='-', linewidth=2, 
         marker='o', markersize=6, markevery=5, label='sin(x)')

# 添加注释
plt.annotate('最大值', xy=(np.pi/2, 1), xytext=(np.pi/2+1, 1.2),
             arrowprops=dict(facecolor='black', shrink=0.05, width=1.5),
             fontsize=12)

# 自定义刻度
ax = plt.gca()
ax.xaxis.set_major_locator(MultipleLocator(2))
ax.xaxis.set_minor_locator(MultipleLocator(0.5))
ax.xaxis.set_major_formatter(FormatStrFormatter('%.1f'))

# 添加装饰
plt.title('自定义样式的正弦函数图像', fontsize=15)
plt.xlabel('x轴', fontsize=12)
plt.ylabel('y轴', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7, which='both')
plt.legend(fontsize=12)

# 保存图表
plt.savefig('custom_sin_plot.png', dpi=300, bbox_inches='tight')

# 显示图表
plt.show()
```

### 2.3 结合Pandas数据创建图表

**任务：**
- 创建一个包含多个月份数据的Pandas DataFrame
- 使用DataFrame数据绘制折线图和柱状图
- 设置合适的标题、标签和图例

**提示：**
- 使用`pd.DataFrame()`创建数据框
- 直接使用DataFrame的列数据绘制图表

**参考答案：**
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 创建DataFrame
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
plt.ylabel('金额（元）', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=12)

# 显示图表
plt.show()

# 创建柱状图
plt.figure(figsize=(10, 6))
width = 0.35
x = np.arange(len(df))
plt.bar(x - width/2, df['销售额'], width, label='销售额')
plt.bar(x + width/2, df['利润'], width, label='利润')
plt.title('月度销售和利润对比', fontsize=15)
plt.xlabel('月份', fontsize=12)
plt.ylabel('金额（元）', fontsize=12)
plt.xticks(x, df['月份'])
plt.grid(True, linestyle='--', alpha=0.7, axis='y')
plt.legend(fontsize=12)

# 显示图表
plt.show()
```

## 三、实战挑战

### 3.1 天气数据可视化

**任务：**
- 创建一个表示一周天气情况的数据集（包括最高温度、最低温度、降水量）
- 使用子图绘制以下内容：
  - 折线图显示最高和最低温度变化
  - 柱状图显示每日降水量
  - 饼图显示不同天气类型（晴、多云、雨）的分布
- 确保所有图表都有合适的标题、标签和图例

**要求：**
- 自行创建模拟数据
- 合理布局子图
- 自定义图表样式使其美观
- 保存最终的完整图表

### 3.2 股票数据分析

**任务：**
- 创建模拟的股票价格数据（包含开盘价、收盘价、最高价、最低价）
- 绘制K线图（蜡烛图）表示股票价格变化
- 添加成交量柱状图
- 添加移动平均线
- 自定义图表样式

**提示：**
- K线图可以使用矩形来表示开盘价和收盘价的差异
- 移动平均线可以使用`numpy.convolve()`计算
- 使用子图将价格图和成交量图垂直排列

### 3.3 销售数据仪表盘

**任务：**
- 创建一个综合的销售数据仪表盘
- 包含以下图表：
  - 销售趋势折线图
  - 不同类别产品的销售比例饼图
  - 区域销售柱状图
  - 销售和利润的散点图
- 添加整体标题和子图标题
- 确保整体布局美观且信息清晰

**要求：**
- 使用合理的模拟数据
- 应用合适的颜色和样式
- 确保中文字体正常显示
- 保存完成的仪表盘为高清图片

## 四、学习建议

1. **动手实践是关键**：Matplotlib的学习需要大量实践，尝试修改示例代码中的参数，观察效果变化。

2. **查阅官方文档**：遇到问题时，优先查阅Matplotlib的官方文档，那里有最详细的说明和更多示例。

3. **组合使用多种图表类型**：在实际数据分析中，通常需要组合使用多种图表类型来全面展示数据特征。

4. **注意图表的可读性**：始终确保你的图表有清晰的标题、坐标轴标签和图例，便于他人理解。

5. **探索不同的样式**：Matplotlib提供了多种预定义样式，可以通过`plt.style.available`查看并尝试使用。

6. **学习更多高级功能**：掌握基础后，可以进一步学习3D绘图、动画、交互式图表等高级功能。

通过不断练习和探索，你将能够熟练运用Matplotlib创建各种专业、美观的数据可视化图表！