#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
02-04 异常处理最佳实践
Python魔法学院 - 异常处理进阶示例代码
"""

# ========== 异常处理最佳实践 ==========
print("\n" + "=" * 50 + " 异常处理最佳实践 " + "=" * 50)

# 1. 明确指定异常类型
print("1. 明确指定异常类型（推荐）:")


def divide_numbers_good(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("错误：除数不能为零")
        return None
    except TypeError:
        print("错误：输入必须是数字")
        return None


def divide_numbers_bad(a, b):
    try:
        return a / b
    except:  # 不要这样做！
        print("发生了一些错误")
        return None


print("好的做法:")
result1 = divide_numbers_good(10, 0)
result2 = divide_numbers_good("10", 2)
print(f"结果: {result1}, {result2}")

print("\n不好的做法:")
result3 = divide_numbers_bad(10, 0)
print(f"结果: {result3}")

# 2. 避免过度使用异常进行流程控制
print("\n2. 避免过度使用异常进行流程控制:")


# 不好的做法：使用异常进行流程控制
def find_item_bad(items, target):
    try:
        return items.index(target)
    except ValueError:
        return -1


# 好的做法：正常流程处理
def find_item_good(items, target):
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1


items = [1, 2, 3, 4, 5]
print(
    f"查找5: 坏的做法 {find_item_bad(items, 5)}, 好的做法 {find_item_good(items, 5)}"
)
print(
    f"查找6: 坏的做法 {find_item_bad(items, 6)}, 好的做法 {find_item_good(items, 6)}"
)

# 3. 创建有意义的异常层次结构
print("\n3. 创建有意义的异常层次结构:")


class ApplicationError(Exception):
    """应用基础异常"""

    pass


class ValidationError(ApplicationError):
    """数据验证错误"""

    pass


class BusinessLogicError(ApplicationError):
    """业务逻辑错误"""

    pass


class DataAccessError(ApplicationError):
    """数据访问错误"""

    pass


def validate_user_data(user_data):
    if not user_data.get("name"):
        raise ValidationError("用户名不能为空")
    if not user_data.get("email"):
        raise ValidationError("邮箱不能为空")
    if "@" not in user_data["email"]:
        raise ValidationError("邮箱格式不正确")


def process_business_logic(user_data):
    if user_data.get("role") == "admin" and user_data.get("age", 0) < 18:
        raise BusinessLogicError("管理员必须年满18岁")


def save_to_database(user_data):
    # 模拟数据库保存
    if user_data.get("id") == "duplicate":
        raise DataAccessError("用户ID已存在")
    return f"用户 {user_data['name']} 保存成功"


def register_user(user_data):
    try:
        validate_user_data(user_data)
        process_business_logic(user_data)
        return save_to_database(user_data)
    except ValidationError as e:
        return f"验证失败: {e}"
    except BusinessLogicError as e:
        return f"业务逻辑错误: {e}"
    except DataAccessError as e:
        return f"数据访问错误: {e}"
    except Exception as e:
        return f"未知错误: {e}"


# 测试异常层次结构
test_users = [
    {"name": "张三", "email": "zhangsan@example.com"},
    {"name": "", "email": "lisi@example.com"},
    {"name": "王五", "email": "wangwu", "role": "admin", "age": 16},
    {"id": "duplicate", "name": "赵六", "email": "zhaoliu@example.com"},
]

for i, user in enumerate(test_users, 1):
    print(f"\n测试用户{i}: {register_user(user)}")

# 4. 记录异常信息
print("\n4. 记录异常信息:")

import logging
import traceback

# 配置日志
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def process_with_logging(data):
    try:
        # 模拟处理过程
        if data == "error":
            raise ValueError("处理数据时发生错误")
        return f"成功处理: {data}"
    except Exception as e:
        # 记录详细的异常信息
        logging.error(f"处理数据 '{data}' 时发生异常: {e}")
        logging.error(f"异常类型: {type(e).__name__}")
        logging.error(f"异常详情:\n{traceback.format_exc()}")
        raise


# 测试日志记录
print("\n测试异常日志记录:")
try:
    result = process_with_logging("error")
except ValueError:
    print("异常已被记录到日志")

# 5. 资源清理的最佳实践
print("\n5. 资源清理的最佳实践:")


# 好的做法：使用上下文管理器
class ResourceManager:
    def __init__(self, resource_name):
        self.resource_name = resource_name
        self.acquired = False

    def __enter__(self):
        print(f"获取资源: {self.resource_name}")
        self.acquired = True
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"释放资源: {self.resource_name}")
        self.acquired = False
        # 不抑制异常
        return False

    def use_resource(self):
        if not self.acquired:
            raise RuntimeError("资源未获取")
        return f"使用资源: {self.resource_name}"


def process_with_resource(data):
    with ResourceManager("database_connection") as resource:
        result = resource.use_resource()
        if data == "fail":
            raise ValueError("处理失败")
        return result


# 测试资源清理
print("\n资源清理测试:")
try:
    result = process_with_resource("success")
    print(result)
except ValueError as e:
    print(f"处理失败: {e}")

try:
    result = process_with_resource("fail")
except ValueError as e:
    print(f"处理失败: {e}")

# 6. 异常处理的性能考虑
print("\n6. 异常处理的性能考虑:")

import time


def performance_test():
    # 测试异常处理开销
    iterations = 100000

    # 不使用异常的版本
    start = time.time()
    result = 0
    for i in range(iterations):
        if i % 2 == 0:
            result += i
    no_exception_time = time.time() - start

    # 使用异常的版本（不推荐）
    start = time.time()
    result = 0
    for i in range(iterations):
        try:
            if i % 2 == 0:
                result += i
            else:
                raise ValueError("跳过")
        except ValueError:
            pass
    exception_time = time.time() - start

    print(f"不使用异常: {no_exception_time:.4f}秒")
    print(f"使用异常: {exception_time:.4f}秒")
    print(f"性能差异: {exception_time/no_exception_time:.1f}倍")


performance_test()

print("\n" + "=" * 30 + " 异常处理最佳实践总结 " + "=" * 30)
print("✅ 明确指定要捕获的异常类型")
print("✅ 提供有意义的错误信息")
print("✅ 保持异常处理的简洁性")
print("✅ 资源清理使用finally或上下文管理器")
print("✅ 避免过度使用异常进行流程控制")
print("✅ 记录异常信息便于调试")
print("✅ 创建有意义的异常层次结构")
print("✅ 考虑异常处理的性能影响")
