# Seaborn模块基础

## 🌸 为什么要学习Seaborn？

你是否曾为Matplotlib的图表不够美观而烦恼？是否觉得调整图表样式需要写太多代码？

**Seaborn**就是为了解决这些问题而生的！它是基于Matplotlib的高级数据可视化库，提供了更简洁的API和更美观的默认样式。有了Seaborn，你可以用更少的代码创建更专业、更具吸引力的图表！

## 🎯 学习目标

通过本节课的学习，你将能够：
- 了解Seaborn与Matplotlib的关系和优势
- 掌握Seaborn的基本绘图函数和风格设置
- 学会使用Seaborn绘制常见的统计图表
- 能够结合Pandas数据框进行数据可视化
- 了解如何自定义Seaborn图表样式

## 📦 安装与导入

安装Seaborn非常简单：

```python
# 使用pip安装
pip install seaborn

# 或者使用conda安装
conda install seaborn
```

导入Seaborn和其他必要的库：

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False
```

## 🎨 Seaborn的风格设置

Seaborn提供了多种预设的绘图风格，可以通过`set()`函数快速设置：

```python
# 设置默认风格
sns.set()

# 查看所有可用风格
print(sns.available_styles)

# 设置特定风格
sns.set_style("whitegrid")  # 白色背景带网格
# 或者
sns.set_style("dark")  # 深色背景
# 或者
sns.set_style("ticks")  # 带刻度标记的风格
```

除了整体风格，还可以设置颜色主题：

```python
# 查看所有可用颜色主题
print(sns.color_palette())

# 设置特定颜色主题
sns.set_palette("husl")  # 使用husl颜色空间
# 或者
sns.set_palette("Blues")  # 使用蓝色渐变
# 或者
sns.set_palette(["#FF5733", "#33A8FF", "#33FF57", "#D433FF"])  # 自定义颜色列表
```

## 📊 Seaborn核心绘图函数

### 1. 关系型图表

关系型图表用于展示变量之间的关系，Seaborn提供了几种常用的关系型图表：

#### 散点图（Scatter Plot）

```python
# 生成示例数据
np.random.seed(42)
data = {
    'x': np.random.randn(100),
    'y': np.random.randn(100) * 2 + np.random.randn(100),
    'category': np.random.choice(['A', 'B', 'C'], size=100)
}
df = pd.DataFrame(data)

# 创建基本散点图
sns.scatterplot(x='x', y='y', data=df)
plt.title('基本散点图')
plt.show()

# 按类别着色的散点图
sns.scatterplot(x='x', y='y', hue='category', data=df)
plt.title('按类别着色的散点图')
plt.show()

# 添加大小和样式变化的散点图
sns.scatterplot(x='x', y='y', hue='category', size='x', style='category', data=df)
plt.title('带有大小和样式变化的散点图')
plt.show()
```

#### 线图（Line Plot）

```python
# 生成示例时间序列数据
dates = pd.date_range('2023-01-01', periods=100)
values = np.random.randn(100).cumsum()
line_data = pd.DataFrame({'date': dates, 'value': values})

# 创建基本线图
sns.lineplot(x='date', y='value', data=line_data)
plt.title('基本线图')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 分组线图
group_data = pd.DataFrame({
    'date': np.tile(dates, 3),
    'value': np.random.randn(300).cumsum() + np.repeat([0, 10, -10], 100),
    'group': np.repeat(['Group A', 'Group B', 'Group C'], 100)
})

sns.lineplot(x='date', y='value', hue='group', data=group_data)
plt.title('分组线图')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

### 2. 分布型图表

分布型图表用于展示数据的分布情况：

#### 直方图（Histogram）

```python
# 生成正态分布数据
dist_data = np.random.normal(0, 1, 1000)

# 创建基本直方图
sns.histplot(dist_data)
plt.title('基本直方图')
plt.show()

# 添加核密度估计（KDE）
sns.histplot(dist_data, kde=True)
plt.title('带KDE的直方图')
plt.show()

# 按类别分组的直方图
dist_group_data = pd.DataFrame({
    'value': np.concatenate([np.random.normal(0, 1, 500), np.random.normal(2, 1, 500)]),
    'category': np.repeat(['A', 'B'], 500)
})

sns.histplot(x='value', hue='category', data=dist_group_data, kde=True)
plt.title('按类别分组的直方图')
plt.show()
```

#### 核密度估计图（KDE Plot）

```python
# 创建KDE图
sns.kdeplot(dist_data)
plt.title('基本KDE图')
plt.show()

# 带阴影的KDE图
sns.kdeplot(dist_data, fill=True)
plt.title('带阴影的KDE图')
plt.show()

# 按类别分组的KDE图
sns.kdeplot(x='value', hue='category', fill=True, data=dist_group_data)
plt.title('按类别分组的KDE图')
plt.show()
```

#### 箱线图（Box Plot）

```python
# 创建箱线图
box_data = pd.DataFrame({
    'group': np.repeat(['A', 'B', 'C', 'D'], 50),
    'value': np.concatenate([np.random.normal(i, 1, 50) for i in range(4)])
})

sns.boxplot(x='group', y='value', data=box_data)
plt.title('基本箱线图')
plt.show()

# 带散点的箱线图
sns.boxplot(x='group', y='value', data=box_data)
sns.stripplot(x='group', y='value', data=box_data, color='black', size=3, jitter=True)
plt.title('带散点的箱线图')
plt.show()
```

### 3. 分类图表

分类图表用于展示分类数据的分布和比较：

#### 柱状图（Bar Plot）

```python
# 生成分类数据
bar_data = pd.DataFrame({
    'category': ['A', 'B', 'C', 'D'],
    'value': [10, 25, 15, 30],
    'group': ['X', 'X', 'Y', 'Y']
})

# 创建基本柱状图
sns.barplot(x='category', y='value', data=bar_data)
plt.title('基本柱状图')
plt.show()

# 按分组的柱状图
sns.barplot(x='category', y='value', hue='group', data=bar_data)
plt.title('按分组的柱状图')
plt.show()

# 水平柱状图
sns.barplot(x='value', y='category', data=bar_data)
plt.title('水平柱状图')
plt.show()
```

#### 计数图（Count Plot）

```python
# 创建计数图
count_data = pd.DataFrame({
    'category': np.random.choice(['A', 'B', 'C', 'D'], size=200)
})

sns.countplot(x='category', data=count_data)
plt.title('基本计数图')
plt.show()

# 按分组的计数图
count_group_data = pd.DataFrame({
    'category': np.random.choice(['A', 'B', 'C', 'D'], size=200),
    'group': np.random.choice(['X', 'Y'], size=200)
})

sns.countplot(x='category', hue='group', data=count_group_data)
plt.title('按分组的计数图')
plt.show()
```

### 4. 矩阵型图表

矩阵型图表用于展示矩阵数据或相关性：

#### 热力图（Heatmap）

```python
# 创建相关系数矩阵
corr_matrix = np.random.rand(5, 5) * 2 - 1  # 生成范围在[-1, 1]的随机矩阵
corr_matrix = (corr_matrix + corr_matrix.T) / 2  # 确保对称性
np.fill_diagonal(corr_matrix, 1)  # 设置对角线为1

# 创建热力图
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', square=True)
plt.title('相关性热力图')
plt.show()

# 使用Pandas数据框创建热力图
corr_df = pd.DataFrame(corr_matrix, columns=[f'Var {i}' for i in range(1, 6)],
                       index=[f'Var {i}' for i in range(1, 6)])

sns.heatmap(corr_df, annot=True, cmap='viridis', linewidths=.5)
plt.title('使用数据框的热力图')
plt.show()
```

#### 聚类热力图（Clustermap）

```python
# 创建聚类热力图
sns.clustermap(corr_df, annot=True, cmap='viridis')
plt.title('聚类热力图')
plt.show()
```

## 🤝 组合使用Seaborn和Matplotlib

Seaborn是基于Matplotlib的，因此它们可以很好地结合使用：

```python
# 创建子图
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# 在第一个子图中绘制Seaborn图表
sns.scatterplot(x='x', y='y', hue='category', data=df, ax=axes[0, 0])
axes[0, 0].set_title('散点图')

# 在第二个子图中绘制Seaborn图表
sns.histplot(dist_data, kde=True, ax=axes[0, 1])
axes[0, 1].set_title('直方图')

# 在第三个子图中绘制Seaborn图表
sns.boxplot(x='group', y='value', data=box_data, ax=axes[1, 0])
axes[1, 0].set_title('箱线图')

# 在第四个子图中绘制Seaborn图表
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', ax=axes[1, 1])
axes[1, 1].set_title('热力图')

# 调整布局
plt.tight_layout()
plt.show()
```

## 🛠️ Seaborn实用功能

### 1. 处理缺失数据

```python
# 创建包含缺失值的数据
missing_data = pd.DataFrame({
    'A': np.random.randn(100),
    'B': np.random.randn(100),
    'C': np.random.randn(100)
})
# 随机设置一些缺失值
missing_data.loc[missing_data.sample(frac=0.1).index, 'A'] = np.nan
missing_data.loc[missing_data.sample(frac=0.2).index, 'B'] = np.nan

# 使用Seaborn的heatmap可视化缺失值
sns.heatmap(missing_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
plt.title('缺失值可视化')
plt.show()
```

### 2. 回归分析和可视化

```python
# 创建带回归拟合的散点图
sns.regplot(x='x', y='y', data=df)
plt.title('带回归拟合的散点图')
plt.show()

# 分组回归图
sns.lmplot(x='x', y='y', hue='category', data=df)
plt.title('分组回归图')
plt.tight_layout()
plt.show()
```

### 3. 多变量关系可视化

```python
# 使用pairplot可视化多个变量之间的关系
small_df = df.sample(50)  # 取部分数据以加快速度
sns.pairplot(small_df, hue='category')
plt.suptitle('多变量关系可视化', y=1.02)
plt.tight_layout()
plt.show()
```

## 🎭 自定义Seaborn图表

### 1. 自定义颜色

```python
# 使用自定义颜色
sns.scatterplot(x='x', y='y', data=df, color='#FF5733')
plt.title('自定义颜色的散点图')
plt.show()

# 使用调色板
sns.scatterplot(x='x', y='y', hue='category', data=df, palette='Set2')
plt.title('使用调色板的散点图')
plt.show()

# 使用自定义调色板
custom_palette = {'A': '#FF5733', 'B': '#33A8FF', 'C': '#33FF57'}
sns.scatterplot(x='x', y='y', hue='category', data=df, palette=custom_palette)
plt.title('使用自定义调色板的散点图')
plt.show()
```

### 2. 调整图表元素

```python
# 创建图表并调整元素
ax = sns.barplot(x='category', y='value', data=bar_data)

# 调整标题和标签
ax.set_title('调整后的柱状图', fontsize=15)
ax.set_xlabel('类别', fontsize=12)
ax.set_ylabel('数值', fontsize=12)

# 调整刻度标签
ax.tick_params(axis='x', labelsize=11, rotation=45)
ax.tick_params(axis='y', labelsize=11)

# 添加网格线
ax.grid(True, linestyle='--', alpha=0.7, axis='y')

# 调整布局
plt.tight_layout()
plt.show()
```

### 3. 添加注释

```python
# 创建图表
ax = sns.lineplot(x='date', y='value', data=line_data)

# 添加注释
max_point = line_data.loc[line_data['value'].idxmax()]
plt.annotate('最大值', xy=(max_point['date'], max_point['value']),
             xytext=(max_point['date'] + pd.Timedelta(days=10), max_point['value'] + 5),
             arrowprops=dict(facecolor='black', shrink=0.05, width=1.5),
             fontsize=12)

# 设置标题和标签
plt.title('带注释的线图')
plt.xlabel('日期')
plt.ylabel('数值')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

## 🎯 实战练习：数据分析与可视化综合案例

### 案例：电商销售数据分析

假设我们有一份电商销售数据，包含以下字段：
- `date`：销售日期
- `product_category`：产品类别
- `sales_amount`：销售额
- `profit`：利润
- `customer_rating`：客户评分

让我们使用Seaborn和Pandas来进行数据分析和可视化：

```python
# 生成模拟数据
np.random.seed(42)
dates = pd.date_range('2023-01-01', periods=100)
categories = ['电子产品', '服装', '食品', '家居用品']
sales_data = pd.DataFrame({
    'date': np.random.choice(dates, 500),
    'product_category': np.random.choice(categories, 500),
    'sales_amount': np.random.randint(100, 1000, 500),
    'profit': np.random.randint(10, 300, 500),
    'customer_rating': np.round(np.random.uniform(1, 5, 500), 1)
})

# 数据预处理
sales_data = sales_data.sort_values('date')
sales_data['month'] = sales_data['date'].dt.month_name()

# 创建一个2x2的图表布局
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# 1. 月度销售趋势
monthly_sales = sales_data.groupby('month')['sales_amount'].sum().reset_index()
sns.lineplot(x='month', y='sales_amount', data=monthly_sales, marker='o', ax=axes[0, 0])
axes[0, 0].set_title('月度销售趋势', fontsize=14)
axes[0, 0].set_xlabel('月份', fontsize=12)
axes[0, 0].set_ylabel('销售额', fontsize=12)
axes[0, 0].tick_params(axis='x', rotation=45)
axes[0, 0].grid(True, alpha=0.3)

# 2. 产品类别销售分布
category_sales = sales_data.groupby('product_category')['sales_amount'].sum().reset_index()
sns.barplot(x='product_category', y='sales_amount', data=category_sales, ax=axes[0, 1])
axes[0, 1].set_title('产品类别销售分布', fontsize=14)
axes[0, 1].set_xlabel('产品类别', fontsize=12)
axes[0, 1].set_ylabel('销售额', fontsize=12)
axes[0, 1].grid(True, alpha=0.3, axis='y')

# 3. 销售额与利润的关系
scatter_kws = {'s': 50, 'alpha': 0.7}
sns.scatterplot(x='sales_amount', y='profit', data=sales_data, 
               hue='product_category', style='product_category', 
               s=50, alpha=0.7, ax=axes[1, 0])
axes[1, 0].set_title('销售额与利润的关系', fontsize=14)
axes[1, 0].set_xlabel('销售额', fontsize=12)
axes[1, 0].set_ylabel('利润', fontsize=12)
axes[1, 0].grid(True, alpha=0.3)
axes[1, 0].legend(title='产品类别', bbox_to_anchor=(1.05, 1), loc='upper left')

# 4. 客户评分分布
rating_order = sorted(sales_data['customer_rating'].unique())
sns.countplot(x='customer_rating', data=sales_data, order=rating_order, ax=axes[1, 1])
axes[1, 1].set_title('客户评分分布', fontsize=14)
axes[1, 1].set_xlabel('评分', fontsize=12)
axes[1, 1].set_ylabel('数量', fontsize=12)
axes[1, 1].grid(True, alpha=0.3, axis='y')

# 调整布局和添加总标题
plt.suptitle('电商销售数据分析可视化', fontsize=16, y=0.98)
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()

# 5. 相关性热力图
corr_data = sales_data[['sales_amount', 'profit', 'customer_rating']].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(corr_data, annot=True, cmap='coolwarm', square=True, linewidths=.5)
plt.title('变量相关性热力图')
plt.show()
```

## 📚 资源推荐

1. **官方文档**：<a href="https://seaborn.pydata.org/index.html" target="_blank">Seaborn官方文档</a> - 最权威的学习资源
2. **教程**：<a href="https://juejin.cn/post/7023846323038169102" target="_blank">Seaborn 教程：从零开始的数据分析可视化</a>
3. **书籍**：《Python数据科学手册》- 包含Seaborn的详细讲解
4. **示例图库**：<a href="https://seaborn.pydata.org/examples/index.html" target="_blank">Seaborn示例图库</a> - 学习各种图表的实现方式
5. **在线课程**：<a href="https://www.coursera.org/learn/python-data-visualization" target="_blank">Coursera：Python数据可视化</a>

## 🌟 学习总结

本节课我们学习了Seaborn的基础知识，包括：
- Seaborn的安装和导入
- 风格和颜色设置
- 各种类型的图表绘制方法（关系型、分布型、分类、矩阵型）
- 与Matplotlib的组合使用
- 自定义图表样式
- 一个综合实战案例

Seaborn是一个非常强大的数据可视化工具，它能让你的图表更美观、更专业，同时代码更简洁。通过不断练习和探索，你将能够创建令人惊艳的数据可视化作品！

**下节课预告**：我们将学习Bokeh模块基础，探索交互式数据可视化的世界！