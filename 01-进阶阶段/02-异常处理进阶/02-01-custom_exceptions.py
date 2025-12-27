#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
02-01 自定义异常类
Python魔法学院 - 异常处理进阶示例代码
"""

# ========== 自定义异常类 ==========
print("\n" + "=" * 50 + " 自定义异常类 " + "=" * 50)


class PaymentError(Exception):
    """支付相关异常的基类"""

    def __init__(self, message, error_code=None):
        super().__init__(message)
        self.error_code = error_code

    def __str__(self):
        if self.error_code:
            return f"[{self.error_code}] {super().__str__()}"
        return super().__str__()


class InsufficientFundsError(PaymentError):
    """余额不足异常"""

    def __init__(self, required_amount, available_amount):
        message = f"余额不足，需要 ¥{required_amount:.2f}，当前余额 ¥{available_amount:.2f}"
        super().__init__(message, "INSUFFICIENT_FUNDS")
        self.required_amount = required_amount
        self.available_amount = available_amount


class InvalidCardError(PaymentError):
    """无效卡片异常"""

    def __init__(self, card_number):
        masked_card = (
            f"****-****-****-{card_number[-4:]}"
            if len(card_number) >= 4
            else card_number
        )
        message = f"无效的卡片: {masked_card}"
        super().__init__(message, "INVALID_CARD")


class PaymentTimeoutError(PaymentError):
    """支付超时异常"""

    def __init__(self, timeout_seconds):
        message = f"支付超时，超过 {timeout_seconds} 秒"
        super().__init__(message, "PAYMENT_TIMEOUT")


# 模拟支付系统
class PaymentProcessor:
    def __init__(self, balance=1000):
        self.balance = balance

    def process_credit_card_payment(self, amount, card_number):
        """处理信用卡支付"""
        if not self._validate_card(card_number):
            raise InvalidCardError(card_number)

        if amount > 5000:  # 单笔限额
            raise PaymentError(
                "单笔支付金额不能超过5000元", "AMOUNT_LIMIT_EXCEEDED"
            )

        # 模拟超时
        import time

        time.sleep(0.1)  # 模拟网络延迟

        return f"信用卡支付成功: ¥{amount:.2f}"

    def process_balance_payment(self, amount):
        """处理余额支付"""
        if amount > self.balance:
            raise InsufficientFundsError(amount, self.balance)

        self.balance -= amount
        return f"余额支付成功: ¥{amount:.2f}，剩余余额: ¥{self.balance:.2f}"

    def _validate_card(self, card_number):
        """简单的卡号验证"""
        return len(card_number) == 16 and card_number.isdigit()


# 测试自定义异常
processor = PaymentProcessor()

print("测试自定义异常:")
test_cases = [
    (
        "信用卡支付",
        lambda: processor.process_credit_card_payment(100, "1234567890123456"),
    ),
    (
        "无效卡号",
        lambda: processor.process_credit_card_payment(100, "invalid"),
    ),
    ("余额不足", lambda: processor.process_balance_payment(2000)),
    ("正常余额支付", lambda: processor.process_balance_payment(100)),
]

for test_name, test_func in test_cases:
    print(f"\n测试: {test_name}")
    try:
        result = test_func()
        print(f"✅ 成功: {result}")
    except PaymentError as e:
        print(f"❌ 支付错误: {e}")
        if hasattr(e, "error_code"):
            print(f"   错误代码: {e.error_code}")
    except Exception as e:
        print(f"❌ 其他错误: {e}")

print("\n" + "=" * 30 + " 自定义异常最佳实践 " + "=" * 30)
print("1. 继承Exception或其子类")
print("2. 提供清晰的错误信息")
print("3. 添加错误代码便于程序处理")
print("4. 为相关异常创建基类")
print("5. 在异常消息中包含上下文信息")
