#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FastAPI基础示例 - 第一个FastAPI魔法应用

这个文件展示了FastAPI的基本用法，包括创建应用、定义路径操作和运行服务。
"""

from fastapi import FastAPI

# 创建一个FastAPI应用实例
app = FastAPI(
    title="FastAPI魔法基础",
    description="这是一个展示FastAPI基础功能的示例应用",
    version="1.0.0"
)

# 定义一个路径操作 - GET请求到根路径
@app.get("/")
async def read_root():
    """欢迎来到FastAPI魔法世界！"""
    return {"message": "欢迎来到FastAPI魔法世界！"}

# 带路径参数的路径操作
@app.get("/greet/{name}")
async def greet_magician(name: str):
    """\向特定魔法师问好
    
    Args:
        name: 魔法师的名字
        
    Returns:
        包含问候信息的JSON对象
    """
    return {"message": f"你好，{name}魔法师！"}

# 带类型验证的路径操作
@app.get("/magic-number/{number}")
async def check_magic_number(number: int):
    """检查一个数字是否具有魔法属性
    
    Args:
        number: 要检查的整数
        
    Returns:
        包含数字属性信息的JSON对象
    """
    if number % 2 == 0:
        return {"number": number, "magic_property": "这是一个魔法偶数！"}
    else:
        return {"number": number, "magic_property": "这是一个魔法奇数！"}

# 同时使用路径参数和查询参数
@app.get("/cast-spell/{spell_name}")
async def cast_spell(spell_name: str, power: int = 10):
    """施放一个魔法咒语
    
    Args:
        spell_name: 咒语名称
        power: 咒语威力（默认10）
        
    Returns:
        包含咒语施放信息的JSON对象
    """
    return {
        "spell": spell_name,
        "power": power,
        "effect": f"{spell_name}咒语已施放，威力为{power}！"
    }

# 带可选查询参数的路径操作
@app.get("/magic-items/")
async def list_magic_items(category: str = None, limit: int = 5):
    """列出魔法物品
    
    Args:
        category: 物品类别（可选）
        limit: 返回的最大物品数量（默认5）
        
    Returns:
        包含魔法物品列表的JSON对象
    """
    # 模拟数据库中的魔法物品
    all_items = [
        {"id": 1, "name": "魔法棒", "category": "武器", "power": 50},
        {"id": 2, "name": "魔法药水", "category": "消耗品", "power": 30},
        {"id": 3, "name": "魔法盾牌", "category": "防具", "power": 40},
        {"id": 4, "name": "魔法书", "category": "书籍", "power": 60},
        {"id": 5, "name": "魔法水晶", "category": "材料", "power": 20},
        {"id": 6, "name": "魔法斗篷", "category": "防具", "power": 35},
    ]
    
    # 如果指定了类别，进行过滤
    if category:
        items = [item for item in all_items if item["category"] == category]
    else:
        items = all_items
    
    # 应用数量限制
    return {"items": items[:limit], "total": len(items)}

if __name__ == "__main__":
    # 这部分代码仅在直接运行本文件时执行
    # 在生产环境中，应该使用 uvicorn 命令运行应用
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

"""
如何运行这个应用：
1. 确保安装了fastapi和uvicorn：pip install fastapi uvicorn
2. 运行命令：uvicorn 06-01-fastapi_basics:app --reload
3. 访问以下URL测试：
   - http://127.0.0.1:8000/
   - http://127.0.0.1:8000/greet/merlin
   - http://127.0.0.1:8000/magic-number/42
   - http://127.0.0.1:8000/cast-spell/fireball?power=20
   - http://127.0.0.1:8000/magic-items/
   - http://127.0.0.1:8000/magic-items/?category=防具&limit=3
4. 访问API文档：
   - Swagger UI: http://127.0.0.1:8000/docs
   - ReDoc: http://127.0.0.1:8000/redoc
"""