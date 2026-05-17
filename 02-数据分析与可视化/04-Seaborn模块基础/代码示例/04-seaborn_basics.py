#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Seaborn模块基础代码示例
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

print("=" * 50)
print("Seaborn模块基础代码示例")
print("=" * 50)

# =============== 风格设置 ===============
print("=" * 50)
print("风格设置")
print("=" * 50)

# 查看所有可用风格
print("可用的Seaborn风格：", sns.available_styles)

# 设置默认风格
sns.set_style("whitegrid")
print("当前设置的风格：whitegrid")

# =============== 关系型图表 ===============
print("=" * 50)
print("关系型图表")
print("=" * 50)

# 生成示例数据
np.random.seed(42)
data = {
    'x': np.random.randn(100),
    'y': np.random.randn(100) * 2 + np.random.randn(100),
    'category': np.random.choice(['A', 'B', 'C'], size=100)
}
df = pd.DataFrame(data)

# 1. 基本散点图
print("创建基本散点图")
plt.figure(figsize=(8, 6))
sns.scatterplot(x='x', y='y', data=df)
plt.title('基本散点图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 2. 按类别着色的散点图
print("创建按类别着色的散点图")
plt.figure(figsize=(8, 6))
sns.scatterplot(x='x', y='y', hue='category', data=df)
plt.title('按类别着色的散点图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 3. 带大小和样式变化的散点图
print("创建带大小和样式变化的散点图")
plt.figure(figsize=(8, 6))
sns.scatterplot(x='x', y='y', hue='category', size='x', style='category', data=df)
plt.title('带大小和样式变化的散点图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 4. 基本线图
print("创建基本线图")
# 生成示例时间序列数据
dates = pd.date_range('2023-01-01', periods=100)
values = np.random.randn(100).cumsum()
line_data = pd.DataFrame({'date': dates, 'value': values})

plt.figure(figsize=(10, 6))
sns.lineplot(x='date', y='value', data=line_data)
plt.title('基本线图')
plt.xticks(rotation=45)
plt.tight_layout()
# plt.show()  # 实际运行时取消注释
plt.close()

# 5. 分组线图
print("创建分组线图")
group_data = pd.DataFrame({
    'date': np.tile(dates, 3),
    'value': np.random.randn(300).cumsum() + np.repeat([0, 10, -10], 100),
    'group': np.repeat(['Group A', 'Group B', 'Group C'], 100)
})

plt.figure(figsize=(10, 6))
sns.lineplot(x='date', y='value', hue='group', data=group_data)
plt.title('分组线图')
plt.xticks(rotation=45)
plt.tight_layout()
# plt.show()  # 实际运行时取消注释
plt.close()

# =============== 分布型图表 ===============
print("=" * 50)
print("分布型图表")
print("=" * 50)

# 生成正态分布数据
dist_data = np.random.normal(0, 1, 1000)

# 1. 基本直方图
print("创建基本直方图")
plt.figure(figsize=(8, 6))
sns.histplot(dist_data)
plt.title('基本直方图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 2. 带KDE的直方图
print("创建带KDE的直方图")
plt.figure(figsize=(8, 6))
sns.histplot(dist_data, kde=True)
plt.title('带KDE的直方图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 3. 按类别分组的直方图
print("创建按类别分组的直方图")
dist_group_data = pd.DataFrame({
    'value': np.concatenate([np.random.normal(0, 1, 500), np.random.normal(2, 1, 500)]),
    'category': np.repeat(['A', 'B'], 500)
})

plt.figure(figsize=(8, 6))
sns.histplot(x='value', hue='category', data=dist_group_data, kde=True)
plt.title('按类别分组的直方图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 4. 基本KDE图
print("创建基本KDE图")
plt.figure(figsize=(8, 6))
sns.kdeplot(dist_data)
plt.title('基本KDE图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 5. 带阴影的KDE图
print("创建带阴影的KDE图")
plt.figure(figsize=(8, 6))
sns.kdeplot(dist_data, fill=True)
plt.title('带阴影的KDE图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 6. 按类别分组的KDE图
print("创建按类别分组的KDE图")
plt.figure(figsize=(8, 6))
sns.kdeplot(x='value', hue='category', fill=True, data=dist_group_data)
plt.title('按类别分组的KDE图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 7. 基本箱线图
print("创建基本箱线图")
box_data = pd.DataFrame({
    'group': np.repeat(['A', 'B', 'C', 'D'], 50),
    'value': np.concatenate([np.random.normal(i, 1, 50) for i in range(4)])
})

plt.figure(figsize=(8, 6))
sns.boxplot(x='group', y='value', data=box_data)
plt.title('基本箱线图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 8. 带散点的箱线图
print("创建带散点的箱线图")
plt.figure(figsize=(8, 6))
sns.boxplot(x='group', y='value', data=box_data)
sns.stripplot(x='group', y='value', data=box_data, color='black', size=3, jitter=True)
plt.title('带散点的箱线图')
# plt.show()  # 实际运行时取消注释
plt.close()

# =============== 分类图表 ===============
print("=" * 50)
print("分类图表")
print("=" * 50)

# 1. 基本柱状图
print("创建基本柱状图")
bar_data = pd.DataFrame({
    'category': ['A', 'B', 'C', 'D'],
    'value': [10, 25, 15, 30],
    'group': ['X', 'X', 'Y', 'Y']
})

plt.figure(figsize=(8, 6))
sns.barplot(x='category', y='value', data=bar_data)
plt.title('基本柱状图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 2. 按分组的柱状图
print("创建按分组的柱状图")
plt.figure(figsize=(8, 6))
sns.barplot(x='category', y='value', hue='group', data=bar_data)
plt.title('按分组的柱状图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 3. 水平柱状图
print("创建水平柱状图")
plt.figure(figsize=(8, 6))
sns.barplot(x='value', y='category', data=bar_data)
plt.title('水平柱状图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 4. 基本计数图
print("创建基本计数图")
count_data = pd.DataFrame({
    'category': np.random.choice(['A', 'B', 'C', 'D'], size=200)
})

plt.figure(figsize=(8, 6))
sns.countplot(x='category', data=count_data)
plt.title('基本计数图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 5. 按分组的计数图
print("创建按分组的计数图")
count_group_data = pd.DataFrame({
    'category': np.random.choice(['A', 'B', 'C', 'D'], size=200),
    'group': np.random.choice(['X', 'Y'], size=200)
})

plt.figure(figsize=(8, 6))
sns.countplot(x='category', hue='group', data=count_group_data)
plt.title('按分组的计数图')
# plt.show()  # 实际运行时取消注释
plt.close()

# =============== 矩阵型图表 ===============
print("=" * 50)
print("矩阵型图表")
print("=" * 50)

# 1. 基本热力图
print("创建基本热力图")
# 创建相关系数矩阵
corr_matrix = np.random.rand(5, 5) * 2 - 1  # 生成范围在[-1, 1]的随机矩阵
corr_matrix = (corr_matrix + corr_matrix.T) / 2  # 确保对称性
np.fill_diagonal(corr_matrix, 1)  # 设置对角线为1

plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', square=True)
plt.title('相关性热力图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 2. 使用Pandas数据框创建热力图
print("使用Pandas数据框创建热力图")
corr_df = pd.DataFrame(corr_matrix, columns=[f'Var {i}' for i in range(1, 6)],
                       index=[f'Var {i}' for i in range(1, 6)])

plt.figure(figsize=(8, 6))
sns.heatmap(corr_df, annot=True, cmap='viridis', linewidths=.5)
plt.title('使用数据框的热力图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 3. 聚类热力图
print("创建聚类热力图")
sns.clustermap(corr_df, annot=True, cmap='viridis')
plt.title('聚类热力图')
# plt.show()  # 实际运行时取消注释
plt.close()

# =============== 组合使用Seaborn和Matplotlib ===============
print("=" * 50)
print("组合使用Seaborn和Matplotlib")
print("=" * 50)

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
# plt.show()  # 实际运行时取消注释
plt.close()

# =============== Seaborn实用功能 ===============
print("=" * 50)
print("Seaborn实用功能")
print("=" * 50)

# 1. 处理缺失数据
print("可视化缺失数据")
# 创建包含缺失值的数据
missing_data = pd.DataFrame({
    'A': np.random.randn(100),
    'B': np.random.randn(100),
    'C': np.random.randn(100)
})
# 随机设置一些缺失值
missing_data.loc[missing_data.sample(frac=0.1).index, 'A'] = np.nan
missing_data.loc[missing_data.sample(frac=0.2).index, 'B'] = np.nan

plt.figure(figsize=(8, 6))
sns.heatmap(missing_data.isnull(), yticklabels=False, cbar=False, cmap='viridis')
plt.title('缺失值可视化')
# plt.show()  # 实际运行时取消注释
plt.close()

# 2. 回归分析和可视化
print("创建回归分析可视化")
# 创建带回归拟合的散点图
plt.figure(figsize=(8, 6))
sns.regplot(x='x', y='y', data=df)
plt.title('带回归拟合的散点图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 分组回归图
plt.figure(figsize=(8, 6))
sns.lmplot(x='x', y='y', hue='category', data=df)
plt.title('分组回归图')
plt.tight_layout()
# plt.show()  # 实际运行时取消注释
plt.close()

# 3. 多变量关系可视化
print("创建多变量关系可视化")
# 使用pairplot可视化多个变量之间的关系
small_df = df.sample(50)  # 取部分数据以加快速度
plt.figure(figsize=(10, 8))
sns.pairplot(small_df, hue='category')
plt.suptitle('多变量关系可视化', y=1.02)
plt.tight_layout()
# plt.show()  # 实际运行时取消注释
plt.close()

# =============== 自定义Seaborn图表 ===============
print("=" * 50)
print("自定义Seaborn图表")
print("=" * 50)

# 1. 自定义颜色
print("自定义颜色")
plt.figure(figsize=(8, 6))
sns.scatterplot(x='x', y='y', data=df, color='#FF5733')
plt.title('自定义颜色的散点图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 使用调色板
plt.figure(figsize=(8, 6))
sns.scatterplot(x='x', y='y', hue='category', data=df, palette='Set2')
plt.title('使用调色板的散点图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 使用自定义调色板
custom_palette = {'A': '#FF5733', 'B': '#33A8FF', 'C': '#33FF57'}
plt.figure(figsize=(8, 6))
sns.scatterplot(x='x', y='y', hue='category', data=df, palette=custom_palette)
plt.title('使用自定义调色板的散点图')
# plt.show()  # 实际运行时取消注释
plt.close()

# 2. 调整图表元素
print("调整图表元素")
# 创建图表并调整元素
plt.figure(figsize=(8, 6))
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
# plt.show()  # 实际运行时取消注释
plt.close()

# 3. 添加注释
print("添加注释")
# 创建图表
plt.figure(figsize=(10, 6))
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
# plt.show()  # 实际运行时取消注释
plt.close()

# =============== 综合案例：电商销售数据分析 ===============
print("=" * 50)
print("综合案例：电商销售数据分析")
print("=" * 50)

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
# plt.show()  # 实际运行时取消注释
plt.close()

# 5. 相关性热力图
corr_data = sales_data[['sales_amount', 'profit', 'customer_rating']].corr()
plt.figure(figsize=(8, 6))
sns.heatmap(corr_data, annot=True, cmap='coolwarm', square=True, linewidths=.5)
plt.title('变量相关性热力图')
# plt.show()  # 实际运行时取消注释
plt.close()

print("=" * 50)
print("Seaborn基础操作示例完成")
print("=" * 50)
print("提示：取消注释代码中的plt.show()语句以查看图表")