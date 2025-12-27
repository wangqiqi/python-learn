#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
02-03 上下文管理器与异常处理
Python魔法学院 - 异常处理进阶示例代码
"""

# ========== 上下文管理器与异常处理 ==========
print("\n" + "=" * 50 + " 上下文管理器与异常处理 " + "=" * 50)

# 1. 基本的上下文管理器
print("1. 基本的上下文管理器:")


class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        print(f"打开文件: {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"关闭文件: {self.filename}")
        if self.file:
            self.file.close()

        # 如果发生异常，返回False让异常继续传播
        # 返回True则抑制异常
        if exc_type:
            print(
                f"在上下文管理器中检测到异常: {exc_type.__name__}: {exc_val}"
            )
            return False  # 让异常继续传播
        return True


# 使用基本的上下文管理器
try:
    with FileManager("test.txt", "w") as f:
        f.write("Hello, World!\n")
        # 模拟一个异常
        raise ValueError("测试异常")
except ValueError as e:
    print(f"捕获到异常: {e}")

print("\n2. 使用contextlib简化上下文管理器:")

from contextlib import contextmanager


@contextmanager
def file_manager(filename, mode):
    print(f"打开文件: {filename}")
    file = None
    try:
        file = open(filename, mode)
        yield file
    except Exception as e:
        print(f"文件操作中发生异常: {e}")
        raise
    finally:
        if file:
            print(f"关闭文件: {filename}")
            file.close()


# 使用装饰器版本的上下文管理器
try:
    with file_manager("test2.txt", "w") as f:
        f.write("Hello from contextmanager!\n")
        raise IOError("网络错误")
except IOError as e:
    print(f"捕获到IO错误: {e}")

print("\n3. 异常处理与资源管理的组合:")


class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connected = False

    def __enter__(self):
        print(f"连接到数据库: {self.db_name}")
        self.connected = True
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"断开数据库连接: {self.db_name}")
        self.connected = False

        # 记录异常但不抑制
        if exc_type:
            print(f"数据库操作中发生异常: {exc_type.__name__}")
            # 可以在这里执行清理操作
        return False

    def execute_query(self, query):
        if not self.connected:
            raise ConnectionError("数据库未连接")
        if "error" in query:
            raise RuntimeError("查询执行失败")
        return f"查询结果: {query}"


# 组合使用异常处理和上下文管理器
def perform_database_operation(db_name, query):
    try:
        with DatabaseConnection(db_name) as db:
            result = db.execute_query(query)
            print(f"操作成功: {result}")
            return result
    except ConnectionError as e:
        print(f"连接错误: {e}")
        raise
    except RuntimeError as e:
        print(f"运行时错误: {e}")
        raise
    except Exception as e:
        print(f"意外错误: {e}")
        raise


# 测试正常情况
print("\n正常情况:")
perform_database_operation("my_db", "SELECT * FROM users")

# 测试异常情况
print("\n异常情况:")
try:
    perform_database_operation("my_db", "SELECT * FROM error_table")
except Exception as e:
    print(f"最终捕获: {e}")

print("\n4. 多层上下文管理器的异常处理:")


@contextmanager
def transaction_manager(db_name):
    print(f"开始事务: {db_name}")
    try:
        yield f"事务上下文: {db_name}"
        print(f"提交事务: {db_name}")
    except Exception as e:
        print(f"回滚事务: {db_name} - {e}")
        raise
    finally:
        print(f"清理事务资源: {db_name}")


def complex_operation(db_name, operation_type):
    with DatabaseConnection(db_name) as db:
        with transaction_manager(db_name) as tx:
            print(f"执行操作: {operation_type} 在 {tx}")
            if operation_type == "fail":
                raise ValueError("操作失败")
            return f"操作 {operation_type} 成功"


# 测试多层上下文管理器
print("\n多层上下文管理器 - 成功:")
try:
    result = complex_operation("complex_db", "success")
    print(result)
except Exception as e:
    print(f"错误: {e}")

print("\n多层上下文管理器 - 失败:")
try:
    result = complex_operation("complex_db", "fail")
except Exception as e:
    print(f"错误: {e}")

print("\n5. 异常处理装饰器:")


def exception_handler(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"函数 {func.__name__} 执行失败: {e}")
            raise

    return wrapper


@exception_handler
def risky_function(operation):
    if operation == "divide_by_zero":
        return 1 / 0
    elif operation == "file_error":
        with open("nonexistent_file.txt", "r") as f:
            return f.read()
    else:
        return f"成功执行: {operation}"


# 测试异常处理装饰器
print("\n异常处理装饰器测试:")
test_operations = ["normal", "divide_by_zero", "file_error"]

for op in test_operations:
    try:
        result = risky_function(op)
        print(result)
    except Exception as e:
        print(f"装饰器捕获到异常: {e}")

print("\n" + "=" * 30 + " 上下文管理器最佳实践 " + "=" * 30)
print("1. 使用上下文管理器确保资源正确释放")
print("2. 在__exit__中处理异常，但通常不要抑制")
print("3. 使用contextlib简化上下文管理器创建")
print("4. 多层上下文管理器按从外到内的顺序清理")
print("5. 异常处理装饰器可以与上下文管理器结合使用")
