# -*- coding: utf-8 -*-
"""魔法学院的咒语构造术：魔法银行账户实现

学习目标：
- 理解类在实际项目中的应用
- 掌握如何设计和实现具有多个方法的类
- 了解如何处理边界情况和错误检查
- 学会在类之间实现交互功能

学徒注意事项：
- 重点关注类的设计思路和方法实现
- 练习时注意错误处理和边界条件检查
- 尝试扩展银行账户类的功能
"""
import time


# 魔法开场动画
def show_magic_intro():
    print("✨ 欢迎来到魔法学院的咒语构造术课堂！✨")
    print("正在打开魔法书...")
    for i in range(5):
        print("🔮" * (i + 1), end="\r")
        time.sleep(0.3)
    print("🔮🔮🔮🔮🔮 魔法书已完全打开！\n")


show_magic_intro()

print("\n✨ 魔法卷轴已激活！让我们开始实现魔法银行账户系统吧！\n")

# =======================================================
# 🎮 第四部分：魔法师的实践任务 - 魔法银行账户实现
# =======================================================
print("🎮 第四部分：魔法师的实践任务 - 魔法银行账户实现\n")


# 实现魔法银行账户类
class MagicBankAccount:
    def __init__(self, account_name, gold=0):
        # 初始化魔法账户
        self.account_name = account_name
        self.gold = gold  # 魔法金币数量
        print(f"✨ {account_name}的魔法账户已创建！初始金币：{gold}")

    def deposit(self, amount):
        # 存款魔法：向账户中添加魔法金币
        if amount > 0:
            self.gold += amount
            print(
                f"💰 魔法存款成功！{self.account_name}存入了{amount}枚魔法金币。"
            )
        else:
            print("❌ 存款数量必须大于0！")

    def withdraw(self, amount):
        # 取款魔法：从账户中取出魔法金币
        if amount <= 0:
            print("❌ 取款数量必须大于0！")
        elif amount > self.gold:
            print(
                f"❌ 魔法金币不足！当前余额：{self.gold}，无法取出{amount}枚金币。"
            )
        else:
            self.gold -= amount
            print(
                f"💸 魔法取款成功！{self.account_name}取出了{amount}枚魔法金币。"
            )

    def check_balance(self):
        # 查询魔法：查看账户当前魔法金币数量
        return self.gold

    def display_info(self):
        # 显示魔法：展示账户的完整信息
        print(
            f"🏦 魔法账户信息：\n  账户名：{self.account_name}\n  当前魔法金币：{self.gold} 枚"
        )


# 扩展：添加账户间转账功能
def transfer_money(from_account, to_account, amount):
    """
    实现魔法账户间的金币转账功能
    """
    if from_account.gold >= amount and amount > 0:
        from_account.withdraw(amount)
        to_account.deposit(amount)
        print(
            f"✨ 魔法转账成功！{from_account.account_name}向{to_account.account_name}转账{amount}枚金币。"
        )
    else:
        print(f"❌ 魔法转账失败！请检查转出账户余额或转账金额。")


# 扩展：添加利息计算功能
def calculate_interest(account, interest_rate=0.05):
    """
    计算并添加魔法利息
    """
    interest = account.gold * interest_rate
    account.gold += interest
    print(
        f"💰 魔法利息已计算并添加！{account.account_name}获得{interest:.2f}枚利息金币，当前余额：{account.gold}枚。"
    )


# 演示魔法银行账户的高级功能
def demonstrate_advanced_bank_features():
    print("🏦 演示魔法银行的高级功能：")

    # 创建多个账户
    harry_account = MagicBankAccount("哈利·波特", 2000)
    hermione_account = MagicBankAccount("赫敏·格兰杰", 1500)
    ron_account = MagicBankAccount("罗恩·韦斯莱", 800)

    print("\n初始账户状态：")
    harry_account.display_info()
    hermione_account.display_info()
    ron_account.display_info()

    print("\n执行转账操作：")
    transfer_money(harry_account, ron_account, 500)  # 哈利给罗恩转账500金币
    transfer_money(
        hermione_account, harry_account, 300
    )  # 赫敏给哈利转账300金币
    transfer_money(
        ron_account, hermione_account, 1000
    )  # 应该失败，罗恩金币不足

    print("\n转账后账户状态：")
    harry_account.display_info()
    hermione_account.display_info()
    ron_account.display_info()

    print("\n计算并添加利息：")
    calculate_interest(harry_account)
    calculate_interest(hermione_account)
    calculate_interest(ron_account, 0.07)  # 为罗恩提供更高的利率

    print("\n最终账户状态：")
    harry_account.display_info()
    hermione_account.display_info()
    ron_account.display_info()
    print()


# 执行基础银行功能演示
def demonstrate_magic_bank_account():
    print("🏦 演示魔法银行账户的基本使用：")
    # 测试魔法
    hermione_account = MagicBankAccount("赫敏·格兰杰", 1000)
    hermione_account.display_info()
    hermione_account.deposit(500)
    hermione_account.display_info()
    hermione_account.withdraw(200)
    hermione_account.display_info()
    hermione_account.withdraw(2000)  # 应该提示金币不足

    # 额外测试查询余额功能
    current_balance = hermione_account.check_balance()
    print(f"🔍 查询当前余额：{current_balance} 枚魔法金币")
    print()


# 运行演示
demonstrate_magic_bank_account()
print("📈 进阶挑战：魔法银行高级功能\n")
demonstrate_advanced_bank_features()

print("\n🎉 恭喜你完成了魔法银行账户系统的学习！\n")

# 炫酷的结束动画
for i in range(3, 0, -1):
    print("🌟 " * i + "魔法卷轴即将关闭" + "..." * i)
    time.sleep(0.5)

print(
    "\n🧙‍♂️ 记住：面向对象编程的真正力量在于构建可复用、可扩展的代码模块。继续你的魔法实践之旅吧！"
)
