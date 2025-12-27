#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
02-02 异常链和重新引发异常
Python魔法学院 - 异常处理进阶示例代码
"""

# ========== 异常链 ==========
print("\n" + "=" * 50 + " 异常链（Exception Chaining） " + "=" * 50)

# 1. 隐式异常链
print("1. 隐式异常链示例:")


def process_data(data):
    try:
        # 这里可能发生原始异常
        result = int(data)
        return result * 2
    except ValueError as e:
        # 在处理异常时发生新异常，隐式链会保留原始异常
        raise RuntimeError("数据处理失败") from e


try:
    result = process_data("abc")
except RuntimeError as e:
    print(f"捕获到运行时异常: {e}")
    print(f"原始异常: {e.__cause__}")
    print(f"异常链: {e.__cause__.__class__.__name__}")

# 2. 显式异常链
print("\n2. 显式异常链示例:")


def validate_age(age_str):
    try:
        age = int(age_str)
        if age < 0:
            raise ValueError("年龄不能为负数")
        if age > 150:
            raise ValueError("年龄不能超过150岁")
        return age
    except ValueError as e:
        # 显式指定异常链
        raise ValueError(f"无效的年龄输入: '{age_str}'") from e


try:
    age = validate_age("-5")
except ValueError as e:
    print(f"捕获到验证异常: {e}")
    if e.__cause__:
        print(f"原始异常: {e.__cause__}")

# 3. 重新引发异常
print("\n3. 重新引发异常:")


def divide_numbers(a, b):
    try:
        return a / b
    except ZeroDivisionError as e:
        print(f"检测到除零错误: {e}")
        # 重新引发，保留原始异常信息
        raise


def safe_divide(a, b):
    try:
        return divide_numbers(a, b)
    except ZeroDivisionError as e:
        print(f"在safe_divide中捕获: {e}")
        # 可以选择添加额外信息后重新引发
        raise ZeroDivisionError(f"安全除法失败: {a}/{b}") from e


try:
    result = safe_divide(10, 0)
except ZeroDivisionError as e:
    print(f"最终捕获: {e}")
    if e.__cause__:
        print(f"原始异常: {e.__cause__}")

# 4. 抑制异常链
print("\n4. 抑制异常链:")


def risky_operation():
    try:
        return 1 / 0
    except ZeroDivisionError:
        # 使用 raise ... from None 来抑制异常链
        raise ValueError("操作失败，但不显示原始异常") from None


try:
    risky_operation()
except ValueError as e:
    print(f"捕获到值错误: {e}")
    print(f"__cause__是否为None: {e.__cause__ is None}")

# 5. 异常链的完整示例
print("\n5. 异常链的完整示例:")


class DataProcessor:
    def __init__(self, data_source):
        self.data_source = data_source

    def fetch_data(self):
        """模拟数据获取"""
        if self.data_source == "invalid":
            raise ConnectionError("无法连接到数据源")
        return ["1", "2", "abc", "4"]

    def process_item(self, item):
        """处理单个数据项"""
        try:
            return int(item) * 2
        except ValueError as e:
            raise ValueError(f"无法处理数据项 '{item}'") from e

    def process_all(self):
        """处理所有数据"""
        try:
            data = self.fetch_data()
            results = []
            for item in data:
                results.append(self.process_item(item))
            return results
        except ConnectionError as e:
            raise RuntimeError("数据处理器初始化失败") from e
        except ValueError as e:
            raise RuntimeError("数据处理过程中发生错误") from e


# 测试异常链
processor = DataProcessor("valid")
try:
    results = processor.process_all()
    print(f"处理结果: {results}")
except RuntimeError as e:
    print(f"运行时错误: {e}")
    if e.__cause__:
        print(f"原因: {e.__cause__}")
        if hasattr(e.__cause__, "__cause__") and e.__cause__.__cause__:
            print(f"根本原因: {e.__cause__.__cause__}")

# 测试连接错误
print("\n测试连接错误:")
processor_invalid = DataProcessor("invalid")
try:
    results = processor_invalid.process_all()
except RuntimeError as e:
    print(f"运行时错误: {e}")
    if e.__cause__:
        print(f"原因: {e.__cause__}")

print("\n" + "=" * 30 + " 异常链最佳实践 " + "=" * 30)
print("1. 使用 'from e' 保留异常链")
print("2. 使用 'from None' 抑制异常链")
print("3. 重新引发时保留上下文信息")
print("4. 在日志中记录完整的异常链")
print("5. 避免过度嵌套的异常处理")
