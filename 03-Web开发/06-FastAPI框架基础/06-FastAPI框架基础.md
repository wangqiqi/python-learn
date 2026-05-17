# FastAPI框架基础 - 现代化Web魔法

## 🌟 魔法学习目标
- 掌握FastAPI的核心概念和基础用法
- 学习如何创建高性能的Web API
- 理解FastAPI的依赖注入系统
- 掌握请求参数和响应模型的定义方法
- 学习路径参数、查询参数和请求体的处理

## 🔮 魔法知识小调查
你是否了解以下概念？请在心中回答：
- RESTful API设计原则
- Python类型注解
- 异步编程基础
- Web API的请求和响应流程

## 🧙‍♂️ 魔法师小剧场
魔法师小明最近在构建一个高性能的魔法API服务，需要处理大量的魔法能量请求。传统的Flask魔法虽然稳定，但在高并发场景下有些吃力。这时，他发现了FastAPI这门强大的新魔法！

"FastAPI魔法不仅速度快如闪电，还能自动生成精美的API文档，甚至帮我进行请求数据验证！"小明兴奋地向其他魔法师介绍道。

## 📚 核心知识点讲解

### 1. FastAPI的魔法特性
FastAPI是一个现代化、高性能的Web框架，专为构建API而设计。它具有以下神奇特性：
- 极高的性能（与NodeJS和Go相当）
- 基于Python类型注解的自动数据验证
- 自动生成交互式API文档（Swagger UI和ReDoc）
- 内置依赖注入系统
- 完全支持异步编程
- 基于标准的Python类型提示进行开发

### 2. 安装FastAPI魔法书
首先，我们需要安装FastAPI以及它的ASGI服务器Uvicorn：
```bash
pip install fastapi uvicorn
```

### 3. 第一个FastAPI魔法应用
让我们创建一个简单的FastAPI应用：
```python
from fastapi import FastAPI

# 创建一个FastAPI应用实例
app = FastAPI()

# 定义一个路径操作
@app.get("/")
async def read_root():
    return {"message": "欢迎来到FastAPI魔法世界！"}

# 带路径参数的路径操作
@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}
```

运行这个魔法应用：
```bash
uvicorn main:app --reload
```

现在，你可以访问 http://127.0.0.1:8000 来查看API响应，访问 http://127.0.0.1:8000/docs 来查看自动生成的交互式文档！

### 4. 路径参数和查询参数
FastAPI可以轻松处理URL中的参数：
- **路径参数**：直接在URL路径中传递的参数，如`/items/{item_id}`中的`item_id`
- **查询参数**：在URL末尾以`?`开始的键值对，如`/items/5?q=test`中的`q=test`

FastAPI会根据Python类型注解自动验证参数类型，并在参数无效时返回友好的错误信息。

### 5. 请求体和模型
FastAPI使用Pydantic模型来定义请求体和响应体的数据结构：
```python
from pydantic import BaseModel

# 定义一个Pydantic模型
class Item(BaseModel):
    name: str
    description: str = None
    price: float
    tax: float = None

# 使用模型作为请求体
@app.post("/items/")
async def create_item(item: Item):
    return item
```

### 6. 依赖注入系统
FastAPI的依赖注入系统允许你轻松管理共享的依赖项，如数据库连接、认证等：
```python
from fastapi import Depends, FastAPI

# 定义一个依赖项
async def get_db():
    db = Database()
    try:
        yield db
    finally:
        await db.close()

# 使用依赖项
@app.get("/users/")
async def get_users(db = Depends(get_db)):
    return await db.get_users()
```

## 🧪 魔法小实验
现在，让我们动手实践FastAPI的基础功能。创建一个名为`main.py`的文件，将以下代码复制进去：

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="魔法物品管理系统",
    description="使用FastAPI构建的魔法物品管理API",
    version="1.0.0"
)

# 定义魔法物品模型
class MagicItem(BaseModel):
    name: str
    description: str = None
    price: float
    magic_level: int = 1

# 模拟数据库
magic_items = []

# 获取所有魔法物品
@app.get("/items/")
async def get_items():
    return magic_items

# 根据ID获取魔法物品
@app.get("/items/{item_id}")
async def get_item(item_id: int):
    if item_id < 0 or item_id >= len(magic_items):
        return {"error": "魔法物品不存在"}
    return magic_items[item_id]

# 创建新的魔法物品
@app.post("/items/")
async def create_item(item: MagicItem):
    magic_items.append(item)
    return {"message": "魔法物品创建成功", "item": item}

# 更新魔法物品
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: MagicItem):
    if item_id < 0 or item_id >= len(magic_items):
        return {"error": "魔法物品不存在"}
    magic_items[item_id] = item
    return {"message": "魔法物品更新成功", "item": item}

# 删除魔法物品
@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    if item_id < 0 or item_id >= len(magic_items):
        return {"error": "魔法物品不存在"}
    del magic_items[item_id]
    return {"message": "魔法物品删除成功"}
```

运行这个应用：
```bash
uvicorn main:app --reload
```

然后访问 http://127.0.0.1:8000/docs 来测试你的API！尝试创建、读取、更新和删除一些魔法物品。

## 🚀 实战挑战
现在，让我们来完成一个实战挑战，扩展我们的魔法物品管理系统：

1. 添加一个新的端点`/items/search/`，让用户可以根据名称搜索魔法物品
2. 实现分页功能，每页显示固定数量的魔法物品
3. 添加一个简单的认证系统，只有认证用户才能创建、更新和删除魔法物品

## 🧠 知识测试
1. FastAPI的主要特点是什么？
2. 如何在FastAPI中定义请求体？
3. FastAPI的依赖注入系统有什么作用？
4. 如何访问FastAPI自动生成的API文档？
5. 如何运行一个FastAPI应用？

## 📝 系统总结
通过本章节的学习，我们掌握了FastAPI框架的基础知识，包括：
- FastAPI的核心特性和优势
- 如何创建和运行一个FastAPI应用
- 路径参数、查询参数和请求体的处理方法
- Pydantic模型的使用
- 依赖注入系统的基础用法

FastAPI是一个强大而现代的Web框架，它结合了高性能、易用性和自动文档生成等特性，非常适合构建现代化的Web API。

## 📚 资源链接
- [FastAPI官方文档](https://fastapi.tiangolo.com/)
- [Pydantic文档](https://pydantic-docs.helpmanual.io/)
- [Uvicorn文档](https://www.uvicorn.org/)
- [RESTful API设计最佳实践](https://restfulapi.net/)