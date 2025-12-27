#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
02-06 数据库操作异常处理案例
Python魔法学院 - 异常处理进阶示例代码
"""

# ========== 数据库操作异常处理案例 ==========
print("\n" + "=" * 50 + " 数据库操作异常处理案例 " + "=" * 50)

import time
from contextlib import contextmanager
from typing import List, Dict, Any, Optional
import sqlite3


# 数据库异常类
class DatabaseError(Exception):
    """数据库基础异常"""

    pass


class ConnectionError(DatabaseError):
    """数据库连接异常"""

    pass


class TransactionError(DatabaseError):
    """事务处理异常"""

    pass


class IntegrityError(DatabaseError):
    """数据完整性异常"""

    pass


class TimeoutError(DatabaseError):
    """数据库操作超时异常"""

    pass


# 数据库连接管理器
class DatabaseConnection:
    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path
        self.connection = None
        self.transaction_level = 0

    def __enter__(self):
        try:
            if not self.connection:
                self.connection = sqlite3.connect(self.db_path, timeout=5.0)
                self.connection.execute("PRAGMA foreign_keys = ON")
            return self
        except sqlite3.Error as e:
            raise ConnectionError(f"无法连接到数据库: {e}") from e

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            try:
                if exc_type:
                    self.connection.rollback()
                    print("事务已回滚")
                else:
                    self.connection.commit()
            except sqlite3.Error as e:
                print(f"提交/回滚失败: {e}")
            finally:
                self.connection.close()
                self.connection = None

    def execute(self, query: str, params: tuple = ()) -> sqlite3.Cursor:
        """执行SQL查询"""
        if not self.connection:
            raise ConnectionError("数据库连接未建立")

        try:
            cursor = self.connection.cursor()
            cursor.execute(query, params)
            return cursor
        except sqlite3.OperationalError as e:
            if "timeout" in str(e).lower():
                raise TimeoutError(f"数据库操作超时: {e}") from e
            raise DatabaseError(f"数据库操作错误: {e}") from e
        except sqlite3.IntegrityError as e:
            raise IntegrityError(f"数据完整性错误: {e}") from e
        except sqlite3.Error as e:
            raise DatabaseError(f"数据库错误: {e}") from e

    def begin_transaction(self):
        """开始事务"""
        if self.transaction_level == 0:
            self.execute("BEGIN")
        self.transaction_level += 1

    def commit_transaction(self):
        """提交事务"""
        self.transaction_level -= 1
        if self.transaction_level == 0:
            self.connection.commit()

    def rollback_transaction(self):
        """回滚事务"""
        self.transaction_level -= 1
        if self.transaction_level == 0:
            self.connection.rollback()


# 数据访问对象
class UserDAO:
    def __init__(self, db_connection):
        self.db = db_connection

    def create_table(self):
        """创建用户表"""
        self.db.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """
        )

    def insert_user(self, username: str, email: str) -> int:
        """插入新用户"""
        cursor = self.db.execute(
            "INSERT INTO users (username, email) VALUES (?, ?)",
            (username, email),
        )
        return cursor.lastrowid

    def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """根据ID获取用户"""
        cursor = self.db.execute(
            "SELECT id, username, email, created_at FROM users WHERE id = ?",
            (user_id,),
        )
        row = cursor.fetchone()
        if row:
            return {
                "id": row[0],
                "username": row[1],
                "email": row[2],
                "created_at": row[3],
            }
        return None

    def get_all_users(self) -> List[Dict[str, Any]]:
        """获取所有用户"""
        cursor = self.db.execute(
            "SELECT id, username, email, created_at FROM users ORDER BY id"
        )
        return [
            {
                "id": row[0],
                "username": row[1],
                "email": row[2],
                "created_at": row[3],
            }
            for row in cursor.fetchall()
        ]

    def update_user(
        self, user_id: int, username: str = None, email: str = None
    ) -> bool:
        """更新用户信息"""
        updates = []
        params = []

        if username is not None:
            updates.append("username = ?")
            params.append(username)

        if email is not None:
            updates.append("email = ?")
            params.append(email)

        if not updates:
            return False

        params.append(user_id)
        self.db.execute(
            f"UPDATE users SET {', '.join(updates)} WHERE id = ?",
            tuple(params),
        )
        return True

    def delete_user(self, user_id: int) -> bool:
        """删除用户"""
        cursor = self.db.execute("DELETE FROM users WHERE id = ?", (user_id,))
        return cursor.rowcount > 0


# 业务服务层
class UserService:
    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path

    def _validate_user_data(self, username: str, email: str):
        """验证用户数据"""
        if not username or len(username.strip()) == 0:
            raise ValueError("用户名不能为空")
        if not email or "@" not in email:
            raise ValueError("邮箱格式不正确")
        if len(username) > 50:
            raise ValueError("用户名不能超过50个字符")
        if len(email) > 100:
            raise ValueError("邮箱不能超过100个字符")

    def create_user(self, username: str, email: str) -> Dict[str, Any]:
        """创建用户（带异常处理）"""
        self._validate_user_data(username, email)

        try:
            with DatabaseConnection(self.db_path) as db:
                dao = UserDAO(db)
                dao.create_table()

                user_id = dao.insert_user(username.strip(), email.strip())
                user = dao.get_user_by_id(user_id)

                if not user:
                    raise DatabaseError("创建用户后无法检索用户信息")

                return user

        except IntegrityError as e:
            if "username" in str(e):
                raise ValueError(f"用户名 '{username}' 已存在") from e
            elif "email" in str(e):
                raise ValueError(f"邮箱 '{email}' 已被注册") from e
            else:
                raise DatabaseError("数据完整性错误") from e

        except TimeoutError as e:
            raise DatabaseError("数据库操作超时，请稍后重试") from e

        except ConnectionError as e:
            raise DatabaseError("数据库连接失败") from e

        except Exception as e:
            raise DatabaseError(f"创建用户失败: {e}") from e

    def get_user(self, user_id: int) -> Optional[Dict[str, Any]]:
        """获取用户信息"""
        try:
            with DatabaseConnection(self.db_path) as db:
                dao = UserDAO(db)
                dao.create_table()
                return dao.get_user_by_id(user_id)

        except Exception as e:
            raise DatabaseError(f"获取用户信息失败: {e}") from e

    def update_user(
        self, user_id: int, username: str = None, email: str = None
    ) -> bool:
        """更新用户信息"""
        if username:
            self._validate_user_data(username, "test@example.com")
        if email:
            self._validate_user_data("testuser", email)

        try:
            with DatabaseConnection(self.db_path) as db:
                dao = UserDAO(db)
                dao.create_table()

                # 检查用户是否存在
                existing_user = dao.get_user_by_id(user_id)
                if not existing_user:
                    raise ValueError(f"用户ID {user_id} 不存在")

                return dao.update_user(user_id, username, email)

        except IntegrityError as e:
            if "username" in str(e):
                raise ValueError("用户名已存在") from e
            elif "email" in str(e):
                raise ValueError("邮箱已被其他用户使用") from e
            else:
                raise DatabaseError("数据完整性错误") from e

        except Exception as e:
            raise DatabaseError(f"更新用户信息失败: {e}") from e

    def delete_user(self, user_id: int) -> bool:
        """删除用户"""
        try:
            with DatabaseConnection(self.db_path) as db:
                dao = UserDAO(db)
                dao.create_table()

                # 检查用户是否存在
                existing_user = dao.get_user_by_id(user_id)
                if not existing_user:
                    raise ValueError(f"用户ID {user_id} 不存在")

                return dao.delete_user(user_id)

        except Exception as e:
            raise DatabaseError(f"删除用户失败: {e}") from e

    def get_all_users(self) -> List[Dict[str, Any]]:
        """获取所有用户"""
        try:
            with DatabaseConnection(self.db_path) as db:
                dao = UserDAO(db)
                dao.create_table()
                return dao.get_all_users()

        except Exception as e:
            raise DatabaseError(f"获取用户列表失败: {e}") from e


# 测试函数
def test_database_operations():
    """测试数据库操作"""
    service = UserService()

    print("🧪 测试数据库异常处理:")

    # 测试正常创建用户
    try:
        user1 = service.create_user("张三", "zhangsan@example.com")
        print(f"✅ 创建用户成功: {user1}")
    except Exception as e:
        print(f"❌ 创建用户失败: {e}")

    # 测试用户名重复
    try:
        user2 = service.create_user("张三", "zhangsan2@example.com")
        print(f"❌ 不应该成功创建: {user2}")
    except ValueError as e:
        print(f"✅ 正确捕获重复用户名: {e}")

    # 测试邮箱重复
    try:
        user3 = service.create_user("李四", "zhangsan@example.com")
        print(f"❌ 不应该成功创建: {user3}")
    except ValueError as e:
        print(f"✅ 正确捕获重复邮箱: {e}")

    # 测试数据验证
    try:
        user4 = service.create_user("", "test@example.com")
        print(f"❌ 不应该成功创建: {user4}")
    except ValueError as e:
        print(f"✅ 正确捕获验证错误: {e}")

    # 测试获取用户
    try:
        user = service.get_user(1)
        if user:
            print(f"✅ 获取用户成功: {user}")
        else:
            print("❌ 用户不存在")
    except Exception as e:
        print(f"❌ 获取用户失败: {e}")

    # 测试更新用户
    try:
        success = service.update_user(1, username="张三（更新）")
        if success:
            updated_user = service.get_user(1)
            print(f"✅ 更新用户成功: {updated_user}")
    except Exception as e:
        print(f"❌ 更新用户失败: {e}")

    # 测试删除用户
    try:
        success = service.delete_user(1)
        if success:
            print("✅ 删除用户成功")
            remaining_users = service.get_all_users()
            print(f"剩余用户数量: {len(remaining_users)}")
    except Exception as e:
        print(f"❌ 删除用户失败: {e}")

    # 测试获取不存在的用户
    try:
        user = service.get_user(999)
        print(f"获取不存在的用户: {user}")
    except Exception as e:
        print(f"❌ 获取不存在的用户失败: {e}")


if __name__ == "__main__":
    test_database_operations()

print("\n" + "=" * 30 + " 数据库异常处理最佳实践 " + "=" * 30)
print("1. 使用上下文管理器确保连接正确关闭")
print("2. 区分不同类型的数据库异常")
print("3. 实现适当的事务管理和回滚")
print("4. 验证数据完整性约束")
print("5. 处理连接超时和重试逻辑")
print("6. 记录详细的错误日志")
print("7. 向用户提供友好的错误信息")
