# Pandas模块基础

## 🚀 为什么Pandas是数据分析的利器？

你是否曾经在处理表格数据时感到力不从心？Excel虽然强大，但对于大规模数据处理和复杂分析却显得捉襟见肘。这时候，Pandas就像一位数据魔法师，让你的数据处理效率提升10倍！

**想象一下：** 当你面对一份包含上万行数据的CSV文件，你需要快速筛选、分组、聚合、可视化时，Pandas可以帮你在几行代码内完成这一切。这就是为什么Pandas是Python数据分析领域最受欢迎的库！

## 🎯 本节学习目标

- 理解Pandas的核心数据结构：Series和DataFrame
- 掌握数据的读取和保存方法
- 学会数据的基本筛选和索引操作
- 了解数据的清洗和预处理方法
- 掌握数据的分组和聚合操作
- 学会处理缺失值和重复值

## 🔍 Pandas是什么？

Pandas（Python Data Analysis Library）是Python的一个强大的数据分析库，它提供了高性能、易用的数据结构和数据分析工具。Pandas建立在NumPy的基础上，使得数据操作变得更加简单和直观。

**Pandas的主要优势：**
- **灵活的数据结构：** Series（一维）和DataFrame（二维）
- **强大的数据读取能力：** 支持CSV、Excel、SQL等多种格式
- **便捷的数据清洗和预处理功能**
- **高效的数据聚合和分组操作**
- **与其他库（如Matplotlib、Scikit-learn）无缝集成**
- **丰富的时间序列分析功能**

## 💻 安装与导入

安装Pandas非常简单，使用pip命令即可：

```bash
pip install pandas
```

在Python代码中导入Pandas：

```python
import pandas as pd  # 通常使用pd作为Pandas的别名
```

## 📊 Pandas的核心数据结构

### 1. Series（一维数组）

Series是一种类似于一维数组的对象，它由一组数据和一组与之相关的数据标签（索引）组成。

```python
import pandas as pd
import numpy as np

# 创建Series
# 方法1：从列表创建
data = [10, 20, 30, 40, 50]
series1 = pd.Series(data)
print("从列表创建的Series:\n", series1)

# 方法2：指定索引
data = [10, 20, 30, 40, 50]
index = ['a', 'b', 'c', 'd', 'e']
series2 = pd.Series(data, index=index)
print("指定索引的Series:\n", series2)

# 方法3：从字典创建
data = {'a': 10, 'b': 20, 'c': 30, 'd': 40, 'e': 50}
series3 = pd.Series(data)
print("从字典创建的Series:\n", series3)

# 方法4：从NumPy数组创建
arr = np.array([10, 20, 30, 40, 50])
series4 = pd.Series(arr)
print("从NumPy数组创建的Series:\n", series4)

# Series的基本操作
print("Series的值:\n", series2.values)  # 获取Series的值
print("Series的索引:\n", series2.index)  # 获取Series的索引
print("获取索引'a'的值:", series2['a'])  # 通过索引获取值
print("获取多个索引的值:\n", series2[['a', 'c', 'e']])  # 获取多个索引的值
print("布尔索引（大于20的值）:\n", series2[series2 > 20])  # 使用布尔索引
series2['a'] = 100  # 修改值
print("修改后的Series:\n", series2)
```

### 2. DataFrame（二维表格）

DataFrame是一个二维表格型数据结构，可以看作是由多个Series组成的字典。它是Pandas中最常用的数据结构。

```python
import pandas as pd
import numpy as np

# 创建DataFrame
# 方法1：从字典创建
data = {
    '姓名': ['张三', '李四', '王五', '赵六'],
    '年龄': [25, 30, 35, 40],
    '城市': ['北京', '上海', '广州', '深圳'],
    '工资': [8000, 12000, 10000, 15000]
}
df1 = pd.DataFrame(data)
print("从字典创建的DataFrame:\n", df1)

# 方法2：指定索引
index = ['a', 'b', 'c', 'd']
df2 = pd.DataFrame(data, index=index)
print("指定索引的DataFrame:\n", df2)

# 方法3：从NumPy数组创建
arr = np.random.randint(0, 100, size=(4, 3))
columns = ['A', 'B', 'C']
df3 = pd.DataFrame(arr, columns=columns)
print("从NumPy数组创建的DataFrame:\n", df3)

# 方法4：从Series字典创建
data = {
    '语文': pd.Series([80, 90, 85, 95]),
    '数学': pd.Series([75, 85, 90, 95]),
    '英语': pd.Series([85, 80, 90, 85])
}
df4 = pd.DataFrame(data)
print("从Series字典创建的DataFrame:\n", df4)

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
```

## 📁 数据的读取和保存

Pandas支持从多种格式的文件中读取数据，也可以将数据保存为多种格式。

### 1. 读取数据

```python
import pandas as pd

# 读取CSV文件
# df = pd.read_csv('data.csv')

# 读取Excel文件
# df = pd.read_excel('data.xlsx')

# 读取JSON文件
# df = pd.read_json('data.json')

# 读取SQL数据库
# import sqlite3
# conn = sqlite3.connect('database.db')
# df = pd.read_sql('SELECT * FROM table_name', conn)

# 读取HTML表格
# df = pd.read_html('data.html')[0]  # 返回的是DataFrame列表，取第一个

# 读取带有参数的CSV文件
# df = pd.read_csv('data.csv', sep=',', header=0, index_col=0, encoding='utf-8')
```

### 2. 保存数据

```python
import pandas as pd
import numpy as np

# 创建一个简单的DataFrame用于演示
data = {
    '姓名': ['张三', '李四', '王五'],
    '年龄': [25, 30, 35],
    '工资': [8000, 12000, 10000]
}
df = pd.DataFrame(data)

# 保存为CSV文件
# df.to_csv('output.csv', index=False, encoding='utf-8')

# 保存为Excel文件
# df.to_excel('output.xlsx', index=False)

# 保存为JSON文件
# df.to_json('output.json', orient='records', force_ascii=False)

# 保存为SQL数据库
# import sqlite3
# conn = sqlite3.connect('database.db')
# df.to_sql('table_name', conn, if_exists='replace', index=False)

print("数据保存方法示例完成")
```

## 🔍 数据的索引和选择

Pandas提供了多种方式来索引和选择数据，这是数据分析中最常用的操作之一。

```python
import pandas as pd

# 创建一个示例DataFrame
data = {
    '姓名': ['张三', '李四', '王五', '赵六'],
    '年龄': [25, 30, 35, 40],
    '城市': ['北京', '上海', '广州', '深圳'],
    '工资': [8000, 12000, 10000, 15000]
}
df = pd.DataFrame(data, index=['a', 'b', 'c', 'd'])
print("原始DataFrame:\n", df)

# 1. 通过列名选择列
print("选择'姓名'列:\n", df['姓名'])
print("选择多个列:\n", df[['姓名', '工资']])

# 2. 通过行索引选择行
print("选择索引为'a'的行:\n", df.loc['a'])
print("选择多个索引的行:\n", df.loc[['a', 'c']])

# 3. 通过行号选择行
print("选择第0行:\n", df.iloc[0])
print("选择第1到第2行:\n", df.iloc[1:3])

# 4. 混合选择（行和列）
print("选择索引为'a'的行的'姓名'和'工资'列:\n", df.loc['a', ['姓名', '工资']])
print("选择第0行和第2行的'姓名'和'工资'列:\n", df.iloc[[0, 2], [0, 3]])

# 5. 布尔索引
print("年龄大于30的行:\n", df[df['年龄'] > 30])
print("工资大于10000且城市是上海的行:\n", df[(df['工资'] > 10000) & (df['城市'] == '上海')])
print("年龄在28到38之间的行:\n", df[df['年龄'].between(28, 38)])
print("城市是北京或广州的行:\n", df[df['城市'].isin(['北京', '广州'])])

# 6. 赋值操作
df['奖金'] = [1000, 2000, 1500, 2500]  # 添加新列
print("添加'奖金'列后的DataFrame:\n", df)
df.loc['a', '工资'] = 9000  # 修改已有值
print("修改'a'行'工资'列后的DataFrame:\n", df)
```

## 🧹 数据清洗和预处理

数据清洗是数据分析的重要步骤，Pandas提供了丰富的功能来处理各种数据问题。

```python
import pandas as pd
import numpy as np

# 创建一个包含缺失值的DataFrame
data = {
    '姓名': ['张三', '李四', '王五', np.nan],
    '年龄': [25, np.nan, 35, 40],
    '城市': ['北京', '上海', np.nan, '深圳'],
    '工资': [8000, 12000, np.nan, 15000]
}
df = pd.DataFrame(data)
print("包含缺失值的DataFrame:\n", df)

# 1. 检查缺失值
print("每列的缺失值数量:\n", df.isnull().sum())
print("包含缺失值的行:\n", df[df.isnull().any(axis=1)])

# 2. 处理缺失值
# 方法1：删除缺失值
df_dropped = df.dropna()
print("删除缺失值后的DataFrame:\n", df_dropped)

# 方法2：填充缺失值
df_filled = df.fillna({
    '姓名': '未知',
    '年龄': df['年龄'].mean(),
    '城市': '未知',
    '工资': df['工资'].median()
})
print("填充缺失值后的DataFrame:\n", df_filled)

# 方法3：前向填充或后向填充
df_forward = df.fillna(method='ffill')  # 前向填充
print("前向填充后的DataFrame:\n", df_forward)
df_backward = df.fillna(method='bfill')  # 后向填充
print("后向填充后的DataFrame:\n", df_backward)

# 3. 处理重复值
# 创建一个包含重复值的DataFrame
df_duplicate = pd.concat([df, df.iloc[0:2]], ignore_index=True)
print("包含重复值的DataFrame:\n", df_duplicate)
print("重复行的数量:", df_duplicate.duplicated().sum())
df_unique = df_duplicate.drop_duplicates()
print("删除重复值后的DataFrame:\n", df_unique)

# 4. 数据类型转换
df['年龄'] = df['年龄'].astype('float64')  # 转换为float类型
df['工资'] = df['工资'].astype('float64')  # 转换为float类型
print("数据类型转换后的DataFrame信息:\n")
df.info()

# 5. 字符串处理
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

# 字符串包含
df_str['包含数字1'] = df_str['电话'].str.contains('1')
print("检查电话是否包含'1'后的DataFrame:\n", df_str)
```

## 📊 数据的分组和聚合

分组和聚合是数据分析中常用的操作，Pandas提供了强大的功能来实现这些操作。

```python
import pandas as pd
import numpy as np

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

# 1. 简单分组
# 按部门分组
grouped = df.groupby('部门')
print("按部门分组后的对象:", grouped)

# 遍历分组
for name, group in grouped:
    print(f"部门: {name}\n{group}\n")

# 2. 分组后的聚合操作
print("各部门的平均工资和平均奖金:\n", grouped[['工资', '奖金']].mean())
print("各部门的最高工资和最低奖金:\n", grouped.agg({'工资': 'max', '奖金': 'min'}))
print("各部门的工资总和:\n", grouped['工资'].sum())
print("各部门的人数:\n", grouped.size())

# 3. 多列分组
# 按部门和年龄分组（年龄分为30岁以下和30岁以上）
df['年龄组'] = pd.cut(df['年龄'], bins=[0, 30, 100], labels=['30岁以下', '30岁以上'])
grouped_multi = df.groupby(['部门', '年龄组'])
print("按部门和年龄组分后的平均工资:\n", grouped_multi['工资'].mean())

# 4. 高级聚合操作
# 对不同列使用不同的聚合函数
agg_dict = {
    '工资': ['sum', 'mean', 'max', 'min'],
    '奖金': ['sum', 'mean', 'count']
}
print("高级聚合结果:\n", grouped.agg(agg_dict))

# 5. 自定义聚合函数
def range_func(x):
    return x.max() - x.min()

print("各部门工资范围:\n", grouped['工资'].agg(range_func))

# 6. 转换操作
df['部门平均工资'] = grouped['工资'].transform('mean')
df['部门工资占比'] = df['工资'] / df['部门平均工资']
print("添加转换列后的DataFrame:\n", df)

# 7. 过滤操作
# 筛选出平均年龄大于30的部门
def filter_func(x):
    return x['年龄'].mean() > 30

filtered_groups = grouped.filter(filter_func)
print("筛选后的DataFrame:\n", filtered_groups)
```

## 🎯 实战练习

### 练习1：Series和DataFrame基础

1. 创建一个包含10个元素的Series，索引为字母a到j，值为1到10
2. 使用字典创建一个DataFrame，包含学生姓名、年龄、性别和成绩四列，至少5行数据
3. 获取DataFrame的前3行和后2行数据
4. 获取DataFrame的列名和索引
5. 计算成绩列的平均值、最大值和最小值

### 练习2：数据读取和保存

1. 读取当前目录下的一个CSV文件（如果没有，可以创建一个简单的）
2. 查看数据的基本信息和前5行
3. 将数据保存为Excel文件
4. 将数据中的前10行保存为新的CSV文件

### 练习3：数据选择和筛选

1. 选择DataFrame中的姓名和成绩列
2. 使用loc和iloc选择不同的行和列
3. 筛选出成绩大于80分的学生
4. 筛选出年龄大于20岁且成绩大于85分的学生
5. 筛选出性别为女且来自北京的学生

### 练习4：数据清洗

1. 模拟创建一个包含缺失值的DataFrame
2. 检查缺失值的数量和位置
3. 使用不同的方法处理缺失值（删除、填充）
4. 模拟创建一个包含重复值的DataFrame
5. 检测并删除重复值

### 练习5：数据分组和聚合

1. 按性别分组，计算男生和女生的平均成绩
2. 按年龄分组，计算不同年龄段的成绩分布情况
3. 按性别和班级分组，计算各组的平均成绩和最高成绩
4. 使用自定义聚合函数计算成绩的极差（最大值减最小值）

## 📚 资源推荐

- **Pandas官方文档**：<https://pandas.pydata.org/docs/>
- **Pandas中文教程**：<https://www.runoob.com/pandas/pandas-tutorial.html>
- **《Python数据科学手册》**：第3章专门介绍Pandas
- **Pandas Cheat Sheet**：<https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf>
- **Kaggle Pandas教程**：<https://www.kaggle.com/learn/pandas>

## 🔍 下一章节预告

在下一节中，我们将学习数据可视化，这是数据分析的重要组成部分。我们将使用Matplotlib、Seaborn等库来创建各种类型的图表，直观地展示数据的分布和关系。掌握数据可视化技能，可以让你更好地理解数据，也能更有效地向他人传达你的分析结果。

准备好进入数据可视化的世界了吗？让我们继续前进！🚀