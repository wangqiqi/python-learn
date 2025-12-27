#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01-08 综合示例：支付系统
Python魔法学院 - 面向对象编程高级特性综合应用
"""

# ========== 综合示例: 支付系统 ==========
print("\n" + "=" * 50 + " 综合示例: 面向对象支付系统 " + "=" * 50)

from abc import ABC, abstractmethod


# 抽象基类
class PaymentMethod(ABC):
    def __init__(self, owner_name):
        self.owner_name = owner_name
        self._transaction_count = 0

    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def validate_payment(self, amount):
        pass

    def get_transaction_count(self):
        return self._transaction_count

    def _increment_transaction(self):
        self._transaction_count += 1


# 具体支付方式 - 信用卡支付
class CreditCardPayment(PaymentMethod):
    def __init__(self, card_number, holder_name, expiry_date, cvv):
        super().__init__(holder_name)
        self._card_number = card_number  # 私有属性
        self.holder_name = holder_name
        self._expiry_date = expiry_date
        self._cvv = cvv

    def pay(self, amount):
        if not self.validate_payment(amount):
            raise ValueError("支付验证失败")

        # 模拟支付处理
        self._increment_transaction()
        masked_card = self._mask_card_number()
        return f"使用信用卡 {masked_card} 支付 ¥{amount:.2f}"

    def validate_payment(self, amount):
        # 简单的验证逻辑
        return amount > 0 and amount <= 10000  # 单笔限额1万元

    def _mask_card_number(self):
        # 私有方法，隐藏卡号的中间部分
        return f"****-****-****-{self._card_number[-4:]}"


# 具体支付方式 - 支付宝支付
class AlipayPayment(PaymentMethod):
    def __init__(self, account_id, holder_name, balance=0):
        super().__init__(holder_name)
        self.account_id = account_id
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("余额不能为负数")
        self._balance = value

    def pay(self, amount):
        if not self.validate_payment(amount):
            raise ValueError("支付验证失败")

        if self._balance < amount:
            raise ValueError("余额不足")

        self._balance -= amount
        self._increment_transaction()
        return f"使用支付宝 {self.account_id} 支付 ¥{amount:.2f}, 剩余余额: ¥{self._balance:.2f}"

    def validate_payment(self, amount):
        return amount > 0 and self._balance >= amount

    def top_up(self, amount):
        if amount <= 0:
            raise ValueError("充值金额必须大于0")
        self._balance += amount
        return f"成功充值 ¥{amount:.2f}, 当前余额: ¥{self._balance:.2f}"


# 订单类 - 使用多态和继承
class Order:
    # 类属性
    order_count = 0

    def __init__(self, items, customer_name):
        # 自增订单计数
        Order.order_count += 1
        self.order_id = Order.order_count
        self.items = items
        self.customer_name = customer_name
        self.status = "待支付"
        self.payment_method = None
        self._creation_time = self._get_current_time()

    # 计算订单总金额
    def calculate_total(self):
        return sum(item["price"] * item["quantity"] for item in self.items)

    # 设置支付方式
    def set_payment_method(self, payment_method):
        if not isinstance(payment_method, PaymentMethod):
            raise TypeError("支付方式必须是PaymentMethod的子类实例")
        self.payment_method = payment_method

    # 处理支付 - 多态应用
    def process_payment(self):
        if not self.payment_method:
            raise ValueError("请先设置支付方式")

        total = self.calculate_total()
        try:
            result = self.payment_method.pay(total)
            self.status = "已支付"
            return result
        except Exception as e:
            self.status = "支付失败"
            raise e

    # 获取订单摘要
    def get_summary(self):
        total = self.calculate_total()
        return {
            "order_id": self.order_id,
            "customer": self.customer_name,
            "total_amount": total,
            "status": self.status,
            "payment_method": (
                self.payment_method.__class__.__name__
                if self.payment_method
                else None
            ),
            "items_count": len(self.items),
            "creation_time": self._creation_time,
        }

    def _get_current_time(self):
        from datetime import datetime

        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 字符串表示
    def __str__(self):
        return f"订单 #{self.order_id}: {self.status} - {self.customer_name}"

    def __repr__(self):
        return f"Order(id={self.order_id}, customer='{self.customer_name}', status='{self.status}')"


# 订单管理器 - 单例模式示例
class OrderManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.orders = []
        return cls._instance

    def add_order(self, order):
        self.orders.append(order)
        return order.order_id

    def get_order(self, order_id):
        for order in self.orders:
            if order.order_id == order_id:
                return order
        return None

    def get_orders_by_status(self, status):
        return [order for order in self.orders if order.status == status]

    def get_total_revenue(self):
        return sum(
            order.calculate_total()
            for order in self.orders
            if order.status == "已支付"
        )


# 主程序演示
if __name__ == "__main__":
    print("🧙‍♂️ Python魔法学院 - 面向对象支付系统演示 ✨")
    print("=" * 60)

    # 创建订单管理器（单例）
    order_manager = OrderManager()

    # 创建订单
    print("\n1. 创建订单:")
    order_items = [
        {"name": "Python编程魔法书", "price": 99.00, "quantity": 1},
        {"name": "魔法键盘", "price": 299.00, "quantity": 1},
        {"name": "魔法鼠标垫", "price": 29.00, "quantity": 2},
    ]
    order1 = Order(order_items, "魔法学徒小明")
    order_manager.add_order(order1)

    order2_items = [
        {"name": "魔法耳机", "price": 199.00, "quantity": 1},
        {"name": "魔法显示器", "price": 1299.00, "quantity": 1},
    ]
    order2 = Order(order2_items, "高级魔法师小红")
    order_manager.add_order(order2)

    print(f"订单1: {order1}")
    print(f"订单总金额: ¥{order1.calculate_total():.2f}")
    print(f"订单2: {order2}")
    print(f"订单总金额: ¥{order2.calculate_total():.2f}")

    # 创建支付方式
    print("\n2. 创建支付方式:")
    credit_card = CreditCardPayment("1234567890123456", "小明", "12/25", "123")
    alipay = AlipayPayment("xiaohong@example.com", "小红", 2000.00)

    print(f"信用卡支付: {credit_card.owner_name}")
    print(f"支付宝账户: {alipay.account_id}, 余额: ¥{alipay.balance:.2f}")

    # 设置支付方式并处理支付
    print("\n3. 处理支付（多态应用）:")
    order1.set_payment_method(credit_card)
    order2.set_payment_method(alipay)

    try:
        result1 = order1.process_payment()
        print(f"✅ {result1}")
    except Exception as e:
        print(f"❌ 订单1支付失败: {e}")

    try:
        result2 = order2.process_payment()
        print(f"✅ {result2}")
    except Exception as e:
        print(f"❌ 订单2支付失败: {e}")

    # 显示订单摘要
    print("\n4. 订单摘要:")
    for order in [order1, order2]:
        summary = order.get_summary()
        print(
            f"订单 #{summary['order_id']}: {summary['customer']} - ¥{summary['total_amount']:.2f} ({summary['status']})"
        )

    # 显示统计信息
    print("\n5. 系统统计:")
    print(f"总订单数: {len(order_manager.orders)}")
    print(f"已支付订单数: {len(order_manager.get_orders_by_status('已支付'))}")
    print(f"总营收: ¥{order_manager.get_total_revenue():.2f}")
    print(f"信用卡交易次数: {credit_card.get_transaction_count()}")
    print(f"支付宝交易次数: {alipay.get_transaction_count()}")

    print("\n" + "=" * 60)
    print("🎉 演示完成！这个示例展示了面向对象编程的高级特性：")
    print("   • 抽象基类和多态")
    print("   • 封装（私有属性和方法）")
    print("   • 继承和方法重写")
    print("   • 属性装饰器")
    print("   • 单例模式")
    print("   • 异常处理")
    print("=" * 60)
