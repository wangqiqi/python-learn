# Seaborn模块基础练习

> 本练习旨在帮助你熟悉Seaborn的基本绘图功能和样式设置，通过实践巩固所学知识。Seaborn是基于Matplotlib的高级数据可视化库，能让你的图表更加美观和专业！

## 一、基础练习

### 1.1 安装和基本设置

**任务：**
- 安装Seaborn库
- 导入Seaborn及其相关库
- 设置中文字体显示
- 尝试设置不同的Seaborn风格

**提示：**
- 使用`pip install seaborn`安装库
- 使用`plt.rcParams`设置中文显示
- 使用`sns.set_style()`设置绘图风格

**参考答案：**
```python
# 安装Seaborn（在命令行执行）
# pip install seaborn

# 导入库
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 查看可用风格
print("可用的Seaborn风格：", sns.available_styles)

# 设置不同风格并查看效果
sns.set_style("whitegrid")
# 绘制一个简单图表查看效果
plt.plot([1, 2, 3], [4, 5, 6])
plt.title('测试图表')
plt.show()
```

### 1.2 创建基本散点图

**任务：**
- 生成一组随机数据
- 使用Seaborn创建散点图
- 按照数据类别为散点着色
- 添加合适的标题和标签

**提示：**
- 使用`np.random.randn()`生成随机数据
- 使用`sns.scatterplot()`创建散点图
- 使用`hue`参数按类别着色

**参考答案：**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成数据
np.random.seed(42)
data = {
    'x': np.random.randn(100),
    'y': np.random.randn(100) * 2 + np.random.randn(100),
    'category': np.random.choice(['A', 'B', 'C'], size=100)
}
df = pd.DataFrame(data)

# 创建散点图
plt.figure(figsize=(8, 6))
sns.scatterplot(x='x', y='y', hue='category', data=df)
plt.title('按类别着色的散点图')
plt.xlabel('x值')
plt.ylabel('y值')
plt.show()
```

### 1.3 创建线图

**任务：**
- 生成一组时间序列数据
- 使用Seaborn创建线图
- 添加多条线并使用不同颜色区分
- 添加图例和标签

**提示：**
- 使用`pd.date_range()`生成日期数据
- 使用`sns.lineplot()`创建线图
- 使用`hue`参数区分不同组的数据

**参考答案：**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成时间序列数据
dates = pd.date_range('2023-01-01', periods=100)
group_data = pd.DataFrame({
    'date': np.tile(dates, 3),
    'value': np.random.randn(300).cumsum() + np.repeat([0, 10, -10], 100),
    'group': np.repeat(['Group A', 'Group B', 'Group C'], 100)
})

# 创建线图
plt.figure(figsize=(10, 6))
sns.lineplot(x='date', y='value', hue='group', data=group_data)
plt.title('多组数据的线图')
plt.xlabel('日期')
plt.ylabel('数值')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

## 二、进阶练习

### 2.1 分布型图表

**任务：**
- 生成服从正态分布的随机数据
- 使用Seaborn创建直方图，并添加核密度估计曲线
- 按类别分组显示多个分布
- 使用箱线图展示数据分布特征

**提示：**
- 使用`np.random.normal()`生成正态分布数据
- 使用`sns.histplot()`创建直方图，设置`kde=True`添加密度曲线
- 使用`sns.boxplot()`创建箱线图

**参考答案：**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成数据
dist_group_data = pd.DataFrame({
    'value': np.concatenate([np.random.normal(0, 1, 500), 
                            np.random.normal(2, 1, 500)]),
    'category': np.repeat(['A', 'B'], 500)
})

# 创建带KDE的直方图
plt.figure(figsize=(8, 6))
sns.histplot(x='value', hue='category', data=dist_group_data, kde=True)
plt.title('按类别分组的直方图（带KDE）')
plt.xlabel('数值')
plt.ylabel('频率')
plt.show()

# 创建箱线图
plt.figure(figsize=(8, 6))
sns.boxplot(x='category', y='value', data=dist_group_data)
sns.stripplot(x='category', y='value', data=dist_group_data, color='black', size=3, jitter=True)
plt.title('带散点的箱线图')
plt.xlabel('类别')
plt.ylabel('数值')
plt.show()
```

### 2.2 分类数据可视化

**任务：**
- 创建一组分类数据
- 使用Seaborn创建柱状图展示各类别的数值
- 创建计数图展示各类别的数量分布
- 尝试水平显示柱状图

**提示：**
- 使用`pd.DataFrame()`创建分类数据
- 使用`sns.barplot()`创建柱状图
- 使用`sns.countplot()`创建计数图
- 交换`x`和`y`参数创建水平柱状图

**参考答案：**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 创建柱状图数据
bar_data = pd.DataFrame({
    'category': ['产品A', '产品B', '产品C', '产品D'],
    'value': [150, 230, 180, 310],
    'group': ['X', 'X', 'Y', 'Y']
})

# 创建基本柱状图
plt.figure(figsize=(8, 6))
sns.barplot(x='category', y='value', data=bar_data)
plt.title('产品销售额柱状图')
plt.xlabel('产品类别')
plt.ylabel('销售额（元）')
plt.show()

# 创建水平柱状图
plt.figure(figsize=(8, 6))
sns.barplot(x='value', y='category', data=bar_data)
plt.title('水平柱状图')
plt.xlabel('销售额（元）')
plt.ylabel('产品类别')
plt.show()

# 创建计数图数据
count_data = pd.DataFrame({
    'category': np.random.choice(['A', 'B', 'C', 'D'], size=200),
    'group': np.random.choice(['X', 'Y'], size=200)
})

# 创建分组计数图
plt.figure(figsize=(8, 6))
sns.countplot(x='category', hue='group', data=count_data)
plt.title('分组计数图')
plt.xlabel('类别')
plt.ylabel('数量')
plt.show()
```

### 2.3 热力图和相关性分析

**任务：**
- 创建一个相关系数矩阵
- 使用Seaborn创建热力图展示相关性
- 添加数值标注使图表更直观
- 尝试使用不同的颜色映射

**提示：**
- 使用`np.random.rand()`生成随机矩阵
- 使用`sns.heatmap()`创建热力图
- 使用`annot=True`添加数值标注
- 使用`cmap`参数设置颜色映射

**参考答案：**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 创建相关系数矩阵
np.random.seed(42)
corr_matrix = np.random.rand(5, 5) * 2 - 1  # 生成范围在[-1, 1]的随机矩阵
corr_matrix = (corr_matrix + corr_matrix.T) / 2  # 确保对称性
np.fill_diagonal(corr_matrix, 1)  # 设置对角线为1

# 创建DataFrame格式的相关系数矩阵
corr_df = pd.DataFrame(corr_matrix, 
                      columns=[f'变量{i}' for i in range(1, 6)],
                      index=[f'变量{i}' for i in range(1, 6)])

# 创建热力图
plt.figure(figsize=(8, 6))
sns.heatmap(corr_df, annot=True, cmap='coolwarm', square=True, linewidths=.5)
plt.title('变量相关性热力图')
plt.show()

# 尝试不同的颜色映射
plt.figure(figsize=(8, 6))
sns.heatmap(corr_df, annot=True, cmap='viridis', square=True, linewidths=.5)
plt.title('使用viridis色系的热力图')
plt.show()
```

## 三、实战挑战

### 3.1 多子图布局设计

**任务：**
- 创建一个2x2的子图布局
- 在每个子图中绘制不同类型的Seaborn图表
- 确保整体布局美观，标题和标签清晰
- 添加总标题

**要求：**
- 自行创建模拟数据
- 每个子图使用不同的图表类型（散点图、线图、直方图、箱线图等）
- 合理设置图表大小和间距
- 添加中文标题和标签

### 3.2 学生成绩数据分析

**任务：**
- 创建一个包含学生各科成绩的数据集
- 使用Seaborn进行以下可视化分析：
  - 各科成绩分布箱线图
  - 数学和语文成绩的散点图（带回归拟合）
  - 不同性别的成绩对比柱状图
  - 成绩相关性热力图
- 从可视化结果中得出至少3个有意义的结论

**数据字段参考：**
- `name`：学生姓名
- `gender`：性别
- `math`：数学成绩
- `chinese`：语文成绩
- `english`：英语成绩
- `physics`：物理成绩
- `chemistry`：化学成绩

### 3.3 天气数据分析与可视化

**任务：**
- 创建一个包含天气数据的数据集
- 使用Seaborn进行以下可视化：
  - 温度和湿度的关系散点图
  - 不同天气类型的温度分布小提琴图
  - 月度降雨量柱状图
  - 温度变化趋势线图
- 自定义图表样式，使整体美观专业

**数据字段参考：**
- `date`：日期
- `temperature`：温度
- `humidity`：湿度
- `rainfall`：降雨量
- `weather_type`：天气类型（晴、多云、雨等）
- `wind_speed`：风速

## 四、学习建议

1. **熟悉Seaborn的核心API**：重点掌握`sns.scatterplot()`, `sns.lineplot()`, `sns.histplot()`, `sns.boxplot()`, `sns.barplot()`, `sns.heatmap()`等核心函数的用法。

2. **理解Seaborn与Pandas的结合**：Seaborn设计为与Pandas数据框紧密配合，学会如何高效地使用Pandas数据进行可视化。

3. **掌握样式设置技巧**：学习使用`sns.set_style()`, `sns.set_palette()`等函数自定义图表样式，提升图表美观度。

4. **实践中学习**：通过实际数据可视化项目练习Seaborn的各种功能，尝试不同图表类型和组合。

5. **查看官方文档和示例**：Seaborn官网提供了丰富的示例和文档，是学习的重要资源。

6. **探索高级功能**：掌握基础后，可以学习Seaborn的高级功能，如`FacetGrid`、自定义主题等。

通过不断练习和探索，你将能够熟练使用Seaborn创建专业、美观的数据可视化图表，为数据分析工作增添亮点！