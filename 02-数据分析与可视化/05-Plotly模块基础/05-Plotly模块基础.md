# Plotly模块基础

> Plotly是一个强大的交互式数据可视化库，它可以创建美观、可交互的图表，支持多种图表类型和输出格式。本教程将带你从入门到精通Plotly的基本使用。

## 一、Plotly简介

Plotly是一个开源的数据可视化库，它的主要特点包括：

- **交互式图表**：支持缩放、平移、悬停显示详情等交互操作
- **丰富的图表类型**：支持线图、散点图、柱状图、饼图、热力图、3D图表等多种图表类型
- **多种输出格式**：可以输出为HTML、图片、SVG、PDF等格式
- **跨平台兼容**：支持在Web浏览器中显示，也可以嵌入到Jupyter Notebook中
- **支持多种编程语言**：除Python外，还支持R、JavaScript等语言

## 二、学习目标

通过本教程的学习，你将能够：

1. 了解Plotly的基本架构和工作原理
2. 掌握Plotly Express的快速绘图方法
3. 学会使用Graph Objects创建复杂的交互式图表
4. 了解Plotly的布局设置和样式自定义
5. 能够将Plotly图表集成到Web应用或Notebook中
6. 掌握常见图表类型的创建方法

## 三、安装与导入

### 安装Plotly

在命令行中执行以下命令安装Plotly：

```bash
pip install plotly>=5.15.0
```

### 导入库

Plotly主要有两种使用方式：Plotly Express（简化版）和Graph Objects（完整版）。我们可以根据需求选择合适的方式。

```python
# 导入Plotly Express（简化版）
import plotly.express as px

# 导入Graph Objects（完整版）
import plotly.graph_objects as go

# 导入子模块（如需要）
from plotly.subplots import make_subplots
```

## 四、Plotly Express快速绘图

Plotly Express是Plotly的高级封装，提供了简洁的API，适合快速创建常见图表。

### 4.1 创建基本散点图

```python
import plotly.express as px

# 使用内置数据集
df = px.data.iris()

# 创建散点图
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species", 
                 title="鸢尾花萼片长度与宽度的关系",
                 labels={"sepal_width": "萼片宽度", "sepal_length": "萼片长度", "species": "品种"})

# 显示图表
fig.show()
```

### 4.2 创建线图

```python
import plotly.express as px

# 使用内置数据集
df = px.data.stocks()

# 创建线图
fig = px.line(df, x="date", y=["GOOG", "AAPL"], 
              title="谷歌和苹果股价走势",
              labels={"date": "日期", "value": "股价"})

# 显示图表
fig.show()
```

### 4.3 创建柱状图

```python
import plotly.express as px

# 使用内置数据集
df = px.data.medals_long()

# 创建柱状图
fig = px.bar(df, x="nation", y="count", color="medal", 
             title="各国奖牌数量",
             labels={"nation": "国家", "count": "奖牌数", "medal": "奖牌类型"})

# 显示图表
fig.show()
```

### 4.4 创建饼图

```python
import plotly.express as px

# 使用内置数据集
df = px.data.gapminder().query("year == 2007")

# 创建饼图
fig = px.pie(df, values="pop", names="continent", 
             title="2007年各大洲人口分布",
             labels={"pop": "人口", "continent": "大洲"})

# 显示图表
fig.show()
```

## 五、Graph Objects创建复杂图表

Graph Objects提供了更精细的控制，可以创建更复杂的图表。

### 5.1 基本图表创建

```python
import plotly.graph_objects as go

# 创建数据
x = [1, 2, 3, 4, 5]
y1 = [10, 15, 13, 17, 20]
y2 = [8, 12, 14, 16, 18]

# 创建图表
fig = go.Figure()

# 添加第一条线
fig.add_trace(go.Scatter(x=x, y=y1, mode='lines+markers', name='系列1'))

# 添加第二条线
fig.add_trace(go.Scatter(x=x, y=y2, mode='lines+markers', name='系列2'))

# 设置布局
fig.update_layout(title='使用Graph Objects创建线图',
                 xaxis_title='X轴',
                 yaxis_title='Y轴')

# 显示图表
fig.show()
```

### 5.2 创建子图

```python
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# 创建子图
fig = make_subplots(rows=2, cols=2, 
                   subplot_titles=('散点图', '线图', '柱状图', '箱线图'))

# 添加散点图
df1 = px.data.iris()
fig.add_trace(go.Scatter(x=df1['sepal_width'], y=df1['sepal_length'], 
                        mode='markers', marker=dict(color=df1['species_id']), 
                        showlegend=False), 
             row=1, col=1)

# 添加线图
df2 = px.data.stocks()[['date', 'GOOG']]
fig.add_trace(go.Scatter(x=df2['date'], y=df2['GOOG'], mode='lines', showlegend=False), 
             row=1, col=2)

# 添加柱状图
df3 = px.data.medals_long()
fig.add_trace(go.Bar(x=df3['nation'], y=df3['count'], 
                    marker=dict(color=df3['medal']), showlegend=False), 
             row=2, col=1)

# 添加箱线图
df4 = px.data.tips()
fig.add_trace(go.Box(y=df4['total_bill'], x=df4['day'], showlegend=False), 
             row=2, col=2)

# 更新布局
fig.update_layout(title='Plotly子图示例', height=600, width=800)

# 显示图表
fig.show()
```

### 5.3 创建3D图表

```python
import plotly.graph_objects as go
import numpy as np

# 创建3D散点数据
np.random.seed(42)
N = 100
x = np.random.rand(N)
y = np.random.rand(N)
z = np.random.rand(N)
colors = np.random.rand(N)

# 创建3D散点图
fig = go.Figure(data=[go.Scatter3d(
    x=x, y=y, z=z,
    mode='markers',
    marker=dict(
        size=5,
        color=colors,
        colorscale='Viridis',
        opacity=0.8
    )
)])

# 设置布局
fig.update_layout(title='3D散点图示例',
                 scene=dict(
                     xaxis_title='X轴',
                     yaxis_title='Y轴',
                     zaxis_title='Z轴'
                 ))

# 显示图表
fig.show()
```

## 六、布局设置与样式自定义

### 6.1 基本布局设置

```python
import plotly.express as px

# 使用内置数据集
df = px.data.iris()

# 创建图表
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")

# 设置布局
fig.update_layout(
    title={
        'text': "鸢尾花数据可视化",
        'font': {
            'size': 24,
            'color': '#333'
        },
        'y': 0.95,
        'x': 0.5,
        'xanchor': 'center',
        'yanchor': 'top'
    },
    xaxis={
        'title': '萼片宽度',
        'titlefont': {'size': 16},
        'tickfont': {'size': 12}
    },
    yaxis={
        'title': '萼片长度',
        'titlefont': {'size': 16},
        'tickfont': {'size': 12}
    },
    legend={
        'title': '品种',
        'font': {'size': 14},
        'x': 0.02,
        'y': 0.98,
        'xanchor': 'left',
        'yanchor': 'top'
    },
    margin={
        'l': 60,
        'r': 20,
        't': 80,
        'b': 60
    },
    height=600,
    width=800,
    paper_bgcolor='white',
    plot_bgcolor='rgba(240, 240, 240, 0.5)'
)

# 显示图表
fig.show()
```

### 6.2 自定义颜色和样式

```python
import plotly.express as px

# 使用内置数据集
df = px.data.tips()

# 自定义颜色序列
color_sequence = ['#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF']

# 创建自定义样式的图表
fig = px.bar(df, x="day", y="total_bill", color="sex", barmode="group",
             title="不同性别在各天的账单总额",
             labels={"day": "星期几", "total_bill": "账单总额", "sex": "性别"})

# 更新样式
fig.update_layout(
    colorway=color_sequence,
    font=dict(family="SimHei", size=14),
    plot_bgcolor='rgba(0,0,0,0)',
    hovermode='x unified'
)

# 更新数据系列样式
fig.update_traces(
    marker=dict(line=dict(width=1, color='white')),
    opacity=0.8
)

# 显示图表
fig.show()
```

## 七、交互式功能

### 7.1 添加悬停信息

```python
import plotly.graph_objects as go
import pandas as pd

# 创建数据
df = pd.DataFrame({
    'x': [1, 2, 3, 4, 5],
    'y': [10, 15, 13, 17, 20],
    'name': ['项目A', '项目B', '项目C', '项目D', '项目E'],
    'value': [100, 200, 150, 250, 300]
})

# 创建带自定义悬停信息的散点图
fig = go.Figure(data=[go.Scatter(
    x=df['x'],
    y=df['y'],
    mode='markers',
    marker=dict(size=10),
    text=df['name'],
    hovertemplate=
    '<b>%{text}</b><br>' +
    'X值: %{x}<br>' +
    'Y值: %{y}<br>' +
    '数值: %{customdata}<br>' +
    '<extra></extra>',
    customdata=df['value']
)])

# 设置布局
fig.update_layout(title='带自定义悬停信息的散点图')

# 显示图表
fig.show()
```

### 7.2 添加滑块和按钮

```python
import plotly.graph_objects as go
import numpy as np

# 创建数据
dates = pd.date_range('2023-01-01', periods=100)
data = np.random.randn(100).cumsum()

# 创建图表
fig = go.Figure()

# 添加初始数据
fig.add_trace(go.Scatter(x=dates, y=data, mode='lines', name='数据'))

# 添加滑块控件
fig.update_layout(
    xaxis=dict(
        rangeslider=dict(
            visible=True
        ),
        type="date"
    ),
    title='带滑块控件的时间序列图',
    height=500
)

# 添加按钮控件
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            active=0,
            x=0.5,
            y=1.15,
            buttons=[
                dict(
                    label="显示所有数据",
                    method="update",
                    args=[{"visible": [True]},
                          {"xaxis.range": [dates[0], dates[-1]]}]
                ),
                dict(
                    label="显示前50个数据",
                    method="update",
                    args=[{"visible": [True]},
                          {"xaxis.range": [dates[0], dates[49]]}]
                ),
                dict(
                    label="显示后50个数据",
                    method="update",
                    args=[{"visible": [True]},
                          {"xaxis.range": [dates[50], dates[-1]]}]
                )
            ]
        )
    ]
)

# 显示图表
fig.show()
```

## 八、图表导出与共享

### 8.1 导出为HTML文件

```python
import plotly.express as px

# 创建图表
df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")

# 导出为HTML文件
fig.write_html("scatter_iris.html")
```

### 8.2 导出为静态图片

```python
import plotly.express as px

# 创建图表
df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")

# 导出为PNG图片
fig.write_image("scatter_iris.png", width=800, height=600)

# 导出为SVG图片
fig.write_image("scatter_iris.svg")

# 导出为PDF文件
fig.write_image("scatter_iris.pdf")
```

### 8.3 在Jupyter Notebook中显示

```python
import plotly.express as px

# 创建图表
df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")

# 在Jupyter Notebook中显示（默认就是交互式的）
fig.show()

# 或者以静态图片形式显示
fig.show("png")
```

## 九、实战练习：电商销售数据分析

### 9.1 数据准备

```python
import pandas as pd
import numpy as np

# 创建模拟的电商销售数据
dates = pd.date_range('2023-01-01', periods=30)
categories = ['电子产品', '服装', '食品', '家居用品', '图书']

np.random.seed(42)
sales_data = pd.DataFrame({
    'date': np.random.choice(dates, size=200),
    'category': np.random.choice(categories, size=200),
    'amount': np.random.randint(100, 10000, size=200),
    'quantity': np.random.randint(1, 10, size=200),
    'region': np.random.choice(['华东', '华北', '华南', '西南', '东北'], size=200)
})

# 数据预处理
sales_data['date'] = pd.to_datetime(sales_data['date'])
sales_data = sales_data.sort_values('date')

# 计算每日销售额
daily_sales = sales_data.groupby('date')['amount'].sum().reset_index()

# 按类别统计销售额
category_sales = sales_data.groupby('category')['amount'].sum().reset_index()

# 按地区统计销售额
region_sales = sales_data.groupby('region')['amount'].sum().reset_index()
```

### 9.2 销售数据分析与可视化

```python
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# 创建一个包含多个图表的仪表板
fig = make_subplots(rows=2, cols=2, 
                   subplot_titles=('每日销售额趋势', '各类别销售额占比', 
                                   '各地区销售额对比', '销售额与销量关系'))

# 1. 每日销售额趋势图
fig.add_trace(
    go.Scatter(x=daily_sales['date'], y=daily_sales['amount'], mode='lines+markers', name='销售额'),
    row=1, col=1
)

# 2. 各类别销售额占比饼图
fig.add_trace(
    go.Pie(labels=category_sales['category'], values=category_sales['amount'], name='销售额'),
    row=1, col=2
)

# 3. 各地区销售额对比柱状图
fig.add_trace(
    go.Bar(x=region_sales['region'], y=region_sales['amount'], name='销售额'),
    row=2, col=1
)

# 4. 销售额与销量关系散点图
fig.add_trace(
    go.Scatter(x=sales_data['quantity'], y=sales_data['amount'], mode='markers', 
              marker=dict(color=sales_data['category'].astype('category').cat.codes), 
              name='销售额vs销量'),
    row=2, col=2
)

# 更新布局
fig.update_layout(
    title_text='电商销售数据分析仪表板',
    height=800,
    width=1000,
    font=dict(family="SimHei", size=12),
    margin=dict(l=50, r=50, t=80, b=50)
)

# 更新坐标轴标签
fig.update_xaxes(title_text='日期', row=1, col=1)
fig.update_yaxes(title_text='销售额(元)', row=1, col=1)
fig.update_xaxes(title_text='地区', row=2, col=1)
fig.update_yaxes(title_text='销售额(元)', row=2, col=1)
fig.update_xaxes(title_text='销量', row=2, col=2)
fig.update_yaxes(title_text='销售额(元)', row=2, col=2)

# 显示图表
fig.show()

# 导出为HTML文件，便于分享
fig.write_html("电商销售数据分析仪表板.html")
```

## 十、资源推荐

1. **官方文档**：<mcurl name=