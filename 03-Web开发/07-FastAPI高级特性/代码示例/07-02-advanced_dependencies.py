#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FastAPI高级依赖注入示例

这个文件展示了FastAPI中更高级的依赖注入功能，包括：
- 依赖项的重用
- 参数化依赖项
- 全局依赖项
- 依赖项中使用路径参数
- 数据库连接依赖
- 认证依赖

这些高级特性让我们能够构建更加模块化、可复用和安全的API。
"""

from fastapi import FastAPI, Depends, HTTPException, status, Security, Request
from fastapi.security import APIKeyHeader, APIKeyQuery, HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field, validator
from typing import Optional, Dict, Any, List, Tuple
from datetime import datetime, timedelta
import secrets
import time
import asyncio

# 创建FastAPI应用
app = FastAPI(
    title="高级依赖注入魔法学院",
    description="探索FastAPI强大的依赖注入魔法",
    version="1.0.0"
)

# 模拟数据库
magic_items_db = []
users_db = [
    {"id": 1, "username": "merlin", "role": "admin"},
    {"id": 2, "username": "gandalf", "role": "wizard"},
    {"id": 3, "username": "harry", "role": "apprentice"}
]

# 模拟API密钥数据库
api_keys_db = {
    "merlin-key-123": {"user_id": 1, "role": "admin"},
    "gandalf-key-456": {"user_id": 2, "role": "wizard"},
    "harry-key-789": {"user_id": 3, "role": "apprentice"}
}

# 定义数据模型
class MagicItemBase(BaseModel):
    """魔法物品基本模型"""
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    power_level: int = Field(..., ge=1, le=100, description="魔法物品的威力等级")
    category: str = Field(..., min_length=2, max_length=50)

class MagicItemCreate(MagicItemBase):
    """创建魔法物品模型"""
    pass

class MagicItem(MagicItemBase):
    """魔法物品响应模型"""
    id: int
    created_at: datetime
    owner_id: int
    
    class Config:
        orm_mode = True

class User(BaseModel):
    """用户模型"""
    id: int
    username: str
    role: str
    
    class Config:
        orm_mode = True

# 1. 基础依赖项
# 简单的依赖项函数
async def get_current_time():
    """返回当前时间的依赖项"""
    return datetime.now()

# 2. 参数化依赖项 - 工厂函数方式
def get_pagination_params(max_limit: int = 100):
    """创建一个参数化的分页依赖项"""
    def pagination_params(skip: int = 0, limit: int = 10):
        # 验证并调整参数
        if skip < 0:
            skip = 0
        if limit < 1:
            limit = 1
        if limit > max_limit:
            limit = max_limit
        return {"skip": skip, "limit": limit}
    return pagination_params

# 使用参数化依赖项，限制最大返回100个项目
pagination_deps = get_pagination_params(max_limit=100)

# 3. 依赖项重用 - 类依赖项
class DatabaseConnection:
    """数据库连接依赖项类"""
    def __init__(self):
        # 在实际应用中，这里会建立数据库连接
        self.connection_id = secrets.token_hex(4)
        print(f"魔法数据库连接已建立: {self.connection_id}")
        
    async def __aenter__(self):
        # 模拟连接数据库的异步操作
        await asyncio.sleep(0.1)
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        # 模拟关闭数据库连接的异步操作
        print(f"魔法数据库连接已关闭: {self.connection_id}")
        await asyncio.sleep(0.1)
        
    def query(self, collection: str, **kwargs):
        """模拟数据库查询操作"""
        # 实际应用中，这里会执行真实的数据库查询
        print(f"执行查询: 集合={collection}, 参数={kwargs}")
        if collection == "magic_items":
            return magic_items_db
        elif collection == "users":
            return users_db
        return []

# 创建依赖项函数
async def get_db():
    """获取数据库连接的依赖项"""
    async with DatabaseConnection() as db:
        yield db

# 4. 安全相关依赖项
# API密钥认证 - 通过请求头
api_key_header = APIKeyHeader(name="X-Magic-Key", auto_error=False)
# API密钥认证 - 通过查询参数
api_key_query = APIKeyQuery(name="magic_key", auto_error=False)
# Bearer令牌认证
bearer_token = HTTPBearer(auto_error=False)

async def get_api_key(
    api_key_header: str = Security(api_key_header),
    api_key_query: str = Security(api_key_query),
) -> str:
    """从请求头或查询参数中获取API密钥"""
    if api_key_header:
        return api_key_header
    if api_key_query:
        return api_key_query
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="魔法密钥缺失，请提供有效的X-Magic-Key请求头或magic_key查询参数",
    )

async def get_current_user(api_key: str = Depends(get_api_key)) -> Dict[str, Any]:
    """获取当前认证用户信息"""
    if api_key not in api_keys_db:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的魔法密钥",
        )
    user_info = api_keys_db[api_key]
    # 查找用户详细信息
    for user in users_db:
        if user["id"] == user_info["user_id"]:
            return user
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="用户不存在",
    )

# 5. 基于角色的访问控制依赖项
def get_user_with_role(required_role: str):
    """创建一个基于角色的访问控制依赖项"""
    def role_check(current_user: Dict[str, Any] = Depends(get_current_user)):
        if current_user["role"] != required_role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"需要 {required_role} 角色才能访问此魔法区域",
            )
        return current_user
    return role_check

# 创建特定角色的依赖项
admin_user = get_user_with_role("admin")
wizard_user = get_user_with_role("wizard")

# 6. 使用路径参数的依赖项
async def get_magic_item_or_404(item_id: int, db: DatabaseConnection = Depends(get_db)):
    """获取魔法物品或返回404错误"""
    items = db.query("magic_items")
    for item in items:
        if item["id"] == item_id:
            return item
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"未找到ID为 {item_id} 的魔法物品",
    )

# 7. 全局依赖项 - 计时中间件
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    """添加处理时间头的中间件（一种全局依赖）"""
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Magic-Process-Time"] = str(process_time)
    return response

# API端点
@app.get("/")
async def root(current_time: datetime = Depends(get_current_time)):
    """根路径，展示基础依赖项"""
    return {
        "message": "欢迎来到高级依赖注入魔法学院！",
        "current_time": current_time,
        "available_endpoints": [
            "/magic-items",
            "/users/me",
            "/admin-only"
        ],
        "documentation": "/docs"
    }

# 使用认证和分页的端点
@app.post("/magic-items", response_model=MagicItem, status_code=201)
async def create_magic_item(
    item: MagicItemCreate,
    current_user: Dict[str, Any] = Depends(get_current_user),
    db: DatabaseConnection = Depends(get_db)
):
    """创建新的魔法物品（需要认证）"""
    new_item = {
        "id": len(magic_items_db) + 1,
        "name": item.name,
        "description": item.description,
        "power_level": item.power_level,
        "category": item.category,
        "owner_id": current_user["id"],
        "created_at": datetime.now()
    }
    magic_items_db.append(new_item)
    return new_item

@app.get("/magic-items", response_model=List[MagicItem])
async def get_magic_items(
    pagination: Dict[str, int] = Depends(pagination_deps),
    db: DatabaseConnection = Depends(get_db)
):
    """获取魔法物品列表（带分页）"""
    items = db.query("magic_items")
    return items[pagination["skip"]:pagination["skip"] + pagination["limit"]]

@app.get("/magic-items/{item_id}", response_model=MagicItem)
async def get_magic_item(
    item: Dict[str, Any] = Depends(get_magic_item_or_404)
):
    """获取单个魔法物品（使用带路径参数的依赖项）"""
    return item

@app.get("/users/me", response_model=User)
async def read_users_me(
    current_user: Dict[str, Any] = Depends(get_current_user)
):
    """获取当前认证用户信息"""
    return current_user

@app.get("/admin-only")
async def admin_only_route(
    admin: Dict[str, Any] = Depends(admin_user)
):
    """仅限管理员访问的端点"""
    return {
        "message": f"欢迎，大魔法师 {admin['username']}！这是只有管理员才能看到的魔法秘密区域。",
        "admin_privileges": [
            "管理所有魔法物品",
            "创建和删除用户",
            "修改魔法学院设置"
        ]
    }

@app.get("/wizard-only")
async def wizard_only_route(
    wizard: Dict[str, Any] = Depends(wizard_user)
):
    """仅限巫师访问的端点"""
    return {
        "message": f"欢迎，巫师 {wizard['username']}！这是巫师专用的魔法区域。",
        "wizard_privileges": [
            "创建高级魔法物品",
            "指导学徒",
            "访问中级魔法库"
        ]
    }

if __name__ == "__main__":
    # 这部分代码仅在直接运行本文件时执行
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

"""
如何测试这个应用：

1. 运行应用：uvicorn 07-02-advanced_dependencies:app --reload
2. 访问API文档：http://127.0.0.1:8000/docs

测试用的API密钥：
- 管理员密钥: merlin-key-123
- 巫师密钥: gandalf-key-456
- 学徒密钥: harry-key-789

测试步骤：
1. 先测试不需要认证的端点，如 GET / 和 GET /magic-items
2. 使用API密钥测试需要认证的端点，如 POST /magic-items 和 GET /users/me
   - 在请求头中添加: X-Magic-Key: merlin-key-123
   或者在查询参数中添加: ?magic_key=merlin-key-123
3. 测试基于角色的访问控制：
   - 使用管理员密钥访问 GET /admin-only
   - 使用巫师密钥访问 GET /wizard-only
   - 尝试使用学徒密钥访问受限制的端点

这个示例展示了FastAPI中各种高级依赖注入功能，包括：
- 基本依赖项
- 参数化依赖项
- 类依赖项和上下文管理器
- 安全相关依赖项
- 基于角色的访问控制
- 带路径参数的依赖项
- 全局中间件依赖

通过这些强大的依赖注入功能，我们可以构建更加模块化、可复用和安全的API。
"""