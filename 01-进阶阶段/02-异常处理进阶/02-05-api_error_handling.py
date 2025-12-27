#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
02-05 API错误处理案例
Python魔法学院 - 异常处理进阶示例代码
"""

# ========== API错误处理案例 ==========
print("\n" + "=" * 50 + " API错误处理案例 " + "=" * 50)

import json
import time
from typing import Dict, Any, Optional


# 自定义API异常
class APIError(Exception):
    """API基础异常"""

    def __init__(
        self, message: str, status_code: int = 500, error_code: str = None
    ):
        super().__init__(message)
        self.status_code = status_code
        self.error_code = error_code


class AuthenticationError(APIError):
    """认证错误"""

    def __init__(self, message: str = "认证失败"):
        super().__init__(message, 401, "AUTHENTICATION_FAILED")


class AuthorizationError(APIError):
    """授权错误"""

    def __init__(self, message: str = "权限不足"):
        super().__init__(message, 403, "AUTHORIZATION_FAILED")


class ValidationError(APIError):
    """数据验证错误"""

    def __init__(self, message: str, field: str = None):
        super().__init__(message, 400, "VALIDATION_ERROR")
        self.field = field


class NotFoundError(APIError):
    """资源未找到错误"""

    def __init__(self, resource: str, resource_id: str = None):
        message = f"{resource}不存在"
        if resource_id:
            message = f"{resource} '{resource_id}' 不存在"
        super().__init__(message, 404, "NOT_FOUND")


class RateLimitError(APIError):
    """请求频率限制错误"""

    def __init__(self, retry_after: int = 60):
        message = f"请求过于频繁，请在{retry_after}秒后重试"
        super().__init__(message, 429, "RATE_LIMIT_EXCEEDED")
        self.retry_after = retry_after


# API响应类
class APIResponse:
    def __init__(self, success: bool, data: Any = None, error: Dict = None):
        self.success = success
        self.data = data
        self.error = error

    def to_dict(self) -> Dict:
        response = {"success": self.success}
        if self.success:
            response["data"] = self.data
        else:
            response["error"] = self.error
        return response

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)


# 用户服务类
class UserService:
    def __init__(self):
        self.users = {
            "1": {"id": "1", "name": "张三", "email": "zhangsan@example.com"},
            "2": {"id": "2", "name": "李四", "email": "lisi@example.com"},
        }
        self.request_count = 0
        self.last_request_time = time.time()

    def _check_rate_limit(self):
        """检查请求频率限制"""
        current_time = time.time()
        if current_time - self.last_request_time < 1:  # 每秒最多1个请求
            if self.request_count >= 5:
                raise RateLimitError(1)
        else:
            self.request_count = 0
            self.last_request_time = current_time

        self.request_count += 1

    def _authenticate(self, token: str) -> bool:
        """模拟token认证"""
        return token == "valid_token_123"

    def get_user(self, user_id: str, token: str) -> APIResponse:
        """获取用户信息API"""
        try:
            # 频率限制检查
            self._check_rate_limit()

            # 认证检查
            if not self._authenticate(token):
                raise AuthenticationError()

            # 业务逻辑
            if user_id not in self.users:
                raise NotFoundError("用户", user_id)

            user = self.users[user_id]
            return APIResponse(True, user)

        except APIError as e:
            return APIResponse(
                False,
                error={
                    "code": e.error_code,
                    "message": str(e),
                    "status_code": e.status_code,
                },
            )
        except Exception as e:
            return APIResponse(
                False,
                error={
                    "code": "INTERNAL_ERROR",
                    "message": "服务器内部错误",
                    "status_code": 500,
                },
            )

    def create_user(self, user_data: Dict, token: str) -> APIResponse:
        """创建用户API"""
        try:
            # 频率限制检查
            self._check_rate_limit()

            # 认证检查
            if not self._authenticate(token):
                raise AuthenticationError()

            # 数据验证
            if not user_data.get("name"):
                raise ValidationError("用户名不能为空", "name")

            if not user_data.get("email"):
                raise ValidationError("邮箱不能为空", "email")

            if "@" not in user_data["email"]:
                raise ValidationError("邮箱格式不正确", "email")

            # 检查邮箱是否已存在
            for user in self.users.values():
                if user["email"] == user_data["email"]:
                    raise ValidationError("邮箱已被注册", "email")

            # 生成用户ID
            user_id = str(len(self.users) + 1)

            # 创建用户
            new_user = {
                "id": user_id,
                "name": user_data["name"],
                "email": user_data["email"],
            }
            self.users[user_id] = new_user

            return APIResponse(True, new_user)

        except APIError as e:
            return APIResponse(
                False,
                error={
                    "code": e.error_code,
                    "message": str(e),
                    "status_code": e.status_code,
                    "field": getattr(e, "field", None),
                },
            )
        except Exception as e:
            return APIResponse(
                False,
                error={
                    "code": "INTERNAL_ERROR",
                    "message": "服务器内部错误",
                    "status_code": 500,
                },
            )

    def update_user(
        self, user_id: str, user_data: Dict, token: str
    ) -> APIResponse:
        """更新用户信息API"""
        try:
            # 频率限制检查
            self._check_rate_limit()

            # 认证检查
            if not self._authenticate(token):
                raise AuthenticationError()

            # 检查用户是否存在
            if user_id not in self.users:
                raise NotFoundError("用户", user_id)

            # 数据验证
            if "email" in user_data and "@" not in user_data["email"]:
                raise ValidationError("邮箱格式不正确", "email")

            # 检查邮箱冲突（排除当前用户）
            if "email" in user_data:
                for uid, user in self.users.items():
                    if uid != user_id and user["email"] == user_data["email"]:
                        raise ValidationError("邮箱已被其他用户使用", "email")

            # 更新用户
            self.users[user_id].update(user_data)
            return APIResponse(True, self.users[user_id])

        except APIError as e:
            return APIResponse(
                False,
                error={
                    "code": e.error_code,
                    "message": str(e),
                    "status_code": e.status_code,
                    "field": getattr(e, "field", None),
                },
            )
        except Exception as e:
            return APIResponse(
                False,
                error={
                    "code": "INTERNAL_ERROR",
                    "message": "服务器内部错误",
                    "status_code": 500,
                },
            )


# API控制器
class APIController:
    def __init__(self):
        self.user_service = UserService()

    def handle_request(
        self, method: str, path: str, data: Dict = None, token: str = None
    ) -> APIResponse:
        """处理API请求"""
        try:
            if method == "GET" and path.startswith("/users/"):
                user_id = path.split("/")[-1]
                return self.user_service.get_user(user_id, token or "")

            elif method == "POST" and path == "/users":
                return self.user_service.create_user(data or {}, token or "")

            elif method == "PUT" and path.startswith("/users/"):
                user_id = path.split("/")[-1]
                return self.user_service.update_user(
                    user_id, data or {}, token or ""
                )

            else:
                return APIResponse(
                    False,
                    error={
                        "code": "NOT_FOUND",
                        "message": "API端点不存在",
                        "status_code": 404,
                    },
                )

        except Exception as e:
            return APIResponse(
                False,
                error={
                    "code": "INTERNAL_ERROR",
                    "message": "服务器内部错误",
                    "status_code": 500,
                },
            )


# 测试API
def test_api():
    controller = APIController()

    # 测试用例
    test_cases = [
        ("GET", "/users/1", None, "valid_token_123", "获取现有用户"),
        ("GET", "/users/999", None, "valid_token_123", "获取不存在的用户"),
        ("GET", "/users/1", None, "invalid_token", "无效token"),
        (
            "POST",
            "/users",
            {"name": "王五", "email": "wangwu@example.com"},
            "valid_token_123",
            "创建新用户",
        ),
        (
            "POST",
            "/users",
            {"name": "", "email": "test@example.com"},
            "valid_token_123",
            "创建用户-验证失败",
        ),
        (
            "PUT",
            "/users/1",
            {"email": "newemail@example.com"},
            "valid_token_123",
            "更新用户信息",
        ),
        (
            "PUT",
            "/users/999",
            {"name": "新名字"},
            "valid_token_123",
            "更新不存在的用户",
        ),
    ]

    for method, path, data, token, description in test_cases:
        print(f"\n🧪 测试: {description}")
        print(f"请求: {method} {path}")

        response = controller.handle_request(method, path, data, token)

        if response.success:
            print("✅ 成功:")
            print(json.dumps(response.data, ensure_ascii=False, indent=2))
        else:
            print("❌ 失败:")
            print(json.dumps(response.error, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    test_api()

print("\n" + "=" * 30 + " API错误处理最佳实践 " + "=" * 30)
print("1. 使用有意义的HTTP状态码")
print("2. 提供结构化的错误响应")
print("3. 实现适当的认证和授权")
print("4. 添加请求频率限制")
print("5. 详细的输入验证")
print("6. 统一的异常处理机制")
print("7. 记录错误日志用于调试")
