# -*- coding: utf-8 -*-
"""
魔法主题：魔镜魔镜告诉我——Python反射机制魔法详解

学习目标：
- 掌握Python反射的四大基础咒语：hasattr、getattr、setattr和delattr
- 学会在运行时动态检查对象的类型、属性和方法
- 理解如何动态调用对象的方法
- 掌握魔法代理模式的实现方法
- 了解反射在命令行工具中的应用

学徒注意事项：
- 反射是高级魔法，需谨慎使用，避免破坏封装性
- 合理使用反射可以极大增强程序的灵活性和可扩展性
- 配合异常处理机制使用反射，以应对可能出现的属性或方法不存在的情况
"""

import time

# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print("""
    ✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨
    🧙‍♂️                     🧙‍♀️
    🧙‍♂️    Python魔法学院   🧙‍♀️
    🧙‍♂️                     🧙‍♀️
    🧙‍♂️  反射机制高级魔法班  🧙‍♀️
    🧙‍♂️                     🧙‍♀️
    ✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨
    """)
    for i in range(3):
        time.sleep(0.5)
        print(f"\r正在打开魔法书... {'●' * (i + 1)}{'○' * (2 - i)}", end="")
    print("\n\n欢迎来到Python魔法学院，今天我们将探索强大的反射机制魔法！\n")

# 调用魔法开场动画
show_magic_intro()

# 一、基础反射魔法：hasattr、getattr、setattr、delattr

print("=== 基础反射魔法示例 ===")

class MagicWand:
    """魔法杖类，展示基础反射魔法"""
    def __init__(self, name, material, power_level=10):
        self.name = name
        self.material = material
        self.power_level = power_level
        self.spells = []
        
    def cast_spell(self, spell_name):
        """施放指定咒语"""
        if spell_name in self.spells:
            return f"✨ {self.name} 施放了 {spell_name}！"
        else:
            return f"❌ {spell_name} 不在魔法杖的咒语列表中！"
            
    def add_spell(self, spell_name):
        """添加咒语到魔法杖"""
        if spell_name not in self.spells:
            self.spells.append(spell_name)
            return f"✅ 咒语 {spell_name} 已添加到 {self.name}！"
        return f"⚠️ 咒语 {spell_name} 已经存在于 {self.name} 中！"
        
    def increase_power(self, amount):
        """增加魔法杖的力量等级"""
        self.power_level += amount
        return f"💪 {self.name} 的力量等级已提升至 {self.power_level}！"

# 创建魔法杖实例
wand = MagicWand("格兰芬多的宝剑", "凤凰尾羽", 20)

# 测试基础反射函数
print("\n测试基础反射函数：")

# hasattr - 检查对象是否有指定属性
print(f"魔法杖有name属性: {hasattr(wand, 'name')}")
print(f"魔法杖有owner属性: {hasattr(wand, 'owner')}")
print(f"魔法杖有cast_spell方法: {hasattr(wand, 'cast_spell')}")
print(f"魔法杖有fly方法: {hasattr(wand, 'fly')}")

# getattr - 获取对象的属性或方法
print(f"\n魔法杖名称: {getattr(wand, 'name')}")
print(f"魔法杖材料: {getattr(wand, 'material')}")

# 尝试获取不存在的属性，提供默认值
owner = getattr(wand, 'owner', '未设置')
print(f"魔法杖主人: {owner}")

# 获取并调用方法
spell_method = getattr(wand, 'add_spell')
result = spell_method('火球术')
print(result)

# setattr - 设置对象的属性
setattr(wand, 'owner', '哈利·波特')
setattr(wand, 'color', '金色')
print(f"\n设置后的魔法杖主人: {wand.owner}")
print(f"设置后的魔法杖颜色: {wand.color}")

# 使用setattr添加新方法
print("\n使用setattr添加新方法：")

def make_shine(self):
    return f"✨ {self.name} 发出耀眼的光芒！"

setattr(MagicWand, 'shine', make_shine)
print(wand.shine())

# delattr - 删除对象的属性
print("\n使用delattr删除属性：")
print(f"删除前，魔法杖有color属性: {hasattr(wand, 'color')}")
delattr(wand, 'color')
print(f"删除后，魔法杖有color属性: {hasattr(wand, 'color')}")

# 二、动态检查对象：检查类型、属性、方法

print("\n=== 动态检查对象示例 ===")

class MagicCreature:
    """魔法生物基类"""
    def __init__(self, name, species, magical_ability):
        self.name = name
        self.species = species
        self.magical_ability = magical_ability
        self.is_alive = True
        
    def speak(self):
        return f"{self.name} 发出神秘的声音！"

class Dragon(MagicCreature):
    """龙类魔法生物"""
    def __init__(self, name, color, fire_power=100):
        super().__init__(name, "龙", "喷火")
        self.color = color
        self.fire_power = fire_power
        
    def breathe_fire(self, target):
        return f"🐉 {self.name} 向 {target} 喷出火焰，造成 {self.fire_power} 点伤害！"
        
    def fly(self):
        return f"🐉 {self.name} 腾空而起，飞向远方！"

class Phoenix(MagicCreature):
    """凤凰类魔法生物"""
    def __init__(self, name):
        super().__init__(name, "凤凰", "重生")
        self.age = 0
        
    def rebirth(self):
        self.age = 0
        self.is_alive = True
        return f"🔥 {self.name} 浴火重生！"
        
    def heal(self, target):
        return f"✨ {self.name} 治愈了 {target} 的伤口！"

# 创建魔法生物实例
dragon = Dragon("史矛革", "金色", 150)
phoenix = Phoenix("福克斯")

# 检查对象类型
print("\n检查对象类型：")
print(f"dragon是Dragon类型: {isinstance(dragon, Dragon)}")
print(f"dragon是MagicCreature类型: {isinstance(dragon, MagicCreature)}")
print(f"phoenix是Phoenix类型: {isinstance(phoenix, Phoenix)}")
print(f"phoenix是MagicCreature类型: {isinstance(phoenix, MagicCreature)}")
print(f"Dragon是MagicCreature的子类: {issubclass(Dragon, MagicCreature)}")

# 检查对象的所有属性和方法
print("\n列出dragon对象的所有属性和方法：")
for attr_name in dir(dragon):
    # 过滤掉私有属性和方法
    if not attr_name.startswith('__'):
        attr_value = getattr(dragon, attr_name)
        # 判断是属性还是方法
        if callable(attr_value):
            print(f"  方法: {attr_name}")
        else:
            print(f"  属性: {attr_name} = {attr_value}")

# 获取对象的类信息
print("\n获取对象的类信息：")
dragon_class = dragon.__class__
print(f"dragon的类名: {dragon_class.__name__}")
print(f"dragon的类的模块: {dragon_class.__module__}")
print(f"dragon的类的基类: {[base.__name__ for base in dragon_class.__bases__]}")

# 三、动态调用方法：运行时确定要调用的方法

print("\n=== 动态调用方法示例 ===")

class MagicMenu:
    """魔法菜单系统"""
    def __init__(self):
        self.items = {}
        self.selected_item = None
        
    def add_item(self, name, price, description):
        """添加魔法物品到菜单"""
        self.items[name] = {"price": price, "description": description}
        return f"✅ 魔法物品 '{name}' 已添加到菜单！"
        
    def select_item(self, name):
        """选择魔法物品"""
        if name in self.items:
            self.selected_item = name
            item = self.items[name]
            return f"✨ 已选择 '{name}' - {item['description']} (价格: {item['price']} 金币)"
        return f"❌ 找不到魔法物品 '{name}'！"
        
    def show_menu(self):
        """显示所有魔法物品"""
        result = "\n📜 魔法物品菜单:\n"
        for name, details in self.items.items():
            result += f"  - {name}: {details['description']} (价格: {details['price']} 金币)\n"
        return result
        
    def process_command(self, command):
        """处理用户命令"""
        # 分割命令，第一个词作为方法名，其余作为参数
        parts = command.strip().split()
        if not parts:
            return "❓ 请输入命令！"
            
        method_name = parts[0]
        args = parts[1:]
        
        # 动态检查并调用方法
        if hasattr(self, method_name):
            method = getattr(self, method_name)
            if callable(method):
                try:
                    # 根据参数数量动态调整调用方式
                    if len(args) == 0:
                        return method()
                    elif len(args) == 1:
                        return method(args[0])
                    elif len(args) == 2:
                        # 尝试将第二个参数转换为数字（价格）
                        try:
                            price = float(args[1])
                            return method(args[0], price, " ".join(args[2:]))
                        except ValueError:
                            return method(args[0], " ".join(args[1:]))
                    else:
                        return "❌ 参数数量不正确！"
                except Exception as e:
                    return f"❌ 执行命令时出错: {str(e)}"
            else:
                return f"❌ '{method_name}' 不是一个可调用的方法！"
        else:
            return f"❌ 未知命令: '{method_name}'！"

# 测试动态调用方法
print("\n测试动态调用方法：")
menu = MagicMenu()

# 通过字符串动态调用方法
commands = [
    "show_menu",
    "add_item 魔法药水 10 恢复20点生命值",
    "add_item 魔法卷轴 25 随机释放一个高级法术",
    "show_menu",
    "select_item 魔法药水",
    "unknown_command"
]

for cmd in commands:
    print(f"\n> {cmd}")
    result = menu.process_command(cmd)
    print(result)

# 四、魔法代理模式：使用反射实现代理

print("\n=== 魔法代理模式示例 ===")

class MagicProxy:
    """魔法代理类"""
    def __init__(self, target):
        self._target = target
        self._access_log = []
        
    def __getattr__(self, name):
        """获取目标对象的属性或方法"""
        # 记录访问日志
        log_entry = f"访问属性/方法: {name}"
        self._access_log.append(log_entry)
        print(f"🔍 {log_entry}")
        
        # 获取目标对象的属性或方法
        attr = getattr(self._target, name)
        
        # 如果是方法，返回一个包装函数
        if callable(attr):
            def wrapper(*args, **kwargs):
                # 记录方法调用日志
                call_log = f"调用方法: {name}, 参数: {args}, {kwargs}"
                self._access_log.append(call_log)
                print(f"📞 {call_log}")
                
                # 调用目标方法
                try:
                    result = attr(*args, **kwargs)
                    print(f"✅ 方法 {name} 调用成功！")
                    return result
                except Exception as e:
                    error_log = f"方法 {name} 调用失败: {str(e)}"
                    self._access_log.append(error_log)
                    print(f"❌ {error_log}")
                    return f"❌ 代理执行出错: {str(e)}"
            return wrapper
        
        return attr
        
    def __setattr__(self, name, value):
        """设置目标对象的属性"""
        # 特殊处理内部属性
        if name in ['_target', '_access_log']:
            super().__setattr__(name, value)
        else:
            # 记录设置日志
            log_entry = f"设置属性: {name} = {value}"
            self._access_log.append(log_entry)
            print(f"🔧 {log_entry}")
            
            # 设置目标对象的属性
            setattr(self._target, name, value)
            
    def __delattr__(self, name):
        """删除目标对象的属性"""
        # 特殊处理内部属性
        if name in ['_target', '_access_log']:
            super().__delattr__(name)
        else:
            # 记录删除日志
            log_entry = f"删除属性: {name}"
            self._access_log.append(log_entry)
            print(f"🗑️ {log_entry}")
            
            # 删除目标对象的属性
            if hasattr(self._target, name):
                delattr(self._target, name)
            else:
                print(f"❌ 目标对象没有属性 {name}！")
                
    def get_access_log(self):
        """获取访问日志"""
        return self._access_log

# 创建一个需要被代理的类
class MagicStore:
    """魔法商店类"""
    def __init__(self, name):
        self.name = name
        self.inventory = {}
        self.gold = 1000
        
    def add_item(self, item_name, price, quantity):
        """添加商品到商店"""
        if item_name in self.inventory:
            self.inventory[item_name]['quantity'] += quantity
        else:
            self.inventory[item_name] = {'price': price, 'quantity': quantity}
        return f"✅ 已添加 {quantity} 个 {item_name} 到 {self.name}！"
        
    def sell_item(self, item_name, quantity):
        """出售商品"""
        if item_name not in self.inventory or self.inventory[item_name]['quantity'] < quantity:
            return f"❌ 库存不足，无法出售 {quantity} 个 {item_name}！"
            
        self.inventory[item_name]['quantity'] -= quantity
        price = self.inventory[item_name]['price']
        total_gold = price * quantity
        self.gold += total_gold
        
        return f"💸 已售出 {quantity} 个 {item_name}，收入 {total_gold} 金币！"
        
    def show_inventory(self):
        """显示库存"""
        result = f"\n🏪 {self.name} 的库存:\n"
        for item_name, details in self.inventory.items():
            result += f"  - {item_name}: {details['quantity']} 个，每个 {details['price']} 金币\n"
        result += f"  💰 金币: {self.gold}\n"
        return result

# 创建原始对象和代理对象
store = MagicStore("对角巷魔法商店")
proxy_store = MagicProxy(store)

# 测试代理模式
print("\n测试魔法代理模式：")

# 通过代理访问属性
print(f"商店名称: {proxy_store.name}")

# 通过代理调用方法
print(proxy_store.add_item("魔法书", 50, 10))
print(proxy_store.add_item("魔杖", 100, 5))
print(proxy_store.show_inventory())
print(proxy_store.sell_item("魔法书", 3))
print(proxy_store.show_inventory())

# 通过代理修改属性
proxy_store.gold = 2000
print(f"修改后的金币: {proxy_store.gold}")

# 测试异常处理
print(proxy_store.sell_item("飞天扫帚", 1))  # 库存中没有这个物品

# 查看访问日志
print("\n查看代理访问日志：")
for log in proxy_store.get_access_log():
    print(f"  {log}")

# 五、运行时检查与动态加载

print("\n=== 运行时检查与动态加载示例 ===")

# 使用__import__动态导入模块
print("\n使用__import__动态导入模块：")

def dynamic_import(module_name):
    """动态导入模块"""
    try:
        module = __import__(module_name)
        print(f"✅ 成功导入模块: {module_name}")
        # 列出模块中的公共函数和类
        public_items = {name: item for name, item in module.__dict__.items() 
                       if not name.startswith('_') and (callable(item) or isinstance(item, type))}
        print(f"   模块中的公共函数和类: {', '.join(public_items.keys())}")
        return module
    except ImportError:
        print(f"❌ 无法导入模块: {module_name}")
        return None

# 动态导入math模块
builtin_module = dynamic_import("math")
if builtin_module:
    # 动态使用模块中的函数
    sqrt_func = getattr(builtin_module, "sqrt")
    print(f"   计算sqrt(16) = {sqrt_func(16)}")

# 尝试导入不存在的模块
dynamic_import("non_existent_module")

# 运行时检查可调用对象的参数
print("\n运行时检查函数参数：")

import inspect

def check_function_args(func):
    """检查函数的参数信息"""
    try:
        # 获取函数签名
        signature = inspect.signature(func)
        print(f"函数名: {func.__name__}")
        print(f"文档字符串: {func.__doc__ if func.__doc__ else '无'}")
        print(f"参数列表:")
        
        # 遍历参数
        for param_name, param in signature.parameters.items():
            # 获取参数类型
            param_kind = str(param.kind).split('.')[-1]
            # 获取默认值
            default_value = param.default if param.default != inspect.Parameter.empty else "无默认值"
            
            print(f"  - {param_name}: 类型={param_kind}, 默认值={default_value}")
            
        # 获取返回值注解
        return_annotation = signature.return_annotation
        if return_annotation != inspect.Parameter.empty:
            print(f"返回值类型注解: {return_annotation}")
        else:
            print("返回值类型注解: 无")
            
    except Exception as e:
        print(f"检查函数参数时出错: {str(e)}")

# 检查之前定义的函数
check_function_args(wand.cast_spell)

# 六、反射在命令行工具中的应用

print("\n=== 反射在命令行工具中的应用示例 ===")

class MagicCommandLine:
    """基于反射的魔法命令行工具"""
    def __init__(self):
        self.commands = {}
        self.register_commands()
        
    def register_commands(self):
        """注册所有以cmd_开头的方法作为命令"""
        # 遍历所有属性，找到以cmd_开头的方法
        for attr_name in dir(self):
            if attr_name.startswith('cmd_') and callable(getattr(self, attr_name)):
                # 去除cmd_前缀，得到命令名
                command_name = attr_name[4:]
                # 获取方法对象
                command_func = getattr(self, attr_name)
                # 获取文档字符串作为帮助信息
                help_text = command_func.__doc__.strip() if command_func.__doc__ else "无帮助信息"
                # 注册命令
                self.commands[command_name] = {
                    'function': command_func,
                    'help': help_text
                }
        
    def cmd_help(self):
        """显示帮助信息"""
        result = "\n📚 魔法命令行帮助:\n"
        for cmd_name, cmd_info in self.commands.items():
            result += f"  {cmd_name}: {cmd_info['help']}\n"
        return result
        
    def cmd_greet(self, name="魔法师"):
        """向指定的人打招呼 [用法: greet 名称]"""
        return f"👋 你好，{name}！欢迎使用魔法命令行工具！"
        
    def cmd_calculate(self, operation, *args):
        """执行简单的计算 [用法: calculate 操作数 参数1 参数2 ...]"""
        try:
            # 将参数转换为数字
            numbers = [float(arg) for arg in args]
            
            if operation == "add":
                return f"🧮 加法结果: {sum(numbers)}"
            elif operation == "subtract" and numbers:
                result = numbers[0]
                for num in numbers[1:]:
                    result -= num
                return f"🧮 减法结果: {result}"
            elif operation == "multiply" and numbers:
                result = 1
                for num in numbers:
                    result *= num
                return f"🧮 乘法结果: {result}"
            elif operation == "divide" and numbers:
                if len(numbers) < 2:
                    return "❌ 除法至少需要两个参数！"
                result = numbers[0]
                for num in numbers[1:]:
                    if num == 0:
                        return "❌ 除数不能为零！"
                    result /= num
                return f"🧮 除法结果: {result}"
            else:
                return f"❌ 不支持的操作: {operation}"
        except ValueError:
            return "❌ 参数必须是数字！"
            
    def cmd_spell(self, spell_name):
        """释放指定的魔法 [用法: spell 魔法名称]"""
        spells = {
            "fireball": "🔥 你释放了一个火球术！",
            "icebolt": "❄️ 你释放了一个冰箭术！",
            "lightning": "⚡ 你释放了一个闪电术！",
            "heal": "✨ 你释放了一个治疗术！"
        }
        return spells.get(spell_name.lower(), f"❌ 未知的魔法: {spell_name}！")
        
    def run(self):
        """运行命令行工具"""
        print("✨ 欢迎使用魔法命令行工具！输入 'help' 获取帮助。")
        
        # 模拟命令行输入
        test_commands = [
            "help",
            "greet 哈利",
            "calculate add 10 20 30",
            "calculate multiply 2 3 4",
            "spell fireball",
            "unknown_command"
        ]
        
        for cmd_line in test_commands:
            print(f"\n> {cmd_line}")
            self.execute_command(cmd_line)
            
    def execute_command(self, cmd_line):
        """执行命令"""
        parts = cmd_line.strip().split()
        if not parts:
            return
            
        cmd_name = parts[0]
        args = parts[1:]
        
        if cmd_name in self.commands:
            cmd_func = self.commands[cmd_name]['function']
            try:
                # 使用反射动态调用命令函数
                result = cmd_func(*args)
                print(result)
            except Exception as e:
                print(f"❌ 执行命令时出错: {str(e)}")
        else:
            print(f"❌ 未知命令: {cmd_name}！输入 'help' 获取帮助。")

# 测试命令行工具
print("\n测试基于反射的魔法命令行工具：")
magic_cli = MagicCommandLine()
magic_cli.run()

# 七、反射的实际应用场景

print("\n🧙‍♂️ 魔法课堂总结：")
print("1. 🔍 基础反射函数：")
print("   - hasattr(obj, name): 检查对象是否有指定属性")
print("   - getattr(obj, name, default): 获取对象的属性或方法")
print("   - setattr(obj, name, value): 设置对象的属性")
print("   - delattr(obj, name): 删除对象的属性")
print("2. 🧪 动态检查对象：")
print("   - isinstance(obj, class): 检查对象是否是指定类的实例")
print("   - issubclass(cls, class): 检查类是否是另一个类的子类")
print("   - dir(obj): 列出对象的所有属性和方法")
print("3. 🎮 动态调用方法：通过字符串名称调用对象的方法")
print("4. 🔄 代理模式：使用反射实现代理，拦截和处理对目标对象的访问")
print("5. 📦 运行时导入：使用__import__动态导入模块")
print("6. 🛠️ 命令行工具：基于反射的命令注册和执行系统")
print("7. 💡 实际应用场景：")
print("   - 插件系统：动态加载和管理插件")
print("   - 配置系统：根据配置动态创建对象和设置属性")
print("   - 序列化和反序列化：对象与数据格式之间的转换")
print("   - 测试框架：自动发现和执行测试用例")
print("   - GUI系统：事件处理和回调机制")
print("8. ⚠️ 反射的注意事项：")
print("   - 性能考虑：反射操作比直接访问稍慢")
print("   - 安全性：避免反射执行不可信的代码")
print("   - 代码可读性：过度使用反射可能使代码难以理解和维护")
print("   - 类型安全：反射可能绕过静态类型检查")

# 魔法练习挑战
print("\n🎯 魔法练习挑战：")
print("1. 创建一个基于反射的简单ORM框架，支持保存和查询对象")
print("2. 实现一个插件系统，可以动态加载和卸载插件模块")
print("3. 设计一个配置系统，能够从JSON文件加载配置并动态设置对象属性")
print("4. 使用反射实现一个简单的事件分发系统")
print("5. 创建一个通用的命令行解析器，支持子命令和参数验证")