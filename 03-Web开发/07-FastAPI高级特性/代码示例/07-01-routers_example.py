#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FastAPI路由器示例

这个文件展示了如何使用FastAPI的APIRouter来组织和模块化你的API路由。
通过路由器，我们可以将不同功能的API端点分组到不同的模块中，使代码更加清晰和可维护。
"""

from fastapi import FastAPI, APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

# 首先，让我们创建几个模拟数据库
users_db = []
products_db = []
orders_db = []

# 接下来，创建各个路由器

# 用户相关路由器
users_router = APIRouter(
    prefix="/users",  # 路由前缀
    tags=["users"],  # API文档标签
    responses={404: {"description": "用户未找到"}}  # 默认响应
)

# 产品相关路由器
products_router = APIRouter(
    prefix="/products",
    tags=["products"],
    responses={404: {"description": "产品未找到"}}
)

# 订单相关路由器
orders_router = APIRouter(
    prefix="/orders",
    tags=["orders"],
    responses={404: {"description": "订单未找到"}}
)

# 定义数据模型
class UserBase(BaseModel):
    """用户基本模型"""
    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(..., description="用户电子邮箱")
    full_name: Optional[str] = Field(None, max_length=100)

class UserCreate(UserBase):
    """创建用户模型"""
    password: str = Field(..., min_length=6, description="用户密码")

class User(UserBase):
    """用户响应模型"""
    id: int
    created_at: datetime
    
    class Config:
        orm_mode = True

class ProductBase(BaseModel):
    """产品基本模型"""
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)

class ProductCreate(ProductBase):
    """创建产品模型"""
    pass

class Product(ProductBase):
    """产品响应模型"""
    id: int
    
    class Config:
        orm_mode = True

class OrderItem(BaseModel):
    """订单项模型"""
    product_id: int
    quantity: int = Field(..., gt=0)

class OrderCreate(BaseModel):
    """创建订单模型"""
    user_id: int
    items: List[OrderItem]

class Order(BaseModel):
    """订单响应模型"""
    id: int
    user_id: int
    items: List[OrderItem]
    total_price: float
    created_at: datetime
    
    class Config:
        orm_mode = True

# 用户相关路由处理函数
@users_router.post("/", response_model=User, status_code=201)
async def create_user(user: UserCreate):
    """创建新用户"""
    # 检查用户是否已存在
    for existing_user in users_db:
        if existing_user["username"] == user.username or existing_user["email"] == user.email:
            raise HTTPException(status_code=400, detail="用户名或邮箱已存在")
    
    # 创建新用户
    new_user = {
        "id": len(users_db) + 1,
        "username": user.username,
        "email": user.email,
        "full_name": user.full_name,
        "password": user.password,  # 注意：实际应用中应加密存储密码
        "created_at": datetime.now()
    }
    users_db.append(new_user)
    
    # 返回用户信息（不包含密码）
    return {k: v for k, v in new_user.items() if k != "password"}

@users_router.get("/", response_model=List[User])
async def get_users(skip: int = 0, limit: int = 10):
    """获取用户列表"""
    # 返回用户列表（不包含密码）
    return [{k: v for k, v in user.items() if k != "password"} for user in users_db[skip:skip + limit]]

@users_router.get("/{user_id}", response_model=User)
async def get_user(user_id: int):
    """获取单个用户"""
    # 查找用户
    for user in users_db:
        if user["id"] == user_id:
            # 返回用户信息（不包含密码）
            return {k: v for k, v in user.items() if k != "password"}
    # 如果未找到，返回404错误
    raise HTTPException(status_code=404, detail="用户未找到")

# 产品相关路由处理函数
@products_router.post("/", response_model=Product, status_code=201)
async def create_product(product: ProductCreate):
    """创建新产品"""
    # 创建新产品
    new_product = {
        "id": len(products_db) + 1,
        "name": product.name,
        "description": product.description,
        "price": product.price,
        "stock": product.stock
    }
    products_db.append(new_product)
    return new_product

@products_router.get("/", response_model=List[Product])
async def get_products(skip: int = 0, limit: int = 10):
    """获取产品列表"""
    return products_db[skip:skip + limit]

@products_router.get("/{product_id}", response_model=Product)
async def get_product(product_id: int):
    """获取单个产品"""
    # 查找产品
    for product in products_db:
        if product["id"] == product_id:
            return product
    # 如果未找到，返回404错误
    raise HTTPException(status_code=404, detail="产品未找到")

# 订单相关路由处理函数
# 定义一个依赖项来验证用户是否存在
async def get_user_or_404(user_id: int):
    """获取用户或返回404错误"""
    for user in users_db:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="用户不存在")

# 定义一个依赖项来验证产品是否存在且有足够库存
async def validate_order_items(items: List[OrderItem]):
    """验证订单项的产品是否存在且有足够库存"""
    validated_items = []
    total_price = 0.0
    
    for item in items:
        # 查找产品
        product_found = False
        for product in products_db:
            if product["id"] == item.product_id:
                product_found = True
                # 检查库存
                if product["stock"] < item.quantity:
                    raise HTTPException(status_code=400, detail=f"产品 {product['name']} 库存不足")
                # 计算总价
                total_price += product["price"] * item.quantity
                validated_items.append(item)
                break
        
        if not product_found:
            raise HTTPException(status_code=404, detail=f"产品ID {item.product_id} 不存在")
    
    return validated_items, total_price

@orders_router.post("/", response_model=Order, status_code=201)
async def create_order(
    order: OrderCreate,
    user = Depends(get_user_or_404),
    validated_data = Depends(validate_order_items)
):
    """创建新订单"""
    validated_items, total_price = validated_data
    
    # 创建新订单
    new_order = {
        "id": len(orders_db) + 1,
        "user_id": order.user_id,
        "items": [item.dict() for item in validated_items],
        "total_price": total_price,
        "created_at": datetime.now()
    }
    orders_db.append(new_order)
    
    # 更新产品库存
    for item in validated_items:
        for product in products_db:
            if product["id"] == item.product_id:
                product["stock"] -= item.quantity
                break
    
    return new_order

@orders_router.get("/", response_model=List[Order])
async def get_orders(skip: int = 0, limit: int = 10):
    """获取订单列表"""
    return orders_db[skip:skip + limit]

@orders_router.get("/{order_id}", response_model=Order)
async def get_order(order_id: int):
    """获取单个订单"""
    # 查找订单
    for order in orders_db:
        if order["id"] == order_id:
            return order
    # 如果未找到，返回404错误
    raise HTTPException(status_code=404, detail="订单未找到")

# 创建主FastAPI应用实例
app = FastAPI(
    title="模块化API示例",
    description="使用FastAPI路由器组织的模块化API",
    version="1.0.0"
)

# 在主应用中包含所有路由器
app.include_router(users_router)
app.include_router(products_router)
app.include_router(orders_router)

# 添加一个根路径端点
@app.get("/")
async def read_root():
    """API根路径"""
    return {
        "message": "欢迎使用模块化API示例",
        "available_endpoints": [
            "/users",
            "/products",
            "/orders"
        ],
        "documentation": "/docs"
    }

if __name__ == "__main__":
    # 这部分代码仅在直接运行本文件时执行
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

"""
如何测试这个应用：

1. 运行应用：uvicorn 07-01-routers_example:app --reload
2. 访问API文档：http://127.0.0.1:8000/docs
3. 使用文档中的交互式界面测试各个端点

测试步骤：
1. 首先创建几个用户（POST /users/）
2. 然后创建一些产品（POST /products/）
3. 最后创建订单（POST /orders/）
4. 尝试获取用户、产品和订单列表（GET /users/, GET /products/, GET /orders/）
5. 尝试获取单个用户、产品和订单（GET /users/{id}, GET /products/{id}, GET /orders/{id}）

这个示例展示了如何使用FastAPI的路由器来组织和模块化你的API，使代码更加清晰和可维护。
通过使用路由器，我们可以将相关的端点分组在一起，并为它们设置共同的前缀、标签和响应。
"""