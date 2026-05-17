#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FastAPI认证、WebSocket和后台任务示例

这个文件展示了FastAPI中的三项高级特性：
1. 基于JWT的用户认证系统
2. WebSocket实时通信功能
3. 后台任务处理

这些特性结合使用可以构建强大的实时Web应用程序。
"""

from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks, status, WebSocket, WebSocketDisconnect
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, EmailStr
from typing import List, Dict, Optional, Set
from datetime import datetime, timedelta
import jwt
import bcrypt
import asyncio
import uuid
import secrets
import time

# 创建FastAPI应用
app = FastAPI(
    title="魔法通信学院",
    description="探索FastAPI认证、WebSocket和后台任务魔法",
    version="1.0.0"
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 实际应用中应限制来源
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# JWT配置
SECRET_KEY = "your-secret-key-change-it-in-production"  # 实际应用中应使用环境变量
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

# 模拟数据库
users_db = {}
magic_messages = []
refresh_tokens = set()

# 认证相关模型
class UserBase(BaseModel):
    """用户基本模型"""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    full_name: Optional[str] = Field(None, max_length=100)

class UserCreate(UserBase):
    """创建用户模型"""
    password: str = Field(..., min_length=8, description="至少8个字符的密码")

class User(UserBase):
    """用户响应模型"""
    id: str
    is_active: bool
    created_at: datetime
    role: str  # 可以是 'student', 'wizard', 'admin'
    
    class Config:
        orm_mode = True

class Token(BaseModel):
    """JWT令牌模型"""
    access_token: str
    token_type: str
    refresh_token: str

class TokenData(BaseModel):
    """令牌数据模型"""
    username: Optional[str] = None

class MagicMessage(BaseModel):
    """魔法消息模型"""
    id: str
    content: str
    sender_id: str
    receiver_id: Optional[str] = None  # None 表示广播消息
    created_at: datetime
    is_read: bool = False

class SendMagicMessage(BaseModel):
    """发送魔法消息模型"""
    content: str = Field(..., min_length=1, max_length=500)
    receiver_id: Optional[str] = None  # None 表示广播消息

# 认证工具函数
def get_password_hash(password: str) -> str:
    """生成密码哈希值"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """验证密码是否正确"""
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """创建访问令牌"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def create_refresh_token() -> str:
    """创建刷新令牌"""
    return secrets.token_urlsafe(32)

# OAuth2密码流程
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# 依赖项
async def get_current_user(token: str = Depends(oauth2_scheme)) -> Dict[str, Any]:
    """获取当前认证用户"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="魔法令牌无效或已过期",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except JWTError:
        raise credentials_exception
    
    user = users_db.get(username)
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(current_user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
    """获取当前活跃用户"""
    if not current_user["is_active"]:
        raise HTTPException(status_code=400, detail="用户已被禁用")
    return current_user

# WebSocket管理器
class ConnectionManager:
    """WebSocket连接管理器"""
    def __init__(self):
        # 存储用户ID到WebSocket连接的映射
        self.active_connections: Dict[str, WebSocket] = {}
        # 存储聊天室的组连接
        self.chat_rooms: Dict[str, Set[WebSocket]] = {}
    
    async def connect(self, websocket: WebSocket, user_id: str):
        """建立WebSocket连接"""
        await websocket.accept()
        self.active_connections[user_id] = websocket
        # 默认加入公共聊天室
        if "public" not in self.chat_rooms:
            self.chat_rooms["public"] = set()
        self.chat_rooms["public"].add(websocket)
    
    def disconnect(self, user_id: str):
        """断开WebSocket连接"""
        if user_id in self.active_connections:
            websocket = self.active_connections[user_id]
            # 从所有聊天室中移除
            for room in self.chat_rooms.values():
                if websocket in room:
                    room.remove(websocket)
            # 删除连接
            del self.active_connections[user_id]
    
    async def send_personal_message(self, message: str, websocket: WebSocket):
        """发送私人消息"""
        await websocket.send_text(message)
    
    async def broadcast(self, message: str, room: str = "public"):
        """广播消息到特定聊天室"""
        if room in self.chat_rooms:
            for connection in self.chat_rooms[room]:
                await connection.send_text(message)
    
    async def join_room(self, websocket: WebSocket, room: str):
        """加入特定聊天室"""
        if room not in self.chat_rooms:
            self.chat_rooms[room] = set()
        self.chat_rooms[room].add(websocket)
    
    async def leave_room(self, websocket: WebSocket, room: str):
        """离开特定聊天室"""
        if room in self.chat_rooms and websocket in self.chat_rooms[room]:
            self.chat_rooms[room].remove(websocket)

# 创建WebSocket管理器实例
manager = ConnectionManager()

# 后台任务函数
async def send_daily_reminder(email: str, username: str):
    """发送每日提醒邮件（模拟）"""
    # 模拟延时
    await asyncio.sleep(5)  # 实际应用中这个延时会更长
    print(f"[后台任务] 向 {username} ({email}) 发送每日魔法学习提醒")
    # 实际应用中，这里会使用邮件服务发送真实邮件

async def process_long_magic_spell(spell_id: str, complexity: int):
    """处理复杂的魔法咒语（模拟长时间运行的任务）"""
    print(f"[后台任务] 开始处理魔法咒语: {spell_id}, 复杂度: {complexity}")
    # 模拟魔法咒语处理时间与复杂度成正比
    await asyncio.sleep(complexity * 2)
    print(f"[后台任务] 魔法咒语处理完成: {spell_id}")

# API端点
@app.post("/users/", response_model=User, status_code=201)
async def create_user(user: UserCreate, background_tasks: BackgroundTasks):
    """创建新用户"""
    # 检查用户是否已存在
    if user.username in users_db:
        raise HTTPException(
            status_code=400,
            detail="该用户名已被其他魔法师占用"
        )
    
    # 创建新用户
    user_data = user.dict()
    user_data["id"] = str(uuid.uuid4())
    user_data["is_active"] = True
    user_data["created_at"] = datetime.now()
    user_data["role"] = "student"  # 默认角色为学生
    # 加密密码
    user_data["password"] = get_password_hash(user_data.pop("password"))
    
    # 保存用户
    users_db[user.username] = user_data
    
    # 添加后台任务：发送欢迎邮件
    background_tasks.add_task(send_daily_reminder, user.email, user.username)
    
    # 返回用户信息（不包含密码）
    return {k: v for k, v in user_data.items() if k != "password"}

@app.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    """获取访问令牌"""
    # 验证用户凭据
    user = users_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="魔法用户名或密码不正确",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 创建访问令牌
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["username"]}, expires_delta=access_token_expires
    )
    
    # 创建刷新令牌
    refresh_token = create_refresh_token()
    refresh_tokens.add(refresh_token)
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "refresh_token": refresh_token
    }

@app.post("/refresh", response_model=Token)
async def refresh_access_token(refresh_token: str = Form(...)):
    """使用刷新令牌获取新的访问令牌"""
    if refresh_token not in refresh_tokens:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的刷新令牌",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 实际应用中，这里应该验证刷新令牌并从中提取用户信息
    # 为简化示例，我们假设所有刷新令牌都有效，并随机选择一个用户
    # 注意：这只是为了演示，实际应用中不应这样做
    if users_db:
        username = next(iter(users_db.keys()))
        user = users_db[username]
        
        # 创建新的访问令牌
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user["username"]}, expires_delta=access_token_expires
        )
        
        # 创建新的刷新令牌并移除旧的
        refresh_tokens.remove(refresh_token)
        new_refresh_token = create_refresh_token()
        refresh_tokens.add(new_refresh_token)
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "refresh_token": new_refresh_token
        }
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="没有找到有效的用户",
        headers={"WWW-Authenticate": "Bearer"},
    )

@app.get("/users/me", response_model=User)
async def read_users_me(current_user: Dict[str, Any] = Depends(get_current_active_user)):
    """获取当前用户信息"""
    return {k: v for k, v in current_user.items() if k != "password"}

@app.post("/magic-messages", response_model=MagicMessage)
async def send_magic_message(
    message: SendMagicMessage,
    current_user: Dict[str, Any] = Depends(get_current_active_user)
):
    """发送魔法消息"""
    # 创建消息
    new_message = {
        "id": str(uuid.uuid4()),
        "content": message.content,
        "sender_id": current_user["id"],
        "receiver_id": message.receiver_id,
        "created_at": datetime.now(),
        "is_read": False
    }
    
    # 保存消息
    magic_messages.append(new_message)
    
    # 如果是私人消息且接收者在线，通过WebSocket发送
    if message.receiver_id and message.receiver_id in manager.active_connections:
        websocket = manager.active_connections[message.receiver_id]
        await manager.send_personal_message(
            f"私人消息: {current_user['username']}: {message.content}",
            websocket
        )
    # 如果是广播消息，通过WebSocket广播
    elif not message.receiver_id:
        await manager.broadcast(
            f"广播消息: {current_user['username']}: {message.content}"
        )
    
    return new_message

@app.get("/magic-messages", response_model=List[MagicMessage])
async def get_magic_messages(
    current_user: Dict[str, Any] = Depends(get_current_active_user),
    skip: int = 0,
    limit: int = 50
):
    """获取当前用户的消息"""
    # 过滤当前用户的消息（发送的或接收的）
    user_messages = [
        msg for msg in magic_messages
        if msg["sender_id"] == current_user["id"] or msg["receiver_id"] == current_user["id"] or msg["receiver_id"] is None
    ]
    
    # 按时间倒序排序并分页
    user_messages.sort(key=lambda x: x["created_at"], reverse=True)
    return user_messages[skip:skip + limit]

@app.post("/cast-spell/")
async def cast_spell(
    spell_name: str,
    complexity: int = 1,
    background_tasks: BackgroundTasks,
    current_user: Dict[str, Any] = Depends(get_current_active_user)
):
    """施展魔法咒语（使用后台任务处理）"""
    if complexity < 1 or complexity > 10:
        raise HTTPException(
            status_code=400,
            detail="魔法咒语的复杂度必须在1到10之间"
        )
    
    # 生成咒语ID
    spell_id = f"spell-{uuid.uuid4().hex[:8]}"
    
    # 添加后台任务处理咒语
    background_tasks.add_task(process_long_magic_spell, spell_id, complexity)
    
    return {
        "message": f"正在施展魔法咒语: {spell_name}",
        "spell_id": spell_id,
        "complexity": complexity,
        "estimated_time": f"约{complexity * 2}秒",
        "status": "咒语正在生效中，结果将通过心灵感应传达..."
    }

# WebSocket端点
@app.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: str):
    """WebSocket实时通信端点"""
    # 在实际应用中，应该验证用户身份
    # 这里简化为只检查用户是否存在
    user_exists = False
    for user in users_db.values():
        if user["id"] == user_id:
            user_exists = True
            break
    
    if not user_exists:
        # 如果用户不存在，拒绝连接
        await websocket.close(code=1008)  # Policy Violation
        return
    
    # 建立连接
    await manager.connect(websocket, user_id)
    try:
        # 发送欢迎消息
        await manager.send_personal_message(
            "欢迎来到魔法通信学院！你现在可以接收实时魔法消息了。",
            websocket
        )
        
        # 持续接收消息
        while True:
            data = await websocket.receive_text()
            # 这里可以处理从客户端发送的消息
            # 在实际应用中，应该验证消息格式和权限
            await manager.send_personal_message(f"你发送了: {data}", websocket)
    except WebSocketDisconnect:
        # 用户断开连接
        manager.disconnect(user_id)
        # 广播用户离开的消息
        await manager.broadcast(f"用户 {user_id} 已离开魔法通信网络")

# 首页端点
@app.get("/")
async def root():
    """魔法通信学院首页"""
    return {
        "message": "欢迎来到魔法通信学院！",
        "features": [
            "基于JWT的魔法认证系统",
            "WebSocket实时魔法通信",
            "后台魔法任务处理"
        ],
        "available_endpoints": [
            "/users/",  # 创建用户
            "/token",    # 获取认证令牌
            "/users/me", # 获取当前用户信息
            "/magic-messages", # 发送和接收魔法消息
            "/cast-spell/",    # 施展魔法咒语（后台任务）
            "/ws/{user_id}"    # WebSocket连接
        ],
        "documentation": "/docs"
    }

# 用于模拟表单数据的导入（在实际FastAPI中这是内置的，但为了代码完整性加入）
from fastapi import Form

# 处理JWT错误的导入
from jwt import PyJWTError as JWTError

if __name__ == "__main__":
    # 这部分代码仅在直接运行本文件时执行
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

"""
如何测试这个应用：

1. 运行应用：uvicorn 07-03-authentication_websocket.py:app --reload
2. 访问API文档：http://127.0.0.1:8000/docs

测试步骤：
1. 首先创建一个用户（POST /users/）
   示例请求体：
   {
     "username": "harry",
     "email": "harry@hogwarts.com",
     "full_name": "Harry Potter",
     "password": "magic1234"
   }

2. 获取访问令牌（POST /token）
   使用刚刚创建的用户名和密码

3. 使用令牌访问受保护的端点（GET /users/me）
   在请求头中添加：Authorization: Bearer YOUR_ACCESS_TOKEN

4. 发送魔法消息（POST /magic-messages）
   示例请求体：
   {
     "content": "Expecto Patronum!",
     "receiver_id": null  # 发送广播消息
   }

5. 测试后台任务（POST /cast-spell/）
   示例参数：
   - spell_name: "Fireball"
   - complexity: 3

6. 测试WebSocket连接
   使用WebSocket客户端连接到 ws://127.0.0.1:8000/ws/USER_ID
   （替换USER_ID为你创建的用户ID）
   可以使用浏览器的开发者工具、wscat等工具测试

这个示例展示了FastAPI中三项强大的高级特性：
1. 基于JWT的用户认证系统
2. WebSocket实时通信功能
3. 后台任务处理

这些特性结合使用可以构建强大的实时Web应用程序，如聊天应用、实时通知系统等。
"""