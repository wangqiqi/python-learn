#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FastAPI Pydantic模型示例

这个文件展示了如何在FastAPI中使用Pydantic模型来定义请求体和响应数据结构，
以及如何进行数据验证。
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, validator
from typing import List, Optional
from enum import Enum

# 创建FastAPI应用实例
app = FastAPI(
    title="魔法物品管理系统",
    description="使用Pydantic模型的魔法物品管理API",
    version="1.0.0"
)

# 定义魔法类型枚举
class MagicType(str, Enum):
    """魔法物品类型枚举"""
    FIRE = "fire"      # 火焰魔法
    WATER = "water"    # 水魔法
    EARTH = "earth"    # 土魔法
    AIR = "air"        # 风魔法
    LIGHT = "light"    # 光魔法
    DARK = "dark"      # 暗魔法

# 定义基础物品模型
class BaseItem(BaseModel):
    """基础物品模型，包含共有的字段"""
    name: str = Field(..., description="物品名称", min_length=2, max_length=50)
    description: Optional[str] = Field(None, description="物品描述", max_length=500)
    price: float = Field(..., description="物品价格", gt=0)
    magic_type: MagicType = Field(..., description="魔法类型")
    available: bool = Field(True, description="物品是否可用")
    
    # 自定义验证器
    @validator('name')
    def name_must_not_be_magic(cls, v):
        """确保物品名称不包含'魔法'字样"""
        if '魔法' in v:
            raise ValueError("物品名称不能包含'魔法'字样")
        return v

# 定义请求模型
class ItemCreate(BaseItem):
    """创建物品时使用的模型"""
    # 继承BaseItem的所有字段
    pass

# 定义响应模型
class ItemResponse(BaseItem):
    """返回物品信息时使用的模型"""
    id: int = Field(..., description="物品唯一ID")
    
    # 配置类，用于ORM模式
    class Config:
        orm_mode = True

# 定义物品列表响应模型
class ItemListResponse(BaseModel):
    """物品列表响应模型"""
    items: List[ItemResponse] = Field(..., description="物品列表")
    total: int = Field(..., description="物品总数")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页显示数量")

# 模拟数据库
items_db = []
next_id = 1

# 创建物品
@app.post("/items/", response_model=ItemResponse, status_code=201)
async def create_item(item: ItemCreate):
    """创建新的魔法物品
    
    Args:
        item: 包含物品信息的请求体
        
    Returns:
        创建成功的物品信息，包含自动生成的ID
    """
    global next_id
    # 创建物品字典，添加ID
    item_dict = item.dict()
    item_dict["id"] = next_id
    # 添加到数据库
    items_db.append(item_dict)
    # 更新下一个ID
    next_id += 1
    # 返回创建的物品
    return item_dict

# 获取所有物品
@app.get("/items/", response_model=ItemListResponse)
async def get_items(page: int = 1, page_size: int = 10):
    """获取所有魔法物品列表
    
    Args:
        page: 当前页码（默认1）
        page_size: 每页显示的物品数量（默认10）
        
    Returns:
        包含物品列表和分页信息的响应
    """
    # 计算起始和结束索引
    start = (page - 1) * page_size
    end = start + page_size
    # 截取分页数据
    paginated_items = items_db[start:end]
    # 返回分页结果
    return {
        "items": paginated_items,
        "total": len(items_db),
        "page": page,
        "page_size": page_size
    }

# 获取单个物品
@app.get("/items/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int):
    """根据ID获取单个魔法物品
    
    Args:
        item_id: 物品的唯一ID
        
    Returns:
        物品的详细信息
    
    Raises:
        HTTPException: 如果物品不存在，返回404错误
    """
    # 查找物品
    for item in items_db:
        if item["id"] == item_id:
            return item
    # 如果未找到，返回404错误
    raise HTTPException(status_code=404, detail="魔法物品不存在")

# 更新物品
@app.put("/items/{item_id}", response_model=ItemResponse)
async def update_item(item_id: int, item: ItemCreate):
    """更新现有的魔法物品
    
    Args:
        item_id: 要更新的物品ID
        item: 包含新物品信息的请求体
        
    Returns:
        更新后的物品信息
    
    Raises:
        HTTPException: 如果物品不存在，返回404错误
    """
    # 查找物品
    for index, existing_item in enumerate(items_db):
        if existing_item["id"] == item_id:
            # 更新物品信息
            updated_item = item.dict()
            updated_item["id"] = item_id
            items_db[index] = updated_item
            return updated_item
    # 如果未找到，返回404错误
    raise HTTPException(status_code=404, detail="魔法物品不存在")

# 删除物品
@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    """删除魔法物品
    
    Args:
        item_id: 要删除的物品ID
        
    Returns:
        成功删除的消息
    
    Raises:
        HTTPException: 如果物品不存在，返回404错误
    """
    # 查找并删除物品
    for index, existing_item in enumerate(items_db):
        if existing_item["id"] == item_id:
            items_db.pop(index)
            return {"message": "魔法物品已成功删除"}
    # 如果未找到，返回404错误
    raise HTTPException(status_code=404, detail="魔法物品不存在")

# 根据魔法类型筛选物品
@app.get("/items/type/{magic_type}", response_model=List[ItemResponse])
async def get_items_by_type(magic_type: MagicType):
    """根据魔法类型筛选物品
    
    Args:
        magic_type: 魔法类型
        
    Returns:
        特定魔法类型的物品列表
    """
    # 筛选物品
    filtered_items = [item for item in items_db if item["magic_type"] == magic_type]
    return filtered_items

if __name__ == "__main__":
    # 这部分代码仅在直接运行本文件时执行
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

"""
如何测试这个应用：

1. 运行应用：uvicorn 06-02-pydantic_models:app --reload
2. 访问API文档：http://127.0.0.1:8000/docs
3. 使用文档中的交互式界面测试各个端点

测试案例：
- 创建物品：使用POST /items/端点，发送如下JSON数据
  {
    "name": "火焰魔杖",
    "description": "一个能释放强大火焰魔法的魔杖",
    "price": 199.99,
    "magic_type": "fire",
    "available": true
  }

- 尝试创建无效物品（如价格为负数），验证数据验证功能

- 使用GET /items/获取所有物品列表

- 使用GET /items/{item_id}获取单个物品详情

- 使用PUT /items/{item_id}更新物品信息

- 使用DELETE /items/{item_id}删除物品

- 使用GET /items/type/fire获取所有火焰类型的物品
"""