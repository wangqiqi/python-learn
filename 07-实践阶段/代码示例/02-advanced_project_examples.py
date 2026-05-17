#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""进阶实践项目示例代码

这个文件包含了以下进阶实践项目的示例代码：
1. 电商平台后端 (Django REST Framework)
2. 数据可视化大屏 (Plotly + Dash)

每个项目都提供了核心功能的实现示例，包括模型定义、视图、序列化器等。
"""

# ====================================================
# 电商平台后端示例代码
# ====================================================

# 以下是一个简化的电商平台后端示例，使用Django REST Framework实现

class EcommerceBackendExample:
    """电商平台后端示例"""
    
    def __init__(self):
        print("电商平台后端示例初始化")
        
    def run_demo(self):
        """运行电商平台后端演示"""
        print("运行电商平台后端演示")
        print("注意：这只是示例代码，实际运行需要Django项目环境")
        
        # 输出示例代码结构
        print("\n电商平台后端核心代码结构：")
        print("----------------------------------------")
        print("# 1. 商品模型示例")
        self._show_product_model_example()
        print("\n# 2. 商品序列化器示例")
        self._show_product_serializer_example()
        print("\n# 3. 商品视图集示例")
        self._show_product_viewset_example()
        print("\n# 4. 订单模型与视图示例")
        self._show_order_example()
        print("----------------------------------------")
    
    def _show_product_model_example(self):
        """展示商品模型示例代码"""
        code = """from django.db import models
from users.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, 
                              related_name='children', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, 
                                related_name='products')
    images = models.ImageField(upload_to='product_images/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, 
                              related_name='product_images')
    image = models.ImageField(upload_to='product_images/')
    is_primary = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.product.name} - Image""""
        print(code)
    
    def _show_product_serializer_example(self):
        """展示商品序列化器示例代码"""
        code = """from rest_framework import serializers
from .models import Product, Category, ProductImage
from users.serializers import UserSerializer

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'parent']

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'is_primary']

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    created_by = UserSerializer()
    product_images = ProductImageSerializer(many=True, read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'stock', 'category', 
                 'is_active', 'created_by', 'created_at', 'updated_at', 'product_images']

class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'stock', 'category', 
                 'is_active']"""
        print(code)
    
    def _show_product_viewset_example(self):
        """展示商品视图集示例代码"""
        code = """from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Product, Category
from .serializers import ProductSerializer, ProductCreateSerializer, CategorySerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [permissions.IsAdminUser]
        else:
            permission_classes = [permissions.AllowAny]
        return [permission() for permission in permission_classes]

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'price', 'is_active']
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'created_at', 'name']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ProductCreateSerializer
        return ProductSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [permissions.IsAuthenticated]
        else:
            permission_classes = [permissions.AllowAny]
        return [permission() for permission in permission_classes]
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)"""
        print(code)
    
    def _show_order_example(self):
        """展示订单模型与视图示例代码"""
        code = """# 订单模型
from django.db import models
from users.models import User
from products.models import Product

class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', '待支付'),
        ('paid', '已支付'),
        ('shipped', '已发货'),
        ('delivered', '已送达'),
        ('cancelled', '已取消'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    shipping_address = models.TextField()
    payment_method = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Order {self.id} - {self.user.username}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"{self.product.name} - {self.quantity}"

# 订单序列化器
from rest_framework import serializers
from .models import Order, OrderItem
from products.serializers import ProductSerializer

class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'quantity', 'price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'user', 'total_amount', 'status', 'shipping_address', 
                 'payment_method', 'created_at', 'updated_at', 'items']"""
        print(code)

# ====================================================
# 数据可视化大屏示例代码
# ====================================================

class DataVisualizationDashboardExample:
    """数据可视化大屏示例"""
    
    def __init__(self):
        print("数据可视化大屏示例初始化")
        
    def run_demo(self):
        """运行数据可视化大屏演示"""
        print("运行数据可视化大屏演示")
        print("注意：这只是示例代码，实际运行需要安装相关依赖")
        
        # 输出示例代码结构
        print("\n数据可视化大屏核心代码结构：")
        print("----------------------------------------")
        print("# 1. 基础大屏应用结构")
        self._show_basic_dashboard_structure()
        print("\n# 2. 销售趋势图表示例")
        self._show_sales_trend_chart()
        print("\n# 3. 区域销售分布图表示例")
        self._show_region_sales_chart()
        print("\n# 4. 实时数据更新示例")
        self._show_realtime_update_example()
        print("----------------------------------------")
    
    def _show_basic_dashboard_structure(self):
        """展示基础大屏应用结构示例代码"""
        code = """import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# 创建Dash应用
app = dash.Dash(__name__, suppress_callback_exceptions=True)
server = app.server

# 生成示例数据
def generate_sample_data():
    # 生成日期数据
    dates = [datetime.now() - timedelta(days=i) for i in range(365)][::-1]
    
    # 生成销售数据
    sales = np.random.randint(1000, 5000, size=365)
    # 添加趋势
    trend = np.linspace(0, 500, 365)
    seasonality = 1000 * np.sin(np.linspace(0, 4 * np.pi, 365))
    sales = sales + trend + seasonality
    sales = np.maximum(sales, 500)  # 确保销售额不为负
    
    # 创建数据框
    df = pd.DataFrame({
        'date': dates,
        'sales': sales,
    })
    
    return df

# 加载数据
df = generate_sample_data()

# 应用布局
app.layout = html.Div([
    html.H1("销售数据可视化大屏", className="text-center title"),
    
    # 主要内容区域
    html.Div([
        # 这里将放置各种图表组件
    ], className="content")
])

# 运行应用
if __name__ == '__main__':
    app.run_server(debug=True, port=8050)"""
        print(code)
    
    def _show_sales_trend_chart(self):
        """展示销售趋势图表示例代码"""
        code = """# 在app.layout中添加销售趋势图表
html.Div([
    html.H3("销售趋势"),
    dcc.Graph(
        id='sales-trend-chart',
        figure={
            'data': [
                go.Scatter(
                    x=df['date'],
                    y=df['sales'],
                    mode='lines',
                    name='销售额',
                    line=dict(color='#1f77b4', width=2)
                )
            ],
            'layout': go.Layout(
                height=400,
                margin=dict(l=40, r=20, t=20, b=40),
                xaxis=dict(title='日期'),
                yaxis=dict(title='销售额 (¥)'),
                template='plotly_white'
            )
        }
    ),
    
    # 时间范围选择器
    dcc.DatePickerRange(
        id='date-range-picker',
        min_date_allowed=df['date'].min(),
        max_date_allowed=df['date'].max(),
        start_date=df['date'].min(),
        end_date=df['date'].max()
    )
], className="chart-container")

# 添加回调函数，实现时间范围筛选
@app.callback(
    Output('sales-trend-chart', 'figure'),
    [Input('date-range-picker', 'start_date'),
     Input('date-range-picker', 'end_date')]
)
def update_sales_trend(start_date, end_date):
    # 转换日期格式
    start_date = datetime.strptime(start_date, '%Y-%m-%d')
    end_date = datetime.strptime(end_date, '%Y-%m-%d')
    
    # 筛选数据
    filtered_df = df[(df['date'] >= start_date) & (df['date'] <= end_date)]
    
    # 创建图表
    figure = {
        'data': [
            go.Scatter(
                x=filtered_df['date'],
                y=filtered_df['sales'],
                mode='lines',
                name='销售额',
                line=dict(color='#1f77b4', width=2)
            )
        ],
        'layout': go.Layout(
            height=400,
            margin=dict(l=40, r=20, t=20, b=40),
            xaxis=dict(title='日期'),
            yaxis=dict(title='销售额 (¥)'),
            template='plotly_white'
        )
    }
    
    return figure"""
        print(code)
    
    def _show_region_sales_chart(self):
        """展示区域销售分布图表示例代码"""
        code = """# 生成区域销售数据
def generate_region_data():
    regions = ['华东', '华南', '华北', '西南', '西北', '东北']
    sales = np.random.randint(5000, 20000, size=len(regions))
    
    df_regions = pd.DataFrame({
        'region': regions,
        'sales': sales
    })
    
    return df_regions

# 加载区域数据
df_regions = generate_region_data()

# 在app.layout中添加区域销售图表
html.Div([
    html.H3("区域销售分布"),
    dcc.Graph(
        id='region-sales-chart',
        figure={
            'data': [
                go.Pie(
                    labels=df_regions['region'],
                    values=df_regions['sales'],
                    name='区域销售',
                    hole=.3,
                    hoverinfo='label+percent',
                    textinfo='value',
                    marker=dict(
                        colors=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', 
                                '#9467bd', '#8c564b']
                    )
                )
            ],
            'layout': go.Layout(
                height=400,
                margin=dict(l=20, r=20, t=20, b=20),
                template='plotly_white'
            )
        }
    )
], className="chart-container")

# 添加柱状图展示区域销售
html.Div([
    html.H3("区域销售对比"),
    dcc.Graph(
        id='region-bar-chart',
        figure={
            'data': [
                go.Bar(
                    x=df_regions['region'],
                    y=df_regions['sales'],
                    name='区域销售',
                    marker=dict(
                        color=df_regions['sales'],
                        colorscale='Viridis'
                    )
                )
            ],
            'layout': go.Layout(
                height=400,
                margin=dict(l=40, r=20, t=20, b=40),
                xaxis=dict(title='区域'),
                yaxis=dict(title='销售额 (¥)'),
                template='plotly_white'
            )
        }
    )
], className="chart-container")"""
        print(code)
    
    def _show_realtime_update_example(self):
        """展示实时数据更新示例代码"""
        code = """# 添加实时更新组件
html.Div([
    html.H3("实时销售数据"),
    dcc.Interval(
        id='interval-component',
        interval=5*1000,  # 每5秒更新一次
        n_intervals=0
    ),
    dcc.Graph(id='realtime-sales-chart')
], className="chart-container")

# 添加实时更新回调函数
@app.callback(
    Output('realtime-sales-chart', 'figure'),
    [Input('interval-component', 'n_intervals')]
)
def update_realtime_sales(n):
    # 模拟实时数据（实际应用中可能从数据库或API获取）
    now = datetime.now()
    # 生成过去24小时的数据
    hours = [now - timedelta(hours=i) for i in range(24)][::-1]
    sales = np.random.randint(100, 1000, size=24)
    
    # 添加一些趋势
    trend = np.linspace(0, 200, 24)
    sales = sales + trend
    
    # 创建数据框
    df_realtime = pd.DataFrame({
        'hour': hours,
        'sales': sales
    })
    
    # 创建图表
    figure = {
        'data': [
            go.Scatter(
                x=df_realtime['hour'],
                y=df_realtime['sales'],
                mode='lines+markers',
                name='实时销售额',
                line=dict(color='#d62728', width=2),
                marker=dict(size=8)
            )
        ],
        'layout': go.Layout(
            height=400,
            margin=dict(l=40, r=20, t=20, b=40),
            xaxis=dict(
                title='时间',
                tickformat='%H:%M'
            ),
            yaxis=dict(title='销售额 (¥)'),
            template='plotly_white'
        )
    }
    
    return figure"""
        print(code)

# ====================================================
# 命令行界面
# ====================================================

def main():
    """主函数，提供命令行界面"""
    import argparse
    
    parser = argparse.ArgumentParser(description='进阶实践项目示例代码')
    parser.add_argument('--project', type=str, choices=['ecommerce', 'dashboard'], 
                        help='选择要运行的项目示例')
    
    args = parser.parse_args()
    
    if args.project == 'ecommerce':
        # 运行电商平台后端示例
        ecommerce = EcommerceBackendExample()
        ecommerce.run_demo()
    elif args.project == 'dashboard':
        # 运行数据可视化大屏示例
        dashboard = DataVisualizationDashboardExample()
        dashboard.run_demo()
    else:
        # 显示帮助信息
        print("请选择要运行的项目示例：")
        print("  python 02-advanced_project_examples.py --project ecommerce")
        print("  python 02-advanced_project_examples.py --project dashboard")
        
        # 默认显示电商平台后端示例
        print("\n默认运行电商平台后端示例：")
        ecommerce = EcommerceBackendExample()
        ecommerce.run_demo()

if __name__ == '__main__':
    main()

"""使用说明：

这个文件提供了两个进阶实践项目的示例代码：

1. 电商平台后端 (Django REST Framework)
   - 包含商品模型、分类模型、订单模型等核心数据模型
   - 提供序列化器和视图集示例
   - 实现了权限控制、过滤、搜索和排序功能

2. 数据可视化大屏 (Plotly + Dash)
   - 包含基础的Dash应用结构
   - 提供销售趋势图表、区域销售分布图表等示例
   - 实现了时间范围筛选和实时数据更新功能

运行方式：
  python 02-advanced_project_examples.py --project ecommerce  # 运行电商平台示例
  python 02-advanced_project_examples.py --project dashboard  # 运行数据可视化大屏示例

注意：这些只是示例代码，实际运行需要安装相应的依赖包并配置正确的环境。
"""