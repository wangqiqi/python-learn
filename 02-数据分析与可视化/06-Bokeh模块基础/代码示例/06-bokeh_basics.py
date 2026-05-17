# Bokeh基础代码示例

# 导入必要的模块
from bokeh.plotting import figure, show, output_file, output_notebook
from bokeh.models import ColumnDataSource, HoverTool, Slider, Select, Button
from bokeh.models import Range1d, LinearAxis
from bokeh.models.widgets import DataTable, TableColumn
from bokeh.layouts import column, row, gridplot
from bokeh.palettes import Spectral10, Category10, Viridis256
from bokeh.themes import Theme
import numpy as np
import pandas as pd
import math

# 设置输出模式
# 输出到HTML文件
output_file("bokeh_examples.html")

# 如果在Jupyter Notebook中运行，可以使用以下代码
# output_notebook()

# ==========================================
# 1. 基础绘图示例
# ==========================================

def basic_plot_example():
    """创建基本的Bokeh图表"""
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

# ==========================================
# 2. 使用ColumnDataSource
# ==========================================

def column_data_source_example():
    """演示如何使用ColumnDataSource"""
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

# ==========================================
# 3. 不同类型的图表
# ==========================================

def scatter_plot_example():
    """创建散点图示例"""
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

def bar_chart_example():
    """创建柱状图示例"""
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

def pie_chart_example():
    """创建饼图示例（使用楔形图）"""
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

# ==========================================
# 4. 交互功能
# ==========================================

def hover_tooltip_example():
    """演示自定义悬停工具提示"""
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

# 注意：以下示例需要在Bokeh服务器模式下运行
# 可以保存为Python文件并使用bokeh serve --show filename.py运行

def interactive_controls_example():
    """演示如何添加交互控件（滑块、下拉菜单等）"""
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

    # 注意：在Bokeh服务器模式下，需要使用curdoc()添加布局
    # curdoc().add_root(layout)
    # curdoc().title = "交互式波形演示"

    # 为了在静态HTML中显示，我们只显示基本图表
    show(p)  # 注意：这只会显示静态图表，不会有交互控件

# ==========================================
# 5. 布局和组合图表
# ==========================================

def layouts_example():
    """演示不同的布局方式"""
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

    # 使用gridplot布局（网格排列）
    grid_layout = gridplot([[p1, p2], [p3, p4]])

    # 显示网格布局
    show(grid_layout)

# ==========================================
# 6. 高级图表示例
# ==========================================

def heatmap_example():
    """创建热力图示例"""
    # 创建数据
    x = np.linspace(0, 10, 20)
    y = np.linspace(0, 10, 20)
    xx, yy = np.meshgrid(x, y)
    zz = np.sin(xx) * np.cos(yy)

    # 转换为DataFrame
    df = pd.DataFrame({
        'x': xx.flatten(),
        'y': yy.flatten(),
        'z': zz.flatten()
    })

    # 创建ColumnDataSource
    source = ColumnDataSource(df)

    # 创建图表
    p = figure(title="热力图示例", x_axis_label='X轴', y_axis_label='Y轴',
              x_range=(0, 10), y_range=(0, 10))

    # 添加矩形（热力图）
    p.rect(x='x', y='y', width=0.5, height=0.5, source=source,
          fill_color={'field': 'z', 'transform': LinearColorMapper(palette=Viridis256, 
                      low=df['z'].min(), high=df['z'].max())},
          line_color=None)

    # 添加颜色条
    color_bar = ColorBar(color_mapper=LinearColorMapper(palette=Viridis256, 
                        low=df['z'].min(), high=df['z'].max()),
                        label_standoff=12, location=(0, 0))
    p.add_layout(color_bar, 'right')

    show(p)

# ==========================================
# 7. 综合示例：销售数据可视化仪表盘
# ==========================================

def sales_dashboard_example():
    """创建电商销售数据可视化仪表盘"""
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

# 注意：为了运行热力图示例，需要导入缺少的模块
# 这些导入应该放在文件的顶部
from bokeh.models import LinearColorMapper, ColorBar

# 运行示例
if __name__ == "__main__":
    # 你可以取消注释下面的函数调用来运行特定的示例
    basic_plot_example()
    # column_data_source_example()
    # scatter_plot_example()
    # bar_chart_example()
    # pie_chart_example()
    # hover_tooltip_example()
    # interactive_controls_example()
    # layouts_example()
    # heatmap_example()
    # sales_dashboard_example()