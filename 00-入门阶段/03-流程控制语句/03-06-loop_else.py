"""
🔄 循环的奇妙伙伴：Python循环else子句详解

学习目标：
- 理解循环else子句的基本概念和作用机制
- 掌握在for循环中使用else子句的方法
- 学会在while循环中使用else子句的技巧
- 了解循环else的实际应用场景
- 理解循环else的优缺点

学徒注意事项：
- else子句只在循环正常结束时执行，被break中断则不执行
- 适用于检测"未找到"或"全部通过"的情况
- 可以减少额外标志变量的使用
- 初学时可能不太直观，需要多加练习理解
"""

# 导入必要的魔法卷轴
import time

def print_with_delay(text, delay=0.8):
    """打印文本并添加延迟，让输出更加平滑"""
    print(text)
    time.sleep(delay)

def show_title(title):
    """显示带有装饰线的标题"""
    print(f"\n{'-' * 50}")
    print(f"{title}")
    print(f"{'-' * 50}")

def animate_text(text, delay=0.03):
    """逐字显示文本，创造动画效果"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")
    animate_text("欢迎来到Python魔法学院 - 循环的奇妙伙伴课堂！", 0.05)
    time.sleep(0.5)
    animate_text("在这里，你将学习Python中独特的循环else子句魔法！", 0.05)
    time.sleep(0.5)
    animate_text("这个神奇的魔法可以让你在循环正常结束时执行特殊代码！", 0.05)
    print("✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨")

# 启动魔法课程
show_magic_intro()

show_title("🔍 什么是循环的else子句？")
print_with_delay("Python中的循环可以与else子句结合使用，这是Python的一个特性：")
print_with_delay("✅ else子句会在循环正常结束时执行（没有被break语句中断）")
print_with_delay("✅ 这适用于for循环和while循环")
print_with_delay("✅ 它可以用来判断循环是否找到了目标或完成了所有迭代")
print_with_delay("✅ 格式：for/while 循环体 else: 当循环正常结束时执行的代码")

# for循环与else子句
show_title("🔄 for循环与else子句")
print_with_delay("让我们先看看在for循环中如何使用else子句。")

# 示例1：查找元素并使用else子句
print_with_delay("\n示例1：查找特定元素")
items = ["魔法棒", "咒语书", "水晶球", "魔法袍", "魔法帽"]
search_item = "水晶球"

print_with_delay(f"在以下物品中查找'{search_item}'：")
print_with_delay(f"{items}")

for item in items:
    print_with_delay(f"  检查物品：{item}")
    if item == search_item:
        print_with_delay(f"  🎉 找到了{item}！")
        break  # 找到后立即退出循环
else:
    # 只有当循环没有被break中断时才会执行
    print_with_delay(f"  ❌ 没有找到{item}")

# 示例2：检查所有元素是否满足条件
print_with_delay("\n示例2：检查所有元素是否满足条件")
numbers = [2, 4, 6, 8, 10]
print_with_delay(f"数字列表：{numbers}")
print_with_delay("检查所有数字是否都是偶数：")

for num in numbers:
    print_with_delay(f"  检查数字：{num}")
    if num % 2 != 0:
        print_with_delay(f"  ❌ 发现奇数：{num}")
        break  # 发现不满足条件的元素，中断循环
else:
    # 所有元素都满足条件
    print_with_delay("  ✅ 所有数字都是偶数！")

# 示例3：验证用户输入
print_with_delay("\n示例3：验证用户输入")
valid_names = ["哈利", "赫敏", "罗恩", "邓布利多", "斯内普"]
print_with_delay(f"有效的魔法师名字：{valid_names}")

# 模拟用户输入
user_inputs = ["马尔福", "赫敏"]

for name in user_inputs:
    print_with_delay(f"\n> 用户输入的名字：{name}")
    
    for valid_name in valid_names:
        if name == valid_name:
            print_with_delay(f"  ✅ 验证通过！'{name}'是有效的魔法师名字")
            break  # 找到匹配的名字，中断内部循环
    else:
        # 内部循环没有找到匹配的名字
        print_with_delay(f"  ❌ 验证失败！'{name}'不是有效的魔法师名字")

# while循环与else子句
show_title("🔄 while循环与else子句")
print_with_delay("while循环同样可以使用else子句。")

# 示例4：在while循环中使用else子句
print_with_delay("\n示例4：在while循环中使用else子句")
print_with_delay("模拟一个倒计时程序，正常完成倒计时后执行else中的代码")

countdown = 3
while countdown > 0:
    print_with_delay(f"  ⏰ 倒计时：{countdown}")
    countdown -= 1
else:
    # 只有当countdown变为0而不是被break中断时才会执行
    print_with_delay("  🎉 倒计时结束！")

# 示例5：在while循环中使用else检测循环中断
print_with_delay("\n示例5：在while循环中使用else检测循环中断")
print_with_delay("模拟一个简单的密码猜测程序")

max_attempts = 3
attempt = 1
secret_password = "magic123"

print_with_delay(f"请输入密码（最多{max_attempts}次机会）：")
print_with_delay("（为了演示，我们直接告诉你正确密码是'magic123'）")

while attempt <= max_attempts:
    print_with_delay(f"\n第{attempt}次尝试：")
    
    # 模拟用户输入
    if attempt == 3:
        user_password = "magic123"  # 最后一次尝试输入正确密码
    else:
        user_password = "wrong"
    
    print_with_delay(f"  输入的密码：{'*' * len(user_password)}")
    
    if user_password == secret_password:
        print_with_delay("  🎉 密码正确！")
        break  # 密码正确，中断循环
    else:
        print_with_delay("  ❌ 密码错误！")
        if attempt < max_attempts:
            print_with_delay(f"  你还有{max_attempts - attempt}次机会")
        else:
            print_with_delay("  你已经用完了所有尝试机会")
    
    attempt += 1
else:
    # 只有当循环没有被break中断时才会执行（即所有尝试都失败）
    print_with_delay("  🔒 账户已被锁定！")

# 循环else的实际应用场景
show_title("💡 循环else的实际应用场景")
print_with_delay("让我们看看循环else在实际编程中的应用场景！")

# 示例6：素数判断
print_with_delay("\n示例6：使用循环else判断素数")
def is_prime(number):
    """判断一个数是否为素数"""
    if number <= 1:
        return False
    if number <= 3:
        return True
    if number % 2 == 0 or number % 3 == 0:
        return False
    
    # 检查从5开始的所有可能的因数
    i = 5
    while i * i <= number:
        if number % i == 0 or number % (i + 2) == 0:
            return False
        i += 6
    
    return True

# 测试一些数字
numbers_to_test = [17, 25, 29, 100]
print_with_delay(f"测试以下数字是否为素数：{numbers_to_test}")

for num in numbers_to_test:
    if is_prime(num):
        print_with_delay(f"  ✅ {num} 是素数！")
    else:
        print_with_delay(f"  ❌ {num} 不是素数！")

# 示例7：查找文件中的特定行
print_with_delay("\n示例7：查找文件中的特定行")
# 模拟文件内容
file_lines = [
    "# 魔法学院学生名单",
    "哈利波特 - 格兰芬多",
    "赫敏格兰杰 - 格兰芬多",
    "罗恩韦斯莱 - 格兰芬多",
    "德拉科马尔福 - 斯莱特林",
    "# 课程安排"
]

search_text = "斯莱特林"
print_with_delay(f"在文件中查找包含'{search_text}'的行：")
print_with_delay("文件内容：")
for line in file_lines:
    print_with_delay(f"  {line}")

# 查找特定行
print_with_delay("\n开始查找：")
for line_number, line in enumerate(file_lines, 1):
    if search_text in line:
        print_with_delay(f"  🎉 在第{line_number}行找到：{line}")
        break
else:
    print_with_delay(f"  ❌ 文件中没有包含'{search_text}'的行")

# 循环else的优缺点
show_title("⚖️ 循环else的优缺点")
print_with_delay("循环else是Python的一个独特特性，了解它的优缺点有助于我们更好地使用它：")

print_with_delay("\n优点：")
print_with_delay("✅ 可以优雅地处理'未找到'或'全部通过'的情况")
print_with_delay("✅ 减少了额外的标志变量的使用")
print_with_delay("✅ 代码更加简洁和可读")
print_with_delay("✅ 符合Python的'优雅胜于丑陋'的设计哲学")

print_with_delay("\n缺点：")
print_with_delay("⚠️ 对于初学者来说可能不太直观")
print_with_delay("⚠️ 不熟悉Python的开发者可能需要时间适应")
print_with_delay("⚠️ 在某些复杂场景中可能使代码逻辑难以理解")

# 总结
show_title("📝 循环else总结")
print_with_delay("通过本示例，你已经学会了：")
print_with_delay("✅ 循环else子句的基本概念和用法")
print_with_delay("✅ 如何在for循环中使用else子句")
print_with_delay("✅ 如何在while循环中使用else子句")
print_with_delay("✅ 循环else的实际应用场景")
print_with_delay("✅ 循环else的优缺点")

print_with_delay("\n现在，你已经掌握了使用循环else子句的能力！")
print_with_delay("这个Python特有的特性可以让你的代码更加优雅和简洁！ 🚀")