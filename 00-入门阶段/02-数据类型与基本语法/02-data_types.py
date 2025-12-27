"""📚 魔法数据元素：Python基本数据类型奇妙之旅

学习目标：
- 掌握Python的7种基本数据类型（整数、浮点数、字符串、布尔值、列表、元组、字典）
- 理解并熟练使用各种算术运算符、比较运算符
- 掌握数据类型转换的方法和应用场景
- 了解列表推导式的高级用法
- 能够将不同数据类型组合使用解决实际问题

学徒注意事项：
- 重点关注每种数据类型的特点和适用场景
- 练习时注意不同运算符的优先级和用法
- 可尝试修改示例代码，探索更多有趣的组合方式
"""

# 导入必要的魔法卷轴
import time


# 魔法开场动画
def show_magic_intro():
    """展示神秘的魔法开场动画"""
    magic_sparks = ["✨", "🌟", "💫", "⚡"]
    for spark in magic_sparks * 2:
        print(spark, end=" ", flush=True)
        time.sleep(0.2)
    print()
    time.sleep(0.5)
    print("📜 欢迎来到Python魔法学院的数据元素课堂！")
    print("在这个神奇的世界里，我们将探索Python的7种基本数据元素，")
    print("它们就像魔法世界的基石，帮助我们构建各种奇妙的程序法术！\n")
    time.sleep(1)


# 添加一些动画效果的魔法咒语
def print_with_delay(text, delay=0.3):
    """打印文本并添加一点延迟，增加阅读体验"""
    print(text)
    time.sleep(delay)


def show_title(title):
    """显示带有装饰的标题"""
    print_with_delay(f"\n{'='*5} {title} {'='*5}")


# 启动魔法展示
show_magic_intro()

# 1. 整数（int） - 数字世界的基础
show_title("🔢 整数类型 - 数字世界的基石")
age = 25  # 一个人的年龄
magic_number = 42  # 生命、宇宙及一切的终极答案
score = 100  # 满分成绩

print_with_delay(f"✨ 年龄: {age} 岁")
print_with_delay(f"✨ 魔法数字: {magic_number} (生命、宇宙及一切的终极答案！)")
print_with_delay(f"✨ 满分成绩: {score} 分")
print_with_delay(f"✨ 温度: {-5}°C (负数也很有用)")
print_with_delay(f"✨ 整数类型: {type(age)}")
print_with_delay("整数就像我们日常生活中的数字，可以进行各种数学运算！")

# 2. 浮点数（float） - 带小数点的魔法数字
show_title("💧 浮点数类型 - 带小数点的魔法数字")
pi = 3.14159  # 圆周率π的近似值
height = 1.75  # 一个人的身高（米）
weight = 68.5  # 一个人的体重（公斤）

print_with_delay(f"✨ 圆周率π: {pi} (圆的周长与直径之比)")
print_with_delay(f"✨ 身高: {height} 米")
print_with_delay(f"✨ 体重: {weight} 公斤")
print_with_delay(f"✨ 浮点数类型: {type(pi)}")
print_with_delay("浮点数就像可以无限细分的魔法沙子，能表示非常精确的数值！")

# 3. 字符串（str） - 文字魔法师
show_title("📝 字符串类型 - 文字魔法师")
name = "小明"
message = "你好，欢迎学习Python！"
poem = """床前明月光，
疑是地上霜。
举头望明月，
低头思故乡。"""

print_with_delay(f"✨ 名字: {name}")
print_with_delay(f"✨ 消息: {message}")
print_with_delay(f"✨ 古诗:\n{poem}")
print_with_delay(f"✨ 字符串类型: {type(name)}")

# 字符串操作 - 施展文字魔法
show_title("🔮 字符串操作 - 文字魔法秀")
# 字符串拼接
greeting = "你好，" + name + "！欢迎来到Python世界！"
print_with_delay(f"✨ 拼接魔法: {greeting}")

# 字符串重复
stars = "⭐️" * 10
print_with_delay(f"✨ 重复魔法: {stars}")

# 字符串长度
print_with_delay(f"✨ 名字长度: {len(name)} 个字符")

# 字符串索引和切片
print_with_delay(f"✨ 第一个字符: {name[0]}")
print_with_delay(f"✨ 子字符串: {message[0:3]}")

# 更多字符串魔法
print_with_delay(f"✨ 大声说: {message.upper()}")
print_with_delay(f"✨ 小声说: {message.lower()}")
print_with_delay(f"✨ 替换文字: {message.replace('Python', '魔法编程')}")

# 4. 布尔值（bool） - 逻辑的魔法
show_title("⚖️ 布尔值类型 - 逻辑的魔法")
is_student = True
is_raining = False

has_book = True
can_read = has_book and is_student  # 逻辑与
will_go_out = not is_raining  # 逻辑非

print_with_delay(f"✨ 是学生: {is_student}")
print_with_delay(f"✨ 在下雨: {is_raining}")
print_with_delay(f"✨ 有书且是学生: {can_read}")
print_with_delay(f"✨ 可以出去: {will_go_out}")
print_with_delay(f"✨ 布尔值类型: {type(is_student)}")
print_with_delay("布尔值就像判断魔法，帮助程序做出正确的决策！")

# 5. 列表（list） - 神奇的收纳盒
show_title("📦 列表类型 - 神奇的收纳盒")
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
numbers = [1, 2, 3, 4, 5]
mixed = ["小明", 25, True, 1.75]

print_with_delay(f"✨ 水果列表: {fruits}")
print_with_delay(f"✨ 第一个水果: {fruits[0]}")
print_with_delay(f"✨ 最后一个水果: {fruits[-1]}")

# 列表操作 - 收纳盒的魔法
print_with_delay(f"✨ 列表长度: {len(fruits)}")

fruits.append("西瓜")  # 添加元素
print_with_delay(f"✨ 添加西瓜后: {fruits}")

fruits.remove("香蕉")  # 删除元素
print_with_delay(f"✨ 删除香蕉后: {fruits}")

# 尝试更多列表魔法
numbers.reverse()
print_with_delay(f"✨ 数字列表反转: {numbers}")

numbers.sort()
print_with_delay(f"✨ 数字列表排序: {numbers}")

print_with_delay(f"✨ 列表类型: {type(fruits)}")
print_with_delay("列表就像一个神奇的收纳盒，可以装各种东西，还可以随意改变！")

# 6. 元组（tuple） - 不可变的魔法盒
show_title("🔒 元组类型 - 不可变的魔法盒")
dimensions = (100, 200)
colors = ("红", "绿", "蓝")

print_with_delay(f"✨ 尺寸元组: {dimensions}")
print_with_delay(f"✨ 第一个颜色: {colors[0]}")
print_with_delay(f"✨ 元组类型: {type(dimensions)}")

print_with_delay("⚠️ 注意：元组是不可变的，一旦创建就不能修改里面的内容！")
print_with_delay("# dimensions[0] = 150  # 这行代码会报错")
print_with_delay(
    "这让元组非常适合存储那些不应该被改变的重要数据，就像被施了保护魔法一样！"
)

# 7. 字典（dict） - 神奇的配对魔法
show_title("🔑 字典类型 - 神奇的配对魔法")
person = {
    "name": "小明",
    "age": 25,
    "is_student": True,
    "hobbies": ["阅读", "编程", "旅行"],
}

print_with_delay(f"✨ 个人信息字典: {person}")
print_with_delay(f"✨ 姓名: {person['name']}")
print_with_delay(f"✨ 年龄: {person['age']}")
print_with_delay(f"✨ 爱好: {person['hobbies']}")

# 字典操作 - 配对的魔法
person["email"] = "xiaoming@example.com"  # 添加新的键值对
print_with_delay(f"✨ 添加邮箱后: {person}")

person["age"] = 26  # 修改已有值
print_with_delay(f"✨ 更新年龄后: {person}")

# 查看更多字典信息
print_with_delay(f"✨ 所有键: {list(person.keys())}")
print_with_delay(f"✨ 所有值: {list(person.values())}")

print_with_delay(f"✨ 字典类型: {type(person)}")
print_with_delay("字典就像一本魔法字典，每个单词(键)都有对应的解释(值)！")

# 8. 算术运算符 - 数学魔法
show_title("🧮 算术运算符 - 数学魔法")
a = 10
b = 3
print_with_delay(f"让我们用 {a} 和 {b} 来施展数学魔法！")
print_with_delay(f"✨ 加法魔法: {a} + {b} = {a + b}！")
print_with_delay(f"✨ 减法魔法: {a} - {b} = {a - b}！")
print_with_delay(f"✨ 乘法魔法: {a} * {b} = {a * b}！")
print_with_delay(f"✨ 除法魔法: {a} / {b} = {a / b}！")
print_with_delay(f"✨ 整除魔法: {a} // {b} = {a // b}！(只取整数部分)")
print_with_delay(f"✨ 余数魔法: {a} % {b} = {a % b}！(除法的余数)")
print_with_delay(f"✨ 幂运算魔法: {a} ** {b} = {a ** b}！(10的3次方)")

# 9. 比较运算符 - 判断魔法
show_title("🔍 比较运算符 - 判断魔法")
print_with_delay(f"让我们比较 {a} 和 {b} 的大小关系！")
print_with_delay(f"✨ {a} > {b} = {a > b} (10大于3吗？)")
print_with_delay(f"✨ {a} < {b} = {a < b} (10小于3吗？)")
print_with_delay(f"✨ {a} == {b} = {a == b} (10等于3吗？)")
print_with_delay(f"✨ {a} != {b} = {a != b} (10不等于3吗？)")
print_with_delay(f"✨ {a} >= {b} = {a >= b} (10大于等于3吗？)")
print_with_delay(f"✨ {a} <= {b} = {a <= b} (10小于等于3吗？)")

# 10. 类型转换 - 变形魔法
show_title("🦋 类型转换 - 变形魔法")
# 整数转浮点数
int_to_float = float(5)
print_with_delay(
    f"✨ 变形！整数5 -> 浮点数: {int_to_float}, 类型: {type(int_to_float)}"
)

# 浮点数转整数
float_to_int = int(3.9)
print_with_delay(
    f"✨ 变形！浮点数3.9 -> 整数: {float_to_int}, 类型: {type(float_to_int)} (注意：会截断小数部分)"
)

# 整数转字符串
int_to_str = str(42)
print_with_delay(
    f"✨ 变形！整数42 -> 字符串: '{int_to_str}', 类型: {type(int_to_str)}"
)

# 字符串转整数
str_to_int = int("100")
print_with_delay(
    f"✨ 变形！字符串'100' -> 整数: {str_to_int}, 类型: {type(str_to_int)}"
)

# 字符串转浮点数
str_to_float = float("3.14")
print_with_delay(
    f"✨ 变形！字符串'3.14' -> 浮点数: {str_to_float}, 类型: {type(str_to_float)}"
)

# 11. 列表推导式 - 高级魔法技巧
show_title("✨ 列表推导式 - 高级魔法技巧")
print_with_delay("列表推导式是Python中非常强大的魔法技巧，可以快速创建列表！")

# 创建1-10的平方的列表
squares = [i**2 for i in range(1, 11)]
print_with_delay(f"✨ 1-10的平方: {squares}")

# 创建1-10中偶数的列表
evens = [i for i in range(1, 11) if i % 2 == 0]
print_with_delay(f"✨ 1-10中的偶数: {evens}")

# 更有趣的列表推导式示例
magic_numbers = [f"魔法数字-{i}" for i in range(1, 6)]
print_with_delay(f"✨ 自定义魔法列表: {magic_numbers}")

# 互动小测验
show_title("🎯 互动小测验")
print_with_delay(
    "你已经学习了Python的7种基本数据类型，现在让我们来测试一下吧！"
)
print_with_delay("思考：以下数据分别是什么类型？")
print_with_delay("1. 'Python' → 字符串")
print_with_delay("2. 3.14 → 浮点数")
print_with_delay("3. [1, 2, 3] → 列表")
print_with_delay("4. True → 布尔值")
print_with_delay("5. {'name': 'Python'} → 字典")
print_with_delay("6. 42 → 整数")
print_with_delay("7. (1, 2, 3) → 元组")

# 最终挑战：创建一个超级英雄信息卡
show_title("🏆 最终挑战 - 超级英雄信息卡")
print_with_delay(
    "现在，让我们使用所学的所有数据类型来创建一个超级英雄信息卡！"
)

superhero = {
    "name": "Python侠",
    "secret_identity": "Guido",
    "age": 32,  # 1991年诞生，到2023年的年龄
    "powers": ["代码编写", "数据分析", "自动化", "人工智能"],
    "weaknesses": ["速度较慢", "内存占用"],
    "is_active": True,
    "height": 1.85,
    "arch_enemies": ("Bug怪", "Error龙"),
    "catchphrase": "代码是最强的超能力！",
}

print_with_delay("✨ 超级英雄信息卡：")
print_with_delay(f"英雄名称: {superhero['name']}")
print_with_delay(f"真实身份: {superhero['secret_identity']}")
print_with_delay(f"年龄: {superhero['age']} 岁")
print_with_delay("超能力：")
for power in superhero["powers"]:
    print_with_delay(f"  - {power}")
print_with_delay("弱点：")
for weakness in superhero["weaknesses"]:
    print_with_delay(f"  - {weakness}")
print_with_delay(f"是否活跃: {superhero['is_active']}")
print_with_delay(f"身高: {superhero['height']} 米")
print_with_delay(f"宿敌: {superhero['arch_enemies']}")
print_with_delay(f"口头禅: {superhero['catchphrase']}")

# 完成学习提示
print("\n🎉🎉🎉 恭喜你完成了Python数据类型的奇妙之旅！ 🎉🎉🎉")
print("你已经掌握了Python的7种基本数据类型，以及如何使用它们来创造魔法！")
print("现在，让我们通过有趣的练习来巩固这些知识吧！")
print(
    "记住：数据类型是编程的基础，就像魔法世界的元素一样，掌握它们，你就可以创造出各种神奇的程序！"
)
print("继续前进吧，未来的Python魔法师！ 🚀")
