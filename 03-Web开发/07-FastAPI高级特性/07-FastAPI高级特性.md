# FastAPI高级特性 - 进阶的Web魔法

## 🌟 魔法学习目标
- 掌握FastAPI的高级路由和依赖注入技术
- 学习如何实现认证和授权机制
- 理解FastAPI的中间件系统
- 掌握WebSocket和后台任务的实现
- 学习如何进行性能优化和测试

## 🔮 魔法知识小调查
你是否已经掌握以下基础内容？
- FastAPI的基础路由和请求处理
- Pydantic模型的基本使用
- 依赖注入的基本概念
- HTTP状态码和错误处理

## 🧙‍♂️ 魔法师小剧场
魔法师小明的魔法物品管理系统已经运行了一段时间，用户反馈非常好，但他发现了一些新的需求：

"我需要为不同级别的魔法师设置不同的权限，还希望能实现实时通知功能，让魔法师们能立即知道新的魔法物品上架了！"小明思考着。

这时候，他想到了FastAPI的高级特性，这些强大的魔法可以帮助他实现这些复杂功能。

## 📚 核心知识点讲解

### 1. 高级路由技术
FastAPI提供了灵活的路由组织方式：

**路由前缀和标签**：
```python
from fastapi import APIRouter, FastAPI

# 创建路由器
router = APIRouter(
    prefix="/items",
    tags=["items"],
    responses={404: {"description": "未找到"}}
)

@router.get("/")
async def read_items():
    return [{"item_id": "Foo"}]

# 在主应用中包含路由器
app = FastAPI()
app.include_router(router)
```

**路径操作配置**：
```python
@app.get(
    "/items/{item_id}",
    response_description="获取单个项目",
    deprecated=True,  # 标记为已弃用
    responses={
        404: {"description": "项目不存在"},
        418: {"description": "我是一个茶壶"}
    }
)
async def read_item(item_id: str):
    return {"item_id": item_id}
```

### 2. 高级依赖注入
FastAPI的依赖注入系统可以处理复杂的依赖关系：

**类依赖项**：
```python
from fastapi import Depends, FastAPI
from typing import Optional

app = FastAPI()

class CommonQueryParams:
    def __init__(self, q: Optional[str] = None, skip: int = 0, limit: int = 100):
        self.q = q
        self.skip = skip
        self.limit = limit

@app.get("/items/")
async def read_items(commons: CommonQueryParams = Depends()):
    response = {}
    if commons.q:
        response.update({"q": commons.q})
    items = [{"item_id": i} for i in range(commons.skip, commons.skip + commons.limit)]
    response.update({"items": items})
    return response
```

**依赖项层级结构**：
```python
async def get_db():
    db = Database()
    try:
        yield db
    finally:
        await db.close()

async def get_current_user(db = Depends(get_db)):
    user = await db.get_current_user()
    return user

@app.get("/users/me")
async def read_users_me(current_user = Depends(get_current_user)):
    return current_user
```

### 3. 认证和授权
FastAPI提供了灵活的认证和授权机制：

**OAuth2密码流**：
```python
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# 模拟数据库中的用户
fake_users_db = {
    "johndoe": {
        "username": "johndoe",
        "full_name": "John Doe",
        "email": "johndoe@example.com",
        "hashed_password": "fakehashedsecret",
        "disabled": False,
    },
}

# 验证用户
async def get_current_user(token: str = Depends(oauth2_scheme)):
    user = fake_decode_token(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的认证凭证",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if user["disabled"]:
        raise HTTPException(status_code=400, detail="禁用的用户")
    return user

# 受保护的端点
@app.get("/users/me/")
async def read_users_me(current_user = Depends(get_current_user)):
    return current_user
```

### 4. 中间件系统
FastAPI的中间件可以处理请求和响应：
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 实际生产环境中应该限制来源
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 自定义中间件
@app.middleware("http")
async def add_process_time_header(request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response
```

### 5. WebSocket支持
FastAPI支持WebSocket，实现双向通信：
```python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import List

app = FastAPI()

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: int):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(f"客户端 #{client_id} 说: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.broadcast(f"客户端 #{client_id} 离开了")
```

### 6. 后台任务
FastAPI可以在返回响应后执行后台任务：
```python
from fastapi import BackgroundTasks, FastAPI

app = FastAPI()

# 定义后台任务
def write_log(message: str):
    with open("log.txt", mode="a") as log:
        log.write(message)

def send_email(email: str, message: str):
    # 实际的邮件发送逻辑
    pass

@app.post("/send-notification/{email}")
async def send_notification(email: str, background_tasks: BackgroundTasks):
    # 将任务添加到后台
    background_tasks.add_task(write_log, f"通知发送到: {email}")
    background_tasks.add_task(send_email, email, "你有一条新消息")
    return {"message": "通知已发送在后台处理"}
```

## 🧪 魔法小实验
让我们创建一个包含认证和WebSocket功能的魔法聊天系统。创建一个名为`chat_app.py`的文件：

```python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict

app = FastAPI(title="魔法聊天系统")

# 允许CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 模拟用户数据库
fake_users_db = {
    "merlin": {
        "username": "merlin",
        "full_name": "Merlin the Wizard",
        "email": "merlin@example.com",
        "hashed_password": "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW",  # secret
        "disabled": False,
    },
    "gandalf": {
        "username": "gandalf",
        "full_name": "Gandalf the Grey",
        "email": "gandalf@example.com",
        "hashed_password": "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW",  # secret
        "disabled": False,
    },
}

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# 简单的密码验证（实际应用中应该使用密码哈希）
def verify_password(plain_password, hashed_password):
    return plain_password + "notreallyhashed" == hashed_password or hashed_password == "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW" and plain_password == "secret"

# 模拟令牌解码
def fake_decode_token(token):
    # 简化版，实际应用中应该使用JWT
    if token in [user["username"] for user in fake_users_db.values()]:
        return fake_users_db.get(token)
    return None

# 获取当前用户
async def get_current_user(token: str = Depends(oauth2_scheme)):
    user = fake_decode_token(token)
    if not user:
        raise HTTPException(
            status_code=401,
            detail="无效的认证凭证",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if user["disabled"]:
        raise HTTPException(status_code=400, detail="禁用的用户")
    return user

# 登录端点
@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user_dict = fake_users_db.get(form_data.username)
    if not user_dict:
        raise HTTPException(status_code=400, detail="用户名或密码错误")
    user = user_dict
    if not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="用户名或密码错误")
    return {"access_token": user["username"], "token_type": "bearer"}

# WebSocket连接管理器
class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}

    async def connect(self, websocket: WebSocket, username: str):
        await websocket.accept()
        self.active_connections[username] = websocket
        # 通知所有人新用户加入
        await self.broadcast(f"系统: {username} 加入了聊天室")

    def disconnect(self, username: str):
        if username in self.active_connections:
            del self.active_connections[username]
            # 通知所有人用户离开
            self.broadcast(f"系统: {username} 离开了聊天室")

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str):
        for connection in self.active_connections.values():
            await connection.send_text(message)

manager = ConnectionManager()

# WebSocket端点
@app.websocket("/ws/{username}")
async def websocket_endpoint(websocket: WebSocket, username: str):
    # 简单的认证检查
    if username not in fake_users_db:
        await websocket.close()
        return
    
    await manager.connect(websocket, username)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(f"{username}: {data}")
    except WebSocketDisconnect:
        manager.disconnect(username)

# 获取当前在线用户
@app.get("/online-users/")
async def get_online_users(current_user = Depends(get_current_user)):
    return {"online_users": list(manager.active_connections.keys())}
```

运行这个应用：
```bash
uvicorn chat_app:app --reload
```

你可以使用WebSocket客户端（如[wscat](https://www.npmjs.com/package/wscat)）连接到聊天服务器，测试实时聊天功能：
```bash
wscat -c ws://localhost:8000/ws/merlin
```

## 🚀 实战挑战
现在，让我们来完成一个更复杂的实战挑战：

1. 扩展我们的聊天系统，添加私聊功能（允许向特定用户发送消息）
2. 实现消息持久化，将聊天记录保存到模拟数据库中
3. 添加消息历史记录查询功能
4. 实现更安全的认证机制，使用真实的JWT令牌

## 🧠 知识测试
1. FastAPI的路由器（APIRouter）有什么作用？
2. 如何在FastAPI中实现依赖项的嵌套？
3. 中间件和依赖项的区别是什么？
4. FastAPI如何支持WebSocket？
5. 后台任务的应用场景有哪些？

## 📝 系统总结
通过本章节的学习，我们掌握了FastAPI的高级特性，包括：
- 高级路由技术和路由器的使用
- 复杂的依赖注入系统和类依赖项
- 认证和授权机制的实现
- 中间件的使用和自定义
- WebSocket实时通信功能
- 后台任务的处理

这些高级特性使FastAPI成为构建现代化、高性能Web应用的理想选择，无论是构建RESTful API、实时Web应用还是需要复杂认证和授权的系统，FastAPI都能满足需求。

## 📚 资源链接
- [FastAPI高级用户指南](https://fastapi.tiangolo.com/advanced/)
- [FastAPI安全文档](https://fastapi.tiangolo.com/tutorial/security/)
- [FastAPI WebSocket文档](https://fastapi.tiangolo.com/advanced/websockets/)
- [OAuth2规范](https://oauth.net/2/)
- [JWT官方网站](https://jwt.io/)