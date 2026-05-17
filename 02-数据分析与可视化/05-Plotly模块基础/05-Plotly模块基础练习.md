# Plotly模块基础练习

> 本练习旨在帮助你熟悉Plotly的基本绘图功能和交互特性，通过实践巩固所学知识。Plotly是一个功能强大的交互式数据可视化库，能够创建美观、可交互的图表！

## 一、基础练习

### 1.1 安装和基本导入

**任务：**
- 安装Plotly库
- 导入Plotly及其相关子模块
- 检查Plotly版本
- 创建并显示一个简单的图表

**提示：**
- 使用`pip install plotly`安装库
- 导入`plotly.express`和`plotly.graph_objects`
- 使用`plotly.__version__`检查版本
- 创建一个简单的折线图并使用`.show()`显示

**参考答案：**
```python
# 安装Plotly（在命令行执行）
# pip install plotly>=5.0.0

# 导入库
import plotly
import plotly.express as px
import plotly.graph_objects as go

# 检查版本
print(f"Plotly版本: {plotly.__version__}")

# 创建并显示简单图表
fig = px.line(x=[1, 2, 3, 4], y=[10, 15, 13, 17], title="简单折线图")
fig.show()
```

### 1.2 Plotly Express基础图表

**任务：**
- 使用Plotly Express创建散点图
- 创建线图
- 创建柱状图
- 创建饼图
- 为每个图表添加标题和标签

**提示：**
- 使用`px.scatter()`, `px.line()`, `px.bar()`, `px.pie()`创建各种图表
- 使用`title`参数添加标题
- 使用`labels`参数自定义轴标签
- 使用内置数据集`px.data.iris()`, `px.data.stocks()`等

**参考答案：**
```python
import plotly.express as px

# 1. 创建散点图
df_iris = px.data.iris()
fig1 = px.scatter(df_iris, x="sepal_width", y="sepal_length", color="species",
                 title="鸢尾花萼片尺寸关系图",
                 labels={"sepal_width": "萼片宽度", "sepal_length": "萼片长度", "species": "品种"})
fig1.show()

# 2. 创建线图
df_stocks = px.data.stocks()
fig2 = px.line(df_stocks, x="date", y=["GOOG", "AAPL"],
              title="谷歌和苹果股价走势",
              labels={"date": "日期", "value": "股价"})
fig2.show()

# 3. 创建柱状图
df_medals = px.data.medals_long()
fig3 = px.bar(df_medals, x="nation", y="count", color="medal",
             title="各国奖牌数量对比",
             labels={"nation": "国家", "count": "奖牌数", "medal": "奖牌类型"})
fig3.show()

# 4. 创建饼图
df_gap = px.data.gapminder().query("year == 2007")
fig4 = px.pie(df_gap, values="pop", names="continent",
             title="2007年各大洲人口分布",
             labels={"pop": "人口", "continent": "大洲"})
fig4.show()
```

### 1.3 使用Graph Objects创建图表

**任务：**
- 使用`plotly.graph_objects`创建散点图
- 创建多条线的折线图
- 创建分组柱状图
- 添加图例和标题

**提示：**
- 使用`go.Figure()`创建图表对象
- 使用`add_trace()`添加数据系列
- 使用`update_layout()`设置布局
- 使用`go.Scatter()`, `go.Bar()`等创建不同类型的图表

**参考答案：**
```python
import plotly.graph_objects as go
import numpy as np

# 创建数据
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# 创建图表
fig = go.Figure()

# 添加散点图
data_points = np.random.randn(20, 2)
fig.add_trace(go.Scatter(
    x=data_points[:, 0], y=data_points[:, 1],
    mode='markers',
    name='随机数据点'
))

# 添加线图
fig.add_trace(go.Scatter(
    x=x, y=y1,
    mode='lines',
    name='正弦函数'
))

# 添加另一条线
fig.add_trace(go.Scatter(
    x=x, y=y2,
    mode='lines+markers',
    name='余弦函数'
))

# 更新布局
fig.update_layout(
    title='使用Graph Objects创建的图表',
    xaxis_title='X轴',
    yaxis_title='Y轴',
    legend_title='图例'
)

fig.show()
```

## 二、进阶练习

### 2.1 创建子图

**任务：**
- 使用`make_subplots()`创建一个2x2的子图布局
- 在每个子图中创建不同类型的图表
- 为每个子图添加标题
- 设置整体布局标题

**提示：**
- 使用`from plotly.subplots import make_subplots`导入子图函数
- 使用`rows`和`cols`参数设置子图网格
- 使用`subplot_titles`参数设置每个子图的标题
- 使用`row`和`col`参数指定添加图表的位置

**参考答案：**
```python
from plotly.subplots import make_subplots
import plotly.graph_objects as go
import numpy as np
import pandas as pd

# 创建子图
fig = make_subplots(rows=2, cols=2, 
                   subplot_titles=('散点图', '线图', '柱状图', '箱线图'))

# 1. 添加散点图
x_scatter = np.random.rand(50)
y_scatter = np.random.rand(50)
fig.add_trace(
    go.Scatter(x=x_scatter, y=y_scatter, mode='markers', showlegend=False),
    row=1, col=1
)

# 2. 添加线图
x_line = np.linspace(0, 10, 100)
y_line = np.sin(x_line)
fig.add_trace(
    go.Scatter(x=x_line, y=y_line, mode='lines', showlegend=False),
    row=1, col=2
)

# 3. 添加柱状图
x_bar = ['A', 'B', 'C', 'D', 'E']
y_bar = [10, 15, 7, 12, 9]
fig.add_trace(
    go.Bar(x=x_bar, y=y_bar, showlegend=False),
    row=2, col=1
)

# 4. 添加箱线图
box_data = [np.random.normal(0, 1, 50),
            np.random.normal(1, 1, 50),
            np.random.normal(2, 1, 50)]
fig.add_trace(
    go.Box(y=box_data[0], showlegend=False),
    row=2, col=2
)

# 更新整体布局
fig.update_layout(
    title='Plotly子图示例',
    height=600,
    width=800,
    showlegend=False
)

# 更新子图的坐标轴标题
fig.update_xaxes(title_text='X轴', row=1, col=1)
fig.update_yaxes(title_text='Y轴', row=1, col=1)
fig.update_xaxes(title_text='X轴', row=1, col=2)
fig.update_yaxes(title_text='Y轴', row=1, col=2)
fig.update_xaxes(title_text='类别', row=2, col=1)
fig.update_yaxes(title_text='值', row=2, col=1)

fig.show()
```

### 2.2 自定义图表样式

**任务：**
- 创建一个散点图
- 自定义点的大小、颜色和形状
- 设置图表背景色和标题样式
- 自定义坐标轴样式
- 添加网格线

**提示：**
- 使用`marker`参数自定义点的样式
- 使用`layout`的各种参数自定义图表外观
- 使用`update_layout()`更新布局设置
- 使用`update_xaxes()`和`update_yaxes()`更新坐标轴设置

**参考答案：**
```python
import plotly.express as px
import numpy as np

# 创建数据
data = pd.DataFrame({
    'x': np.random.rand(100),
    'y': np.random.rand(100),
    'size': np.random.randint(10, 100, 100),
    'category': np.random.choice(['A', 'B', 'C'], 100)
})

# 创建散点图
fig = px.scatter(data, x='x', y='y', size='size', color='category',
                title='自定义样式的散点图')

# 自定义图表样式
fig.update_layout(
    # 标题样式
    title={
        'text': '自定义样式的散点图',
        'font': {
            'size': 24,
            'color': '#333'
        },
        'y': 0.95,
        'x': 0.5,
        'xanchor': 'center',
        'yanchor': 'top'
    },
    # 背景颜色
    plot_bgcolor='#f5f5f5',
    paper_bgcolor='white',
    # 图例样式
    legend={
        'title': '类别',
        'font': {'size': 14},
        'bgcolor': 'rgba(255, 255, 255, 0.8)',
        'bordercolor': 'rgba(0, 0, 0, 0.2)',
        'borderwidth': 1
    },
    # 图表边距
    margin={
        'l': 60,
        'r': 20,
        't': 80,
        'b': 60
    }
)

# 自定义坐标轴样式
fig.update_xaxes(
    title='X轴',
    titlefont={'size': 16},
    tickfont={'size': 12},
    gridcolor='rgba(200, 200, 200, 0.5)',
    gridwidth=1,
    showgrid=True
)

fig.update_yaxes(
    title='Y轴',
    titlefont={'size': 16},
    tickfont={'size': 12},
    gridcolor='rgba(200, 200, 200, 0.5)',
    gridwidth=1,
    showgrid=True
)

# 自定义点的样式
fig.update_traces(
    marker=dict(
        line=dict(width=1, color='white'),
        opacity=0.8
    )
)

fig.show()
```

### 2.3 添加交互功能

**任务：**
- 创建一个时间序列图表
- 添加滑块控件用于时间范围选择
- 添加按钮控件用于数据筛选
- 添加自定义悬停信息

**提示：**
- 使用`updatemenus`添加按钮控件
- 使用`rangeslider`添加滑块控件
- 使用`hovertemplate`自定义悬停信息
- 按钮的`args`参数可以传递更新图表的指令

**参考答案：**
```python
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# 创建时间序列数据
dates = pd.date_range('2023-01-01', periods=100)
values = np.random.randn(100).cumsum()
values2 = np.random.randn(100).cumsum() + 50  # 偏移50的另一条线

# 创建图表
fig = go.Figure()

# 添加第一条线
fig.add_trace(
    go.Scatter(x=dates, y=values, mode='lines', name='数据1')
)

# 添加第二条线
fig.add_trace(
    go.Scatter(x=dates, y=values2, mode='lines', name='数据2')
)

# 添加自定义悬停信息
fig.update_traces(
    hovertemplate=
    '<b>日期:</b> %{x}<br>' +
    '<b>值:</b> %{y:.2f}<br>' +
    '<extra></extra>'
)

# 添加滑块控件
fig.update_layout(
    xaxis=dict(
        rangeslider=dict(
            visible=True
        ),
        type="date"
    ),
    title='带交互控件的时间序列图',
    height=600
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
                    label="显示全部",
                    method="update",
                    args=[{"visible": [True, True]},
                          {"title": "带交互控件的时间序列图"}]
                ),
                dict(
                    label="只显示数据1",
                    method="update",
                    args=[{"visible": [True, False]},
                          {"title": "数据1的时间序列"}]
                ),
                dict(
                    label="只显示数据2",
                    method="update",
                    args=[{"visible": [False, True]},
                          {"title": "数据2的时间序列"}]
                )
            ]
        )
    ]
)

fig.show()
```

## 三、实战挑战

### 3.1 多维数据可视化仪表板

**任务：**
- 创建一个包含4个子图的仪表板
- 使用不同的图表类型展示多维数据
- 确保所有图表风格一致
- 添加交互功能使仪表板更加易用
- 导出为HTML文件

**数据字段参考：**
- 日期时间
- 不同产品类别的销售额
- 地区分布
- 用户满意度评分
- 销售数量

**要求：**
- 至少使用2种不同的图表类型（如线图、柱状图、散点图、饼图等）
- 添加适当的标题、图例和标签
- 自定义颜色和样式，保持整体美观
- 实现至少一种交互功能（如悬停信息、筛选按钮等）

### 3.2 股价数据分析与可视化

**任务：**
- 下载或创建一组股票价格数据
- 使用Plotly进行以下可视化分析：
  - 绘制股票价格的线图
  - 添加移动平均线（如5日、20日、60日均线）
  - 创建成交量柱状图
  - 分析股票价格波动范围（使用箱线图或小提琴图）
  - 创建股票间价格相关性的热力图
- 设计一个美观、专业的股票分析仪表板

**数据字段参考：**
- `date`：交易日期
- `open`：开盘价
- `high`：最高价
- `low`：最低价
- `close`：收盘价
- `volume`：成交量
- `symbol`：股票代码

**要求：**
- 使用子图布局将多个图表组合在一起
- 添加交互式控件（如时间范围选择器）
- 自定义颜色和样式，使用适合金融数据的配色方案
- 添加悬停信息显示详细数据
- 导出为HTML文件便于分享

### 3.3 城市空气质量监测数据可视化

**任务：**
- 创建一组模拟的城市空气质量监测数据
- 使用Plotly创建以下可视化：
  - 时间序列折线图显示不同污染物浓度变化
  - 散点图分析不同污染物之间的关系
  - 热力图展示不同时间点的污染状况
  - 地图可视化展示不同监测站点的污染分布
  - 仪表盘显示关键空气质量指标
- 设计一个直观、专业的环境监测数据可视化系统

**数据字段参考：**
- `datetime`：监测时间
- `pm25`：PM2.5浓度
- `pm10`：PM10浓度
- `so2`：二氧化硫浓度
- `no2`：二氧化氮浓度
- `o3`：臭氧浓度
- `temperature`：温度
- `humidity`：湿度
- `station_id`：监测站点ID
- `latitude`：纬度
- `longitude`：经度
- `city`：城市名称

**要求：**
- 使用子图创建综合性仪表板
- 添加交互式功能帮助用户探索数据
- 使用颜色编码表示污染程度（如绿色表示良好，红色表示严重污染）
- 添加适当的注释和说明
- 导出为HTML文件便于分享和嵌入到网页

## 四、学习建议

1. **理解两种API的区别**：Plotly提供了Express（简洁版）和Graph Objects（完整版）两种API，了解它们的适用场景和区别。

2. **掌握基础图表类型**：重点学习散点图、线图、柱状图、饼图、热力图等基本图表的创建方法。

3. **学会布局和样式自定义**：掌握如何通过`update_layout()`、`update_xaxes()`等函数自定义图表的外观和布局。

4. **探索交互功能**：Plotly的一大优势是交互式功能，学习如何添加滑块、按钮、悬停信息等交互元素。

5. **实践中学习**：通过实际项目练习Plotly的各种功能，尝试创建不同类型的可视化效果。

6. **查看官方文档和示例**：Plotly官网提供了丰富的示例和文档，是学习的重要资源。

7. **学会导出和分享**：了解如何将Plotly图表导出为HTML、图片等格式，以及如何嵌入到网页或Notebook中。

通过不断练习和探索，你将能够熟练使用Plotly创建各种类型的交互式数据可视化图表，为数据分析工作增添亮点！