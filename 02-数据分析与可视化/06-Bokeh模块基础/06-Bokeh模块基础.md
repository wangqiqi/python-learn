# Bokeh模块基础

> Bokeh是一个强大的Python交互式可视化库，专为Web浏览器设计。它提供了优雅、简洁的语法来创建各种交互式图表和数据应用，让你的数据可视化更加生动和直观！

## 一、Bokeh简介

Bokeh是一个开源的Python数据可视化库，其主要特点包括：

- **交互式图表**：支持缩放、平移、悬停显示详情、选择区域等交互操作
- **Web友好**：生成的图表可以在浏览器中显示，无需安装额外插件
- **现代化界面**：采用现代Web技术，图表美观、响应迅速
- **灵活的布局**：支持复杂的多图表布局和仪表盘创建
- **大数据支持**：可以处理和可视化大型数据集
- **服务器端交互**：支持服务器端回调，实现复杂的交互逻辑

## 二、学习目标

通过本教程的学习，你将能够：

1. 了解Bokeh的基本架构和工作原理
2. 掌握Bokeh的基本绘图语法
3. 创建各种类型的交互式图表
4. 自定义图表样式和交互行为
5. 构建多图表布局和仪表盘
6. 了解Bokeh服务器的基本使用

## 三、安装与导入

### 安装Bokeh

在命令行中执行以下命令安装Bokeh：

```bash
pip install bokeh>=3.2.0
```

### 导入库

Bokeh有几个主要的模块，我们可以根据需要导入：

```python
# 导入Bokeh的核心模块
from bokeh.plotting import figure, show, output_file, output_notebook

# 导入Bokeh的布局模块
from bokeh.layouts import column, row, gridplot

# 导入Bokeh的模型和工具
from bokeh.models import ColumnDataSource, HoverTool, Slider, Button, Select
from bokeh.models.widgets import DataTable, TableColumn

# 导入Bokeh的颜色和主题
from bokeh.palettes import Spectral10, Category20
from bokeh.themes import Theme

# 导入Bokeh的服务器相关模块
from bokeh.io import curdoc
from bokeh.application import Application
from bokeh.application.handlers import FunctionHandler
```

## 四、Bokeh基础绘图

### 4.1 创建第一个Bokeh图表

```python
# 导入必要的模块
from bokeh.plotting import figure, show, output_file

# 设置输出文件
output_file("first_bokeh_plot.html")

# 创建图表对象
p = figure(title="简单折线图", x_axis_label='X轴', y_axis_label='Y轴',
           plot_width=800, plot_height=400)

# 添加数据
x = [1, 2, 3, 4, 5]
y = [6, 7, 2, 4, 5]

# 添加线条
p.line(x, y, line_width=2, color='red', legend_label='数据1')

# 添加散点
p.circle(x, y, size=10, fill_color='blue', legend_label='数据点')

# 显示图表
show(p)
```

### 4.2 使用ColumnDataSource

ColumnDataSource是Bokeh中用于存储数据的主要数据结构，它类似于Pandas的DataFrame，提供了高效的数据访问和更新机制。

```python
from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource
import pandas as pd

# 设置输出文件
output_file("column_data_source.html")

# 创建数据
data = {
    'x': [1, 2, 3, 4, 5],
    'y': [6, 7, 2, 4, 5],
    'color': ['red', 'green', 'blue', 'orange', 'purple'],
    'size': [10, 15, 20, 15, 10],
    'name': ['点1', '点2', '点3', '点4', '点5']
}

# 创建ColumnDataSource
source = ColumnDataSource(data=data)

# 创建图表对象
p = figure(title="使用ColumnDataSource的图表", x_axis_label='X轴', y_axis_label='Y轴')

# 使用ColumnDataSource添加散点
p.circle(x='x', y='y', size='size', color='color', source=source, legend_field='name')

# 添加悬停工具
hover = HoverTool()
hover.tooltips = [
    ("名称", "@name"),
    ("坐标", "(@x, @y)"),
    ("大小", "@size")
]
p.add_tools(hover)

# 显示图表
show(p)
```

### 4.3 创建不同类型的图表

#### 4.3.1 散点图

```python
from bokeh.plotting import figure, show, output_file
import numpy as np

output_file("scatter_plot.html")

# 生成随机数据
np.random.seed(42)
N = 100
x = np.random.random(size=N) * 100
y = np.random.random(size=N) * 100
sizes = np.random.random(size=N) * 40 + 10
colors = np.random.randint(0, 255, size=(N, 3))

# 创建图表
p = figure(title="散点图示例", x_axis_label='X轴', y_axis_label='Y轴')

# 添加散点
p.scatter(x, y, radius=sizes/200, fill_color=colors, fill_alpha=0.6,
         line_color='black', line_width=1)

show(p)
```

#### 4.3.2 柱状图

```python
from bokeh.plotting import figure, show, output_file

output_file("bar_chart.html")

# 创建数据
categories = ['类别A', '类别B', '类别C', '类别D', '类别E']
values = [10, 25, 15, 20, 30]

# 创建图表
p = figure(title="柱状图示例", x_axis_label='类别', y_axis_label='值',
           x_range=categories, plot_width=800)

# 添加柱状图
bars = p.vbar(x=categories, top=values, width=0.5, fill_color='blue', 
             line_color='black', line_width=1)

# 添加悬停工具
hover = HoverTool()
hover.tooltips = [
    ("类别", "@x"),
    ("值", "@top")
]
p.add_tools(hover)

show(p)
```

#### 4.3.3 饼图

Bokeh没有直接的饼图函数，但我们可以使用楔形图（wedge）来创建饼图：

```python
from bokeh.plotting import figure, show, output_file
import math

output_file("pie_chart.html")

# 创建数据
data = {
    'categories': ['类别A', '类别B', '类别C', '类别D'],
    'values': [25, 30, 20, 25],
    'colors': ['red', 'green', 'blue', 'orange']
}

# 计算角度
angles = [2 * math.pi * value / sum(data['values']) for value in data['values']]
start_angles = [sum(angles[:i]) for i in range(len(angles))]
end_angles = [start + angle for start, angle in zip(start_angles, angles)]

# 创建图表
p = figure(title="饼图示例", toolbar_location=None, 
           tools="hover", tooltips="@categories: @values")

# 添加楔形图（饼图）
for i in range(len(data['categories'])):
    p.wedge(x=0, y=0, radius=1, start_angle=start_angles[i], 
           end_angle=end_angles[i], fill_color=data['colors'][i], 
           legend_label=data['categories'][i], line_color='white')

# 设置图表属性
p.axis.visible = False
p.grid.visible = False

show(p)
```

## 五、交互功能

### 5.1 添加悬停工具

```python
from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, HoverTool
import pandas as pd

output_file("hover_tooltip.html")

# 创建数据
df = pd.DataFrame({
    'x': [1, 2, 3, 4, 5],
    'y': [6, 7, 2, 4, 5],
    'name': ['产品A', '产品B', '产品C', '产品D', '产品E'],
    'price': [100, 200, 150, 250, 300],
    'stock': [50, 30, 40, 20, 60]
})

# 创建ColumnDataSource
source = ColumnDataSource(df)

# 创建图表
p = figure(title="带悬停工具的图表", x_axis_label='X轴', y_axis_label='Y轴')

# 添加散点
p.circle(x='x', y='y', size=15, fill_color='blue', source=source)

# 创建自定义悬停工具
hover = HoverTool()
hover.tooltips = """
<div style="font-family: Arial, sans-serif;">
    <div style="font-size: 16px; font-weight: bold;">@name</div>
    <div>价格: $@price{0,0}</div>
    <div>库存: @stock 件</div>
    <div>位置: (@x, @y)</div>
</div>
"""

# 添加悬停工具到图表
p.add_tools(hover)

show(p)
```

### 5.2 添加交互控件

Bokeh提供了各种交互控件，如滑块、按钮、下拉菜单等，可以用于控制图表的显示。

```python
from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, Slider, Select
from bokeh.layouts import column
from bokeh.io import curdoc
import numpy as np

# 仅在Bokeh服务器模式下有效，这里仅展示代码结构

# 创建数据
def create_data(frequency=1, amplitude=1):
    x = np.linspace(0, 10, 500)
    y = amplitude * np.sin(frequency * x)
    return ColumnDataSource(data=dict(x=x, y=y))

# 创建初始数据
source = create_data()

# 创建图表
p = figure(title="交互式波形图", x_axis_label='X轴', y_axis_label='Y轴',
          y_range=(-5, 5))

# 添加线条
p.line('x', 'y', source=source, line_width=2)

# 创建滑块控件
frequency_slider = Slider(title="频率", value=1.0, start=0.1, end=5.0, step=0.1)
amplitude_slider = Slider(title="振幅", value=1.0, start=0.1, end=5.0, step=0.1)

# 创建下拉菜单
color_select = Select(title="线条颜色", value="blue", 
                     options=["blue", "red", "green", "orange", "purple"])

# 定义回调函数
def update_data(attrname, old, new):
    # 获取当前控件值
    frequency = frequency_slider.value
    amplitude = amplitude_slider.value
    color = color_select.value
    
    # 更新数据
    new_source = create_data(frequency, amplitude)
    source.data = new_source.data
    
    # 更新线条颜色
    p.renderers[0].glyph.line_color = color

# 关联控件和回调函数
frequency_slider.on_change('value', update_data)
amplitude_slider.on_change('value', update_data)
color_select.on_change('value', update_data)

# 创建布局
layout = column(
    p,
    frequency_slider,
    amplitude_slider,
    color_select
)

# 在Bokeh服务器模式下，使用curdoc()添加布局
# curdoc().add_root(layout)
# curdoc().title = "交互式波形演示"

# 为了在静态HTML中显示，我们需要创建一个简单版本
output_file("interactive_controls.html")
show(p)  # 注意：这只会显示静态图表，不会有交互控件

# 要运行交互式版本，需要保存为Python文件并使用bokeh serve命令运行：
# bokeh serve --show filename.py
```

## 六、布局和组合图表

### 6.1 基本布局

```python
from bokeh.plotting import figure, show, output_file
from bokeh.layouts import column, row, gridplot
import numpy as np

output_file("layouts.html")

# 创建数据
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.sin(x + 1)
y4 = np.cos(x + 1)

# 创建四个图表
p1 = figure(title="图表1", width=400, height=300)
p1.line(x, y1, line_width=2, color='red')

p2 = figure(title="图表2", width=400, height=300)
p2.line(x, y2, line_width=2, color='blue')

p3 = figure(title="图表3", width=400, height=300)
p3.line(x, y3, line_width=2, color='green')

p4 = figure(title="图表4", width=400, height=300)
p4.line(x, y4, line_width=2, color='orange')

# 使用column布局（垂直排列）
column_layout = column(p1, p2)

# 使用row布局（水平排列）
row_layout = row(p1, p2)

# 使用gridplot布局（网格排列）
grid_layout = gridplot([[p1, p2], [p3, p4]])

# 显示网格布局
show(grid_layout)
```

### 6.2 创建仪表盘

```python
from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, HoverTool
from bokeh.layouts import column, row, gridplot
import numpy as np
import pandas as pd

output_file("dashboard.html")

# 创建示例数据
dates = pd.date_range('2023-01-01', periods=100)
sales_data = pd.DataFrame({
    'date': dates,
    'sales': np.random.randint(100, 1000, size=100),
    'visitors': np.random.randint(500, 5000, size=100),
    'conversion_rate': np.random.rand(100) * 0.2 + 0.01
})

# 创建产品类别数据
category_data = pd.DataFrame({
    'category': ['电子产品', '服装', '食品', '家居用品', '图书'],
    'sales': [35000, 25000, 15000, 20000, 10000],
    'profit': [12000, 8000, 4000, 6000, 3000]
})

# 创建ColumnDataSource
sales_source = ColumnDataSource(sales_data)
category_source = ColumnDataSource(category_data)

# 创建销售趋势图表
p1 = figure(title="每日销售额趋势", x_axis_label='日期', y_axis_label='销售额',
           x_axis_type='datetime', width=800, height=300)
p1.line('date', 'sales', source=sales_source, line_width=2, color='blue')
p1.add_tools(HoverTool(tooltips=[("销售额", "@sales")]))

# 创建访问量和转化率图表
p2 = figure(title="访问量和转化率", x_axis_label='日期', y_axis_label='访问量',
           x_axis_type='datetime', width=800, height=300)
p2.line('date', 'visitors', source=sales_source, line_width=2, color='green', 
        y_axis_label='访问量')

# 添加第二个Y轴
p2.extra_y_ranges = {"conversion": Range1d(start=0, end=0.25)}
p2.line('date', 'conversion_rate', source=sales_source, line_width=2, 
        color='red', y_range_name="conversion", legend_label="转化率")
p2.add_layout(LinearAxis(y_range_name="conversion", axis_label="转化率"), 'right')

# 创建产品类别销售额柱状图
p3 = figure(title="各产品类别销售额", x_axis_label='类别', y_axis_label='销售额',
           x_range=category_data['category'], width=400, height=300)
p3.vbar('category', top='sales', width=0.5, source=category_source, 
        fill_color='purple')

# 创建销售额和利润对比柱状图
p4 = figure(title="销售额和利润对比", x_axis_label='类别', y_axis_label='金额',
           x_range=category_data['category'], width=400, height=300)
p4.vbar('category', top='sales', width=0.3, source=category_source, 
        fill_color='blue', legend_label="销售额", alpha=0.7)
p4.vbar('category', top='profit', width=0.3, source=category_source, 
        fill_color='green', legend_label="利润", alpha=0.7, 
        x_offset=15, y_offset=0)

# 创建仪表盘布局
top_row = column(p1, p2)
bottom_row = row(p3, p4)
dashboard = column(top_row, bottom_row)

# 显示仪表盘
show(dashboard)
```

## 七、Bokeh服务器

Bokeh服务器允许你创建具有持续交互性的Web应用程序，可以在服务器端处理用户交互和更新图表。

### 7.1 简单的Bokeh服务器应用

```python
# 保存为app.py，然后使用bokeh serve --show app.py运行

from bokeh.io import curdoc
from bokeh.plotting import figure
from bokeh.models import ColumnDataSource, Slider
from bokeh.layouts import column
import numpy as np

# 创建初始数据
def create_data(frequency=1.0):
    x = np.linspace(0, 10, 500)
    y = np.sin(frequency * x)
    return ColumnDataSource(data=dict(x=x, y=y))

# 创建数据源
source = create_data()

# 创建图表
p = figure(title="Bokeh服务器示例", width=800, height=400,
           y_range=(-1.5, 1.5))

# 添加线条
p.line('x', 'y', source=source, line_width=2)

# 创建滑块控件
freq_slider = Slider(title="频率", value=1.0, start=0.1, end=5.0, step=0.1)

# 定义回调函数
def update_data(attrname, old, new):
    # 获取滑块的当前值
    frequency = freq_slider.value
    
    # 更新数据
    new_data = create_data(frequency)
    source.data = new_data.data

# 将回调函数关联到滑块
freq_slider.on_change('value', update_data)

# 创建布局
layout = column(freq_slider, p)

# 添加布局到文档
curdoc().add_root(layout)
curdoc().title = "Bokeh服务器演示"
```

### 7.2 运行Bokeh服务器

要运行上面的Bokeh服务器应用，需要在命令行中执行：

```bash
bokeh serve --show app.py
```

这将启动Bokeh服务器并在默认浏览器中打开应用。

## 八、实战练习：电商销售数据可视化

### 8.1 数据准备

```python
import numpy as np
import pandas as pd
from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, HoverTool
from bokeh.layouts import column, row
from bokeh.palettes import Category10

# 创建模拟的电商销售数据
dates = pd.date_range('2023-01-01', periods=30)
categories = ['电子产品', '服装', '食品', '家居用品', '图书']
regions = ['华东', '华北', '华南', '西南', '东北']

np.random.seed(42)
sales_data = pd.DataFrame({
    'date': np.random.choice(dates, size=200),
    'category': np.random.choice(categories, size=200),
    'amount': np.random.randint(100, 10000, size=200),
    'quantity': np.random.randint(1, 10, size=200),
    'region': np.random.choice(regions, size=200)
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

# 创建ColumnDataSource
daily_source = ColumnDataSource(daily_sales)
category_source = ColumnDataSource(category_sales)
region_source = ColumnDataSource(region_sales)
```

### 8.2 创建销售数据可视化仪表盘

```python
# 设置输出文件
output_file("sales_dashboard.html")

# 创建每日销售额趋势图表
p1 = figure(title="每日销售额趋势", x_axis_type='datetime',
           x_axis_label='日期', y_axis_label='销售额(元)',
           width=800, height=300)

# 添加线条和散点
p1.line('date', 'amount', source=daily_source, line_width=2, color='blue',
       legend_label='销售额')
p1.circle('date', 'amount', source=daily_source, fill_color='blue', 
         size=6, alpha=0.5)

# 添加悬停工具
hover1 = HoverTool(tooltips=[
    ("日期", "@date{%F}"),
    ("销售额", "@amount{,} 元")
], formatters={"@date": "datetime"})
p1.add_tools(hover1)

# 创建类别销售额柱状图
p2 = figure(title="各产品类别销售额", x_range=category_sales['category'],
           x_axis_label='类别', y_axis_label='销售额(元)',
           width=400, height=300)

p2.vbar('category', top='amount', width=0.5, source=category_source,
       fill_color=Category10[5])

# 添加悬停工具
hover2 = HoverTool(tooltips=[
    ("类别", "@category"),
    ("销售额", "@amount{,} 元")
])
p2.add_tools(hover2)

# 创建地区销售额饼图（使用楔形图）
# 计算角度
total_sales = region_sales['amount'].sum()
angles = [2 * np.pi * sales / total_sales for sales in region_sales['amount']]
start_angles = [sum(angles[:i]) for i in range(len(angles))]
end_angles = [start + angle for start, angle in zip(start_angles, angles)]

# 准备数据
pie_data = {
    'regions': region_sales['region'],
    'amounts': region_sales['amount'],
    'colors': Category10[5],
    'start_angles': start_angles,
    'end_angles': end_angles
}

pie_source = ColumnDataSource(pie_data)

p3 = figure(title="各地区销售额占比", width=400, height=300,
           tools="hover", toolbar_location=None)

# 添加楔形图
p3.wedge(x=0, y=0, radius=0.4, start_angle='start_angles', 
        end_angle='end_angles', fill_color='colors', legend_field='regions',
        source=pie_source, line_color='white')

# 设置图表属性
p3.axis.visible = False
p3.grid.visible = False

# 添加悬停工具
hover3 = HoverTool(tooltips=[
    ("地区", "@regions"),
    ("销售额", "@amounts{,} 元"),
    ("占比", "@amounts{%0.1f%%}")
], formatters={"@amounts": "printf"})
p3.add_tools(hover3)

# 创建仪表盘布局
top_row = p1
bottom_row = row(p2, p3)
dashboard = column(top_row, bottom_row)

# 显示仪表盘
show(dashboard)
```

## 九、资源推荐

1. **官方文档**：<mcurl name=