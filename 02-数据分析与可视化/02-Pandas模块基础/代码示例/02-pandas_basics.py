#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pandas模块基础代码示例
"""

import pandas as pd
import numpy as np

# =============== Series基础操作 ===============
print("=" * 50)
print("Series基础操作")
print("=" * 50)

# 1. 创建Series
# 方法1：从列表创建
data = [10, 20, 30, 40, 50]
series1 = pd.Series(data)
print("从列表创建的Series:\n", series1)
print()

# 方法2：指定索引
data = [10, 20, 30, 40, 50]
index = ['a', 'b', 'c', 'd', 'e']
series2 = pd.Series(data, index=index)
print("指定索引的Series:\n", series2)
print()

# 方法3：从字典创建
data = {'a': 10, 'b': 20, 'c': 30, 'd': 40, 'e': 50}
series3 = pd.Series(data)
print("从字典创建的Series:\n", series3)
print()

# 方法4：从NumPy数组创建
arr = np.array([10, 20, 30, 40, 50])
series4 = pd.Series(arr)
print("从NumPy数组创建的Series:\n", series4)
print()

# Series的基本操作
print("Series的值:\n", series2.values)  # 获取Series的值
print("Series的索引:\n", series2.index)  # 获取Series的索引
print("获取索引'a'的值:", series2['a'])  # 通过索引获取值
print("获取多个索引的值:\n", series2[['a', 'c', 'e']])  # 获取多个索引的值
print("布尔索引（大于20的值）:\n", series2[series2 > 20])  # 使用布尔索引
series2['a'] = 100  # 修改值
print("修改后的Series:\n", series2)
print()

# =============== DataFrame基础操作 ===============
print("=" * 50)
print("DataFrame基础操作")
print("=" * 50)

# 1. 创建DataFrame
# 方法1：从字典创建
data = {
    '姓名': ['张三', '李四', '王五', '赵六'],
    '年龄': [25, 30, 35, 40],
    '城市': ['北京', '上海', '广州', '深圳'],
    '工资': [8000, 12000, 10000, 15000]
}
df1 = pd.DataFrame(data)
print("从字典创建的DataFrame:\n", df1)
print()

# 方法2：指定索引
index = ['a', 'b', 'c', 'd']
df2 = pd.DataFrame(data, index=index)
print("指定索引的DataFrame:\n", df2)
print()

# 方法3：从NumPy数组创建
arr = np.random.randint(0, 100, size=(4, 3))
columns = ['A', 'B', 'C']
df3 = pd.DataFrame(arr, columns=columns)
print("从NumPy数组创建的DataFrame:\n", df3)
print()

# 方法4：从Series字典创建
data = {
    '语文': pd.Series([80, 90, 85, 95]),
    '数学': pd.Series([75, 85, 90, 95]),
    '英语': pd.Series([85, 80, 90, 85])
}
df4 = pd.DataFrame(data)
print("从Series字典创建的DataFrame:\n", df4)
print()

# DataFrame的基本属性
print("DataFrame的形状:", df2.shape)  # 获取形状
print("DataFrame的列名:\n", df2.columns)  # 获取列名
print("DataFrame的索引:\n", df2.index)  # 获取索引
print("DataFrame的值:\n", df2.values)  # 获取值
print("DataFrame的前2行:\n", df2.head(2))  # 获取前几行
print("DataFrame的后2行:\n", df2.tail(2))  # 获取后几行
print("DataFrame的基本信息:\n")
df2.info()  # 获取基本信息
print("DataFrame的描述性统计:\n", df2.describe())  # 获取描述性统计
print()

# =============== 数据的索引和选择 ===============
print("=" * 50)
print("数据的索引和选择")
print("=" * 50)

# 创建一个示例DataFrame
data = {
    '姓名': ['张三', '李四', '王五', '赵六'],
    '年龄': [25, 30, 35, 40],
    '城市': ['北京', '上海', '广州', '深圳'],
    '工资': [8000, 12000, 10000, 15000]
}
df = pd.DataFrame(data, index=['a', 'b', 'c', 'd'])
print("原始DataFrame:\n", df)
print()

# 1. 通过列名选择列
print("选择'姓名'列:\n", df['姓名'])
print("选择多个列:\n", df[['姓名', '工资']])
print()

# 2. 通过行索引选择行
print("选择索引为'a'的行:\n", df.loc['a'])
print("选择多个索引的行:\n", df.loc[['a', 'c']])
print()

# 3. 通过行号选择行
print("选择第0行:\n", df.iloc[0])
print("选择第1到第2行:\n", df.iloc[1:3])
print()

# 4. 混合选择（行和列）
print("选择索引为'a'的行的'姓名'和'工资'列:\n", df.loc['a', ['姓名', '工资']])
print("选择第0行和第2行的'姓名'和'工资'列:\n", df.iloc[[0, 2], [0, 3]])
print()

# 5. 布尔索引
print("年龄大于30的行:\n", df[df['年龄'] > 30])
print("工资大于10000且城市是上海的行:\n", df[(df['工资'] > 10000) & (df['城市'] == '上海')])
print("年龄在28到38之间的行:\n", df[df['年龄'].between(28, 38)])
print("城市是北京或广州的行:\n", df[df['城市'].isin(['北京', '广州'])])
print()

# 6. 赋值操作
df['奖金'] = [1000, 2000, 1500, 2500]  # 添加新列
print("添加'奖金'列后的DataFrame:\n", df)
df.loc['a', '工资'] = 9000  # 修改已有值
print("修改'a'行'工资'列后的DataFrame:\n", df)
print()

# =============== 数据清洗和预处理 ===============
print("=" * 50)
print("数据清洗和预处理")
print("=" * 50)

# 创建一个包含缺失值的DataFrame
data = {
    '姓名': ['张三', '李四', '王五', np.nan],
    '年龄': [25, np.nan, 35, 40],
    '城市': ['北京', '上海', np.nan, '深圳'],
    '工资': [8000, 12000, np.nan, 15000]
}
df = pd.DataFrame(data)
print("包含缺失值的DataFrame:\n", df)
print()

# 1. 检查缺失值
print("每列的缺失值数量:\n", df.isnull().sum())
print("包含缺失值的行:\n", df[df.isnull().any(axis=1)])
print()

# 2. 处理缺失值
# 方法1：删除缺失值
df_dropped = df.dropna()
print("删除缺失值后的DataFrame:\n", df_dropped)
print()

# 方法2：填充缺失值
df_filled = df.fillna({
    '姓名': '未知',
    '年龄': df['年龄'].mean(),
    '城市': '未知',
    '工资': df['工资'].median()
})
print("填充缺失值后的DataFrame:\n", df_filled)
print()

# 方法3：前向填充或后向填充
df_forward = df.fillna(method='ffill')  # 前向填充
print("前向填充后的DataFrame:\n", df_forward)
df_backward = df.fillna(method='bfill')  # 后向填充
print("后向填充后的DataFrame:\n", df_backward)
print()

# 3. 处理重复值
# 创建一个包含重复值的DataFrame
df_duplicate = pd.concat([df, df.iloc[0:2]], ignore_index=True)
print("包含重复值的DataFrame:\n", df_duplicate)
print("重复行的数量:", df_duplicate.duplicated().sum())
df_unique = df_duplicate.drop_duplicates()
print("删除重复值后的DataFrame:\n", df_unique)
print()

# 4. 字符串处理
# 创建一个包含字符串的DataFrame
df_str = pd.DataFrame({
    '姓名': [' 张三 ', '李四', '王五 ', '赵六'],
    '邮箱': ['zhangsan@example.com', 'lisi@example.com', 'wangwu@example.com', 'zhaoliu@example.com'],
    '电话': ['138-1234-5678', '139-8765-4321', '137-1111-2222', '136-3333-4444']
})
print("原始字符串DataFrame:\n", df_str)

# 去除空格
df_str['姓名'] = df_str['姓名'].str.strip()
print("去除姓名空格后的DataFrame:\n", df_str)

# 字符串分割
df_str[['用户名', '域名']] = df_str['邮箱'].str.split('@', expand=True)
print("分割邮箱后的DataFrame:\n", df_str)

# 字符串替换
df_str['电话'] = df_str['电话'].str.replace('-', '')
print("替换电话中'-'后的DataFrame:\n", df_str)
print()

# =============== 数据的分组和聚合 ===============
print("=" * 50)
print("数据的分组和聚合")
print("=" * 50)

# 创建一个示例DataFrame
data = {
    '部门': ['技术部', '技术部', '市场部', '市场部', '财务部', '财务部'],
    '姓名': ['张三', '李四', '王五', '赵六', '钱七', '孙八'],
    '年龄': [25, 30, 35, 40, 28, 32],
    '工资': [8000, 12000, 10000, 15000, 9000, 11000],
    '奖金': [1000, 2000, 1500, 2500, 1200, 1800]
}
df = pd.DataFrame(data)
print("原始DataFrame:\n", df)
print()

# 1. 简单分组
# 按部门分组
grouped = df.groupby('部门')
print("按部门分组后的对象:", grouped)

# 遍历分组
print("\n遍历每个部门:")
for name, group in grouped:
    print(f"部门: {name}\n{group}\n")

# 2. 分组后的聚合操作
print("各部门的平均工资和平均奖金:\n", grouped[['工资', '奖金']].mean())
print("各部门的最高工资和最低奖金:\n", grouped.agg({'工资': 'max', '奖金': 'min'}))
print("各部门的工资总和:\n", grouped['工资'].sum())
print("各部门的人数:\n", grouped.size())
print()

# 3. 多列分组
# 按部门和年龄分组（年龄分为30岁以下和30岁以上）
df['年龄组'] = pd.cut(df['年龄'], bins=[0, 30, 100], labels=['30岁以下', '30岁以上'])
grouped_multi = df.groupby(['部门', '年龄组'])
print("按部门和年龄组分后的平均工资:\n", grouped_multi['工资'].mean())
print()

# 4. 高级聚合操作
# 对不同列使用不同的聚合函数
agg_dict = {
    '工资': ['sum', 'mean', 'max', 'min'],
    '奖金': ['sum', 'mean', 'count']
}
print("高级聚合结果:\n", grouped.agg(agg_dict))
print()

# 5. 自定义聚合函数
def range_func(x):
    return x.max() - x.min()

print("各部门工资范围:\n", grouped['工资'].agg(range_func))
print()

# 6. 转换操作
df['部门平均工资'] = grouped['工资'].transform('mean')
df['部门工资占比'] = df['工资'] / df['部门平均工资']
print("添加转换列后的DataFrame:\n", df)
print()

# 7. 过滤操作
# 筛选出平均年龄大于30的部门
def filter_func(x):
    return x['年龄'].mean() > 30

filtered_groups = grouped.filter(filter_func)
print("筛选后的DataFrame:\n", filtered_groups)
print()

print("=" * 50)
print("Pandas基础操作示例完成")
print("=" * 50)