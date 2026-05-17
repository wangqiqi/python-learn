# Bokeh模块基础练习

> Bokeh是一个功能强大的Python交互式可视化库，专为Web浏览器设计。通过这些练习，你将掌握Bokeh的基本绘图语法、交互功能和高级应用，能够创建各种交互式图表和数据可视化仪表盘。

## 一、基础练习

### 练习1：创建简单的Bokeh图表

**目标：** 学习Bokeh的基本绘图流程，创建第一个交互式图表。

**要求：**
1. 导入必要的Bokeh模块
2. 创建一个简单的折线图，展示y = sin(x)的函数曲线
3. 设置适当的标题、坐标轴标签
4. 设置图表大小为800x400像素
5. 将图表保存为HTML文件

**提示：** 使用`numpy`生成数据点，使用`figure`创建图表，使用`line`添加线条。

**参考答案：**
```python
import numpy as np
from bokeh.plotting import figure, show, output_file

# 设置输出文件
output_file("sin_curve.html")

# 生成数据
x = np.linspace(0, 2*np.pi, 100)
y = np.sin(x)

# 创建图表
p = figure(title="正弦曲线", x_axis_label='X轴', y_axis_label='Y轴',
          plot_width=800, plot_height=400)

# 添加线条
p.line(x, y, line_width=2, color='blue')

# 显示图表
show(p)
```

### 练习2：使用ColumnDataSource

**目标：** 掌握Bokeh中ColumnDataSource的使用方法，这是Bokeh数据可视化的核心数据结构。

**要求：**
1. 创建一个包含x、y、color和name字段的字典数据
2. 将字典数据转换为ColumnDataSource对象
3. 使用ColumnDataSource创建散点图
4. 为每个数据点设置不同的颜色和大小
5. 添加悬停工具，显示每个点的名称和坐标

**提示：** 使用`ColumnDataSource`类将字典数据转换为Bokeh可用的数据源。

**参考答案：**
```python
from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, HoverTool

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

# 创建图表
p = figure(title="使用ColumnDataSource的散点图", x_axis_label='X轴', y_axis_label='Y轴')

# 添加散点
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

### 练习3：创建不同类型的图表

**目标：** 学习创建Bokeh中常见的不同类型图表，如柱状图和饼图。

**要求：**
1. 创建一个柱状图，显示5个不同类别的数据值
2. 创建一个饼图，显示4个部分的占比情况
3. 为图表添加适当的标题、标签和交互功能

**提示：**
- 使用`vbar`方法创建柱状图
- Bokeh没有直接的饼图函数，可以使用`wedge`方法创建饼图
- 计算每个部分的起始角度和结束角度

**参考答案：**
```python
from bokeh.plotting import figure, show, output_file
import math

# 设置输出文件
output_file("different_charts.html")

# 创建柱状图数据
categories = ['类别A', '类别B', '类别C', '类别D', '类别E']
values = [10, 25, 15, 20, 30]

# 创建柱状图
p1 = figure(title="柱状图示例", x_axis_label='类别', y_axis_label='值',
           x_range=categories, plot_width=400, plot_height=300)
p1.vbar(x=categories, top=values, width=0.5, fill_color='blue')

# 创建饼图数据
data = {
    'categories': ['类别1', '类别2', '类别3', '类别4'],
    'values': [25, 30, 20, 25],
    'colors': ['red', 'green', 'blue', 'orange']
}

# 计算角度
angles = [2 * math.pi * value / sum(data['values']) for value in data['values']]
start_angles = [sum(angles[:i]) for i in range(len(angles))]
end_angles = [start + angle for start, angle in zip(start_angles, angles)]

# 创建饼图
p2 = figure(title="饼图示例", toolbar_location=None, 
           tools="hover", tooltips="@categories: @values")

# 添加楔形图（饼图）
for i in range(len(data['categories'])):
    p2.wedge(x=0, y=0, radius=1, start_angle=start_angles[i], 
           end_angle=end_angles[i], fill_color=data['colors'][i], 
           legend_label=data['categories'][i], line_color='white')

# 设置饼图属性
p2.axis.visible = False
p2.grid.visible = False

# 显示图表
from bokeh.layouts import row
show(row(p1, p2))
```

## 二、进阶练习

### 练习4：自定义悬停工具提示

**目标：** 学习如何自定义Bokeh中的悬停工具提示，创建更丰富的交互体验。

**要求：**
1. 创建一个包含产品信息的数据集，包括产品名称、价格、库存和坐标
2. 使用ColumnDataSource存储数据
3. 创建散点图，每个点代表一个产品
4. 自定义悬停工具提示，显示产品的详细信息，包括格式化的价格显示
5. 添加HTML样式到工具提示中，使其更加美观

**提示：** 使用HTML字符串定义工具提示的内容和样式。

**参考答案：**
```python
from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, HoverTool
import pandas as pd

# 设置输出文件
output_file("custom_tooltip.html")

# 创建数据
products_data = {
    'x': [1, 2, 3, 4, 5],
    'y': [6, 7, 2, 4, 5],
    'name': ['智能手机', '笔记本电脑', '平板电脑', '智能手表', '耳机'],
    'price': [2999, 5999, 3299, 1299, 799],
    'stock': [50, 30, 40, 20, 60],
    'brand': ['品牌A', '品牌B', '品牌C', '品牌D', '品牌E']
}

df = pd.DataFrame(products_data)

# 创建ColumnDataSource
source = ColumnDataSource(df)

# 创建图表
p = figure(title="产品数据可视化", x_axis_label='X轴', y_axis_label='Y轴')

# 添加散点
p.circle(x='x', y='y', size=15, fill_color='blue', source=source)

# 创建自定义悬停工具
hover = HoverTool()
hover.tooltips = """
<div style="font-family: Arial, sans-serif;">
    <div style="font-size: 16px; font-weight: bold; color: #333;">@name</div>
    <div>品牌: @brand</div>
    <div>价格: ¥@price{,}</div>
    <div>库存: @stock 件</div>
    <div>位置: (@x, @y)</div>
</div>
"""

# 添加悬停工具到图表
p.add_tools(hover)

# 显示图表
show(p)
```

### 练习5：创建多图表布局

**目标：** 学习如何使用Bokeh的布局功能，将多个图表组合成一个完整的可视化仪表盘。

**要求：**
1. 创建四个不同的图表，展示不同类型的数据
2. 使用`gridplot`函数将这四个图表组合成2x2的网格布局
3. 确保每个图表都有适当的标题和标签

**提示：** 使用`bokeh.layouts`模块中的`gridplot`函数。

**参考答案：**
```python
from bokeh.plotting import figure, show, output_file
from bokeh.layouts import gridplot
import numpy as np

# 设置输出文件
output_file("grid_layout.html")

# 创建数据
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.tan(x)
y4 = np.exp(x/10) - 1

# 创建四个图表
p1 = figure(title="正弦函数", width=400, height=300)
p1.line(x, y1, line_width=2, color='red')

p2 = figure(title="余弦函数", width=400, height=300)
p2.line(x, y2, line_width=2, color='blue')

p3 = figure(title="正切函数", width=400, height=300, y_range=(-10, 10))
p3.line(x, y3, line_width=2, color='green')

p4 = figure(title="指数函数", width=400, height=300)
p4.line(x, y4, line_width=2, color='orange')

# 使用gridplot布局（网格排列）
grid_layout = gridplot([[p1, p2], [p3, p4]])

# 显示网格布局
show(grid_layout)
```

### 练习6：热力图可视化

**目标：** 学习如何使用Bokeh创建热力图，用于展示二维数据的分布情况。

**要求：**
1. 创建一个二维数组，表示某种数据的分布
2. 使用Bokeh的`rect`方法创建热力图
3. 添加颜色条，显示颜色对应的数值范围
4. 设置适当的标题和标签

**提示：** 使用`LinearColorMapper`将数据值映射到颜色。

**参考答案：**
```python
from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, LinearColorMapper, ColorBar
import numpy as np
import pandas as pd

# 设置输出文件
output_file("heatmap.html")

# 创建数据
x = np.linspace(0, 10, 20)
y = np.linspace(0, 10, 20)
xx, yy = np.meshgrid(x, y)
zz = np.sin(xx) * np.cos(yy)  # 创建一个二维正弦余弦函数作为示例数据

# 转换为DataFrame
df = pd.DataFrame({
    'x': xx.flatten(),
    'y': yy.flatten(),
    'z': zz.flatten()
})

# 创建ColumnDataSource
source = ColumnDataSource(df)

# 创建颜色映射器
color_mapper = LinearColorMapper(palette="Viridis256", 
                                low=df['z'].min(), high=df['z'].max())

# 创建图表
p = figure(title="热力图示例", x_axis_label='X轴', y_axis_label='Y轴',
          x_range=(0, 10), y_range=(0, 10))

# 添加矩形（热力图）
# 注意：使用x和y作为中心坐标，需要调整宽度和高度
p.rect(x='x', y='y', width=0.5, height=0.5, source=source,
      fill_color={'field': 'z', 'transform': color_mapper},
      line_color=None)

# 添加颜色条
color_bar = ColorBar(color_mapper=color_mapper, label_standoff=12, location=(0, 0))
p.add_layout(color_bar, 'right')

# 显示图表
show(p)
```

## 三、实战挑战

### 挑战1：创建交互式波形演示应用

**目标：** 创建一个具有交互控件的Bokeh应用，允许用户调整波形的参数。

**要求：**
1. 创建一个显示正弦波形的图表
2. 添加两个滑块控件，分别用于调整波形的频率和振幅
3. 添加一个下拉菜单，用于选择波形的颜色
4. 实现回调函数，当用户调整控件时，实时更新图表

**提示：**
- 这个应用需要在Bokeh服务器模式下运行
- 使用`bokeh serve --show filename.py`命令运行应用
- 使用`Slider`和`Select`创建控件
- 定义回调函数来响应控件值的变化

**参考答案：**
```python
# 保存为wave_app.py，然后使用bokeh serve --show wave_app.py运行

from bokeh.io import curdoc
from bokeh.plotting import figure
from bokeh.models import ColumnDataSource, Slider, Select
from bokeh.layouts import column
import numpy as np

# 创建初始数据
def create_data(frequency=1.0, amplitude=1.0):
    x = np.linspace(0, 10, 500)
    y = amplitude * np.sin(frequency * x)
    return ColumnDataSource(data=dict(x=x, y=y))

# 创建数据源
source = create_data()

# 创建图表
p = figure(title="交互式波形演示", width=800, height=400,
           y_range=(-5, 5))

# 添加线条
line = p.line('x', 'y', source=source, line_width=2, color="blue")

# 创建滑块控件
frequency_slider = Slider(title="频率", value=1.0, start=0.1, end=5.0, step=0.1)
amplitude_slider = Slider(title="振幅", value=1.0, start=0.1, end=5.0, step=0.1)

# 创建下拉菜单
color_select = Select(title="线条颜色", value="blue", 
                     options=["blue", "red", "green", "orange", "purple"])

# 定义回调函数
def update_data(attrname, old, new):
    # 获取控件的当前值
    frequency = frequency_slider.value
    amplitude = amplitude_slider.value
    color = color_select.value
    
    # 更新数据
    new_data = create_data(frequency, amplitude)
    source.data = new_data.data
    
    # 更新线条颜色
    line.glyph.line_color = color

# 将回调函数关联到控件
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

# 添加布局到文档
curdoc().add_root(layout)
curdoc().title = "交互式波形演示"
```

### 挑战2：电商销售数据可视化仪表盘

**目标：** 创建一个综合的电商销售数据可视化仪表盘，展示多个维度的数据可视化结果。

**要求：**
1. 创建模拟的电商销售数据，包括日期、产品类别、销售额、销售量和地区等字段
2. 计算每日销售额趋势
3. 按产品类别统计销售额
4. 按地区统计销售额占比
5. 创建三个不同的图表：趋势图、柱状图和饼图
6. 将这三个图表组合成一个完整的仪表盘布局
7. 为每个图表添加适当的交互功能

**提示：** 使用Pandas进行数据处理和分析，然后使用Bokeh进行可视化。

**参考答案：**
```python
from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, HoverTool
from bokeh.layouts import column, row
from bokeh.palettes import Category10
import numpy as np
import pandas as pd
import math

# 设置输出文件
output_file("sales_dashboard.html")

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

## 四、学习建议

1. **循序渐进学习：** Bokeh有一定的学习曲线，建议先掌握基础绘图，再学习交互功能和服务器应用。

2. **多实践多练习：** 尝试使用Bokeh可视化自己的数据集，实践是掌握Bokeh的最佳方式。

3. **参考官方文档：** Bokeh的官方文档非常详细，包含大量示例和教程，可以帮助你解决遇到的问题。

4. **学习Bokeh服务器：** 如果你需要创建复杂的交互式应用，Bokeh服务器是一个强大的工具，值得深入学习。

5. **结合Pandas使用：** Bokeh与Pandas结合使用可以实现更强大的数据处理和可视化功能。

6. **关注性能优化：** 当处理大型数据集时，注意使用ColumnDataSource和其他优化技巧来提高性能。

通过这些练习，相信你已经掌握了Bokeh的基本使用方法和高级技巧。继续探索和实践，你将能够创建更加专业和复杂的数据可视化应用！