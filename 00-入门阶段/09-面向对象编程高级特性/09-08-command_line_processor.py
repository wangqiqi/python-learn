# -*- coding: utf-8 -*-
"""
魔法主题：魔法师的控制台——面向对象高级特性之命令行处理器

学习目标：
- 掌握命令模式设计模式的应用
- 学会使用反射机制实现命令动态加载
- 理解如何利用描述符验证命令参数
- 掌握命令行帮助和自动补全功能的实现
- 能够构建灵活、可扩展的命令行工具

学徒注意事项：
- 命令行工具设计应注重用户体验和交互友好性
- 合理设计命令结构，使其易于理解和使用
- 提供清晰的错误提示和帮助信息
"""

import time


# 魔法开场动画
def show_magic_intro():
    """展示魔法学院的开场动画"""
    print(
        """
    ✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨
    🧙‍♂️                     🧙‍♀️
    🧙‍♂️    Python魔法学院   🧙‍♀️
    🧙‍♂️                     🧙‍♀️
    🧙‍♂️  命令行魔法工具班    🧙‍♀️
    🧙‍♂️                     🧙‍♀️
    ✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨✨
    """
    )
    for i in range(3):
        time.sleep(0.5)
        print(f"\r正在打开魔法书... {'●' * (i + 1)}{'○' * (2 - i)}", end="")
    print(
        "\n\n欢迎来到Python魔法学院，今天我们将构建一个强大的魔法命令行工具！\n"
    )


# 调用魔法开场动画
show_magic_intro()

# 魔法命令行处理器实现

print("=== 魔法学院命令行处理器 ===")

import sys
import re
import readline  # 用于命令自动补全
from typing import Dict, List, Callable, Any, Optional, Type

# 一、魔法命令行基础组件


class CommandError(Exception):
    """魔法命令错误基类"""

    pass


class CommandNotFoundError(CommandError):
    """命令未找到错误"""

    pass


class CommandParameterError(CommandError):
    """命令参数错误"""

    pass


class MagicParameter:
    """魔法命令参数描述符"""

    def __init__(
        self,
        name: str,
        param_type: type = str,
        default: Any = None,
        required: bool = False,
        help_text: str = "",
    ):
        self.name = name
        self.param_type = param_type
        self.default = default
        self.required = required
        self.help_text = help_text
        self.private_name = f"_param_{name}"

    def __get__(self, instance: Any, owner: Type) -> Any:
        if instance is None:
            return self
        # 如果参数不存在且有默认值，则返回默认值
        if (
            not hasattr(instance, self.private_name)
            and self.default is not None
        ):
            setattr(instance, self.private_name, self.default)
        return getattr(instance, self.private_name, None)

    def __set__(self, instance: Any, value: Any) -> None:
        # 如果参数值为None且有默认值，则使用默认值
        if value is None and self.default is not None:
            value = self.default
        # 参数验证
        if self.required and value is None:
            raise CommandParameterError(f"参数 '{self.name}' 是必需的！")

        # 类型转换和验证
        if value is not None:
            try:
                # 尝试转换为指定类型
                if self.param_type != type(value):
                    if self.param_type == bool:
                        # 特殊处理布尔类型
                        value = str(value).lower() in (
                            "true",
                            "yes",
                            "y",
                            "1",
                            "t",
                        )
                    else:
                        value = self.param_type(value)
            except (ValueError, TypeError):
                raise CommandParameterError(
                    f"参数 '{self.name}' 必须是 {self.param_type.__name__} 类型！"
                )

        setattr(instance, self.private_name, value)


# 二、魔法命令基类


class MagicCommand:
    """魔法命令基类"""

    # 命令名称（子类必须重写）
    name: str = ""
    # 命令描述（子类必须重写）
    description: str = ""
    # 命令示例（可选）
    example: str = ""

    def __init__(self):
        # 初始化参数列表
        self.parameters = {}
        # 收集所有MagicParameter描述符
        for attr_name, attr_value in self.__class__.__dict__.items():
            if isinstance(attr_value, MagicParameter):
                self.parameters[attr_name] = attr_value

    def execute(self, **kwargs) -> Any:
        """执行命令（子类必须重写）"""
        raise NotImplementedError("子类必须实现execute方法！")

    def get_help(self) -> str:
        """获取命令帮助信息"""
        help_text = [f"✨ 命令: {self.name}", f"📚 描述: {self.description}"]

        # 添加参数帮助
        if self.parameters:
            help_text.append("\n📝 参数:")
            for param_name, param in self.parameters.items():
                required = "（必需）" if param.required else ""
                default_text = (
                    f" [默认: {param.default}]"
                    if param.default is not None
                    else ""
                )
                help_text.append(
                    f"  - {param_name}: {param.help_text}{required}\n    类型: {param.param_type.__name__}{default_text}"
                )

        # 添加示例
        if self.example:
            help_text.append(f"\n💡 示例: {self.example}")

        return "\n".join(help_text)

    def validate_parameters(self, **kwargs) -> None:
        """验证命令参数"""
        # 设置并验证所有参数
        for param_name, param_value in kwargs.items():
            if param_name in self.parameters:
                setattr(self, param_name, param_value)
            else:
                raise CommandParameterError(f"未知参数: {param_name}")

        # 检查必需参数
        for param_name, param in self.parameters.items():
            if param.required and getattr(self, param_name) is None:
                raise CommandParameterError(
                    f"必需参数 '{param_name}' 未提供！"
                )


# 三、魔法命令注册表


class CommandRegistry:
    """魔法命令注册表"""

    _instance = None  # 单例模式

    def __new__(cls):
        """实现单例模式"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.init_registry()
        return cls._instance

    def init_registry(self):
        """初始化注册表"""
        self.commands: Dict[str, Type[MagicCommand]] = {}

    def register(self, command_class: Type[MagicCommand]) -> None:
        """注册命令"""
        if not issubclass(command_class, MagicCommand):
            raise TypeError("只能注册MagicCommand的子类！")

        if not command_class.name:
            raise ValueError("命令必须有名称！")

        self.commands[command_class.name] = command_class
        print(f"🔮 命令 '{command_class.name}' 已注册到魔法命令注册表")

    def get_command(self, name: str) -> MagicCommand:
        """获取命令实例"""
        if name not in self.commands:
            raise CommandNotFoundError(f"魔法命令 '{name}' 不存在！")
        return self.commands[name]()

    def list_commands(self) -> List[str]:
        """列出所有可用命令"""
        return sorted(self.commands.keys())

    def get_command_help(self, name: str) -> str:
        """获取命令帮助信息"""
        command = self.get_command(name)
        return command.get_help()

    def execute_command(self, name: str, **kwargs) -> Any:
        """执行命令"""
        command = self.get_command(name)
        try:
            command.validate_parameters(**kwargs)
            return command.execute(**kwargs)
        except CommandParameterError as e:
            print(f"❌ 参数错误: {e}")
            print(f"💡 使用 'help {name}' 获取帮助")
            raise
        except Exception as e:
            print(f"❌ 命令执行失败: {e}")
            raise


# 四、魔法命令行解析器


class MagicCommandLineParser:
    """魔法命令行解析器"""

    def __init__(self, registry: CommandRegistry):
        self.registry = registry
        self.setup_autocomplete()

    def setup_autocomplete(self):
        """设置命令自动补全"""

        def completer(text, state):
            commands = self.registry.list_commands()
            options = [cmd for cmd in commands if cmd.startswith(text)]
            if state < len(options):
                return options[state]
            else:
                return None

        readline.set_completer(completer)
        readline.parse_and_bind("tab: complete")

    def parse_command_line(self, cmd_line: str) -> tuple:
        """解析命令行输入"""
        # 分割命令和参数
        parts = self._split_command_line(cmd_line)
        if not parts:
            return "", {}

        command_name = parts[0].lower()
        kwargs = {}

        # 解析参数
        i = 1
        while i < len(parts):
            if parts[i].startswith("--"):
                # 长参数格式: --name=value 或 --name value
                param_part = parts[i][2:]
                if "=" in param_part:
                    param_name, param_value = param_part.split("=", 1)
                    kwargs[param_name] = param_value
                else:
                    param_name = param_part
                    # 检查下一个部分是否是参数值
                    if i + 1 < len(parts) and not parts[i + 1].startswith(
                        "--"
                    ):
                        param_value = parts[i + 1]
                        i += 1
                    else:
                        param_value = "true"  # 默认为True
                    kwargs[param_name] = param_value
            elif parts[i].startswith("-"):
                # 短参数格式: -n value
                param_name = parts[i][1:]
                if i + 1 < len(parts) and not parts[i + 1].startswith("-"):
                    param_value = parts[i + 1]
                    i += 1
                else:
                    param_value = "true"  # 默认为True
                kwargs[param_name] = param_value
            else:
                # 位置参数（这里暂不处理，我们使用命名参数）
                pass
            i += 1

        return command_name, kwargs

    def _split_command_line(self, cmd_line: str) -> list:
        """智能分割命令行，保留引号内的空格"""
        # 使用正则表达式分割命令行，保留引号内的内容
        pattern = r'"([^"]*)"|\'([^\']*)\'|(\S+)'
        matches = re.findall(pattern, cmd_line)
        result = []
        for match in matches:
            # 取第一个非空的匹配组
            for group in match:
                if group:
                    result.append(group)
                    break
        return result


# 五、魔法命令行应用程序


class MagicCommandLineApp:
    """魔法命令行应用程序"""

    def __init__(self):
        self.registry = CommandRegistry()
        self.parser = MagicCommandLineParser(self.registry)
        self.running = False
        self.prompt = "🔮 魔法学院 > "

    def register_builtin_commands(self):
        """注册内置命令"""
        self.registry.register(HelpCommand)
        self.registry.register(QuitCommand)
        self.registry.register(ListCommand)
        self.registry.register(EchoCommand)
        self.registry.register(CalculateCommand)
        self.registry.register(SpellCommand)

    def start(self):
        """启动命令行应用"""
        self.register_builtin_commands()
        self.running = True

        print("🧙‍♂️ 欢迎来到Python魔法学院命令行工具！")
        print("📚 输入 'help' 查看所有可用命令")
        print("💡 输入 'exit' 或 'quit' 退出程序")
        print("✨ 输入 'list' 查看所有已注册的魔法命令\n")

        while self.running:
            try:
                cmd_line = input(self.prompt)
                if not cmd_line.strip():
                    continue

                # 处理退出命令的快捷方式
                if cmd_line.lower() in ("exit", "quit", "q"):
                    self.execute_command("quit")
                    continue

                command_name, kwargs = self.parser.parse_command_line(cmd_line)
                self.execute_command(command_name, **kwargs)

            except KeyboardInterrupt:
                print("\n🔮 魔法中断！输入 'quit' 退出程序")
            except EOFError:
                print("\n🔮 魔法结束！")
                self.running = False
            except Exception as e:
                print(f"❌ 魔法出错: {e}")

    def execute_command(self, command_name: str, **kwargs):
        """执行命令"""
        try:
            result = self.registry.execute_command(command_name, **kwargs)
            if result is not None:
                print(f"✅ 魔法结果: {result}")
        except CommandNotFoundError:
            print(f"❌ 未知的魔法命令: '{command_name}'")
            print(f"💡 输入 'help' 查看所有可用命令")
        except CommandParameterError:
            # 错误信息已经在registry.execute_command中打印
            pass
        except Exception as e:
            print(f"❌ 魔法执行失败: {e}")


# 六、内置魔法命令实现


class HelpCommand(MagicCommand):
    """帮助命令"""

    name = "help"
    description = "显示命令帮助信息"
    example = "help calculate"

    command = MagicParameter(
        name="command",
        param_type=str,
        default=None,
        required=False,
        help_text="要查看帮助的命令名称，不指定则显示所有命令",
    )

    def execute(self, **kwargs) -> None:
        registry = CommandRegistry()

        if self.command:
            # 显示特定命令的帮助
            help_text = registry.get_command_help(self.command)
            print(f"\n{help_text}\n")
        else:
            # 显示所有命令的帮助
            print("\n=== 魔法命令列表 ===")
            for cmd_name in sorted(registry.list_commands()):
                cmd_class = registry.commands[cmd_name]
                print(f"✨ {cmd_name}: {cmd_class.description}")
            print("\n💡 输入 'help 命令名' 查看特定命令的详细帮助\n")


class QuitCommand(MagicCommand):
    """退出命令"""

    name = "quit"
    description = "退出魔法命令行工具"
    example = "quit"

    def execute(self, **kwargs) -> None:
        print("✨ 感谢使用Python魔法学院命令行工具！")
        print("🧙‍♂️ 祝您在编程魔法的道路上越走越远！")
        # 向全局应用实例发送退出信号
        app = MagicCommandLineApp()
        app.running = False
        # 退出程序
        sys.exit(0)


class ListCommand(MagicCommand):
    """列出所有命令"""

    name = "list"
    description = "列出所有已注册的魔法命令"
    example = "list"

    def execute(self, **kwargs) -> None:
        registry = CommandRegistry()
        commands = registry.list_commands()

        print("\n=== 已注册的魔法命令 ===")
        for cmd_name in sorted(commands):
            cmd_class = registry.commands[cmd_name]
            print(f"🔮 {cmd_name}")
            print(f"   📚 {cmd_class.description}")
            if cmd_class.example:
                print(f"   💡 示例: {cmd_class.example}")
        print(f"\n总计: {len(commands)} 个魔法命令\n")


class EchoCommand(MagicCommand):
    """回显命令"""

    name = "echo"
    description = "回显输入的文本"
    example = "echo --text 'Hello, Magic World!'"

    text = MagicParameter(
        name="text",
        param_type=str,
        required=True,
        help_text="要回显的文本内容",
    )

    def execute(self, **kwargs) -> str:
        return f"\n🗣️ {self.text}\n"


class CalculateCommand(MagicCommand):
    """计算命令"""

    name = "calculate"
    description = "执行简单的数学计算"
    example = "calculate --a 10 --b 5 --operation add"

    a = MagicParameter(
        name="a", param_type=float, required=True, help_text="第一个操作数"
    )

    b = MagicParameter(
        name="b", param_type=float, required=True, help_text="第二个操作数"
    )

    operation = MagicParameter(
        name="operation",
        param_type=str,
        default="add",
        required=False,
        help_text="操作类型: add(加), subtract(减), multiply(乘), divide(除)",
    )

    def execute(self, **kwargs) -> float:
        operations = {
            "add": lambda x, y: x + y,
            "subtract": lambda x, y: x - y,
            "multiply": lambda x, y: x * y,
            "divide": lambda x, y: (
                x / y if y != 0 else self._handle_division_by_zero()
            ),
        }

        op = self.operation.lower()
        if op not in operations:
            available_ops = ", ".join(operations.keys())
            raise CommandParameterError(
                f"不支持的操作: {op}。可用操作: {available_ops}"
            )

        result = operations[op](self.a, self.b)
        print(
            f"🧮 {self.a} {self._get_operation_symbol(op)} {self.b} = {result}"
        )
        return result

    def _get_operation_symbol(self, op: str) -> str:
        """获取操作的符号表示"""
        symbols = {"add": "+", "subtract": "-", "multiply": "×", "divide": "÷"}
        return symbols.get(op, op)

    def _handle_division_by_zero(self) -> None:
        """处理除零错误"""
        raise CommandError("⚠️ 魔法警告: 不能除以零！这会导致宇宙魔法失衡！")


class SpellCommand(MagicCommand):
    """魔法咒语命令"""

    name = "spell"
    description = "施展各种魔法咒语"
    example = "spell --name 'lumos'"

    name = MagicParameter(
        name="name", param_type=str, required=True, help_text="魔法咒语名称"
    )

    power = MagicParameter(
        name="power",
        param_type=int,
        default=1,
        required=False,
        help_text="魔法力量等级 (1-10)",
    )

    def execute(self, **kwargs) -> str:
        # 魔法咒语字典
        spells = {
            "lumos": {"effect": "🌟 点亮魔杖尖端！", "description": "照明咒"},
            "nox": {"effect": "🌑 熄灭魔杖光芒！", "description": "熄灯咒"},
            "wingardium": {
                "effect": "📦 物体漂浮起来！",
                "description": "悬浮咒",
            },
            "expelliarmus": {
                "effect": "🗡️ 缴械对手的武器！",
                "description": "缴械咒",
            },
            "avada": {
                "effect": "☠️ 发射索命咒！（危险魔法！）",
                "description": "索命咒",
            },
            "accio": {
                "effect": "👐 召唤物体飞向自己！",
                "description": "飞来咒",
            },
            "expecto": {
                "effect": "🐾 召唤守护神！",
                "description": "守护神咒",
            },
            "reparo": {
                "effect": "🔧 修复破损的物体！",
                "description": "修复咒",
            },
        }

        # 标准化咒语名称
        spell_name = self.name.lower().strip()

        # 检查是否包含常见咒语前缀或后缀
        if "wingardium" in spell_name:
            spell_name = "wingardium"
        elif "avada" in spell_name:
            spell_name = "avada"
        elif "expecto" in spell_name:
            spell_name = "expecto"

        if spell_name not in spells:
            available_spells = ", ".join(spells.keys())
            raise CommandError(
                f"未知的魔法咒语: '{self.name}'。可用咒语: {available_spells}"
            )

        # 检查魔法力量等级
        if self.power < 1 or self.power > 10:
            raise CommandParameterError("魔法力量等级必须在1-10之间！")

        # 施展魔法
        spell = spells[spell_name]
        power_effect = (
            "" if self.power == 1 else f"（力量等级: {self.power}/10）"
        )
        result = f"\n🧙‍♂️ 正在施展 {spell['description']}...\n{spell['effect']} {power_effect}\n"

        # 添加额外的力量效果
        if self.power >= 8:
            result += "✨ 咒语效果得到了极大增强！\n"
        elif self.power >= 5:
            result += "⚡ 咒语效果得到了增强！\n"

        return result


# 七、自定义魔法命令示例


class GreetCommand(MagicCommand):
    """自定义问候命令"""

    name = "greet"
    description = "向指定的人发送问候"
    example = "greet --name '魔法师' --language 'english'"

    name = MagicParameter(
        name="name",
        param_type=str,
        required=True,
        help_text="要问候的人的名字",
    )

    language = MagicParameter(
        name="language",
        param_type=str,
        default="chinese",
        required=False,
        help_text="问候语言: chinese, english, japanese, french",
    )

    def execute(self, **kwargs) -> str:
        greetings = {
            "chinese": f"你好，{self.name}！欢迎来到Python魔法学院！",
            "english": f"Hello, {self.name}! Welcome to Python Magic Academy!",
            "japanese": f"こんにちは、{self.name}さん！Python魔法学院へようこそ！",
            "french": f"Bonjour, {self.name} ! Bienvenue à l'Académie de Magie Python !",
        }

        lang = self.language.lower()
        if lang not in greetings:
            available_langs = ", ".join(greetings.keys())
            raise CommandParameterError(
                f"不支持的语言: {lang}。可用语言: {available_langs}"
            )

        return f"\n👋 {greetings[lang]}\n"


# 八、扩展魔法命令行应用程序


class ExtendedMagicCommandLineApp(MagicCommandLineApp):
    """扩展版魔法命令行应用程序"""

    def register_builtin_commands(self):
        """注册内置命令（包括扩展命令）"""
        super().register_builtin_commands()
        # 注册自定义命令
        self.registry.register(GreetCommand)


# 九、演示程序


def main():
    """魔法命令行处理器演示"""
    print("\n=== 魔法命令行处理器演示 ===")
    print("📚 这个演示展示了如何使用面向对象高级特性构建灵活的命令行工具\n")

    # 创建命令行应用实例
    app = ExtendedMagicCommandLineApp()

    # 演示命令注册
    print("✅ 演示1: 命令注册")
    print(f"   已注册 {len(app.registry.list_commands())} 个命令\n")

    # 演示命令解析
    print("✅ 演示2: 命令解析")
    test_commands = [
        "help calculate",
        "calculate --a 10 --b 5 --operation add",
        "spell --name lumos --power 5",
    ]

    for cmd in test_commands:
        command_name, kwargs = app.parser.parse_command_line(cmd)
        print(f"   输入: '{cmd}'")
        print(f"   解析结果: 命令='{command_name}', 参数={kwargs}")

    print("\n✅ 演示3: 命令执行")
    print("   执行 'calculate --a 20 --b 4 --operation divide'")
    try:
        result = app.registry.execute_command(
            "calculate", a=20, b=4, operation="divide"
        )
        print(f"   执行结果: {result}")
    except Exception as e:
        print(f"   执行失败: {e}")

    print("\n✅ 演示4: 错误处理")
    print("   尝试执行 'calculate --a 10 --operation add' (缺少参数b)")
    try:
        app.registry.execute_command("calculate", a=10, operation="add")
    except Exception as e:
        print(f"   捕获到预期的错误: {e}")

    print("\n✅ 演示5: 魔法咒语命令")
    print("   执行 'spell --name wingardium --power 8'")
    try:
        result = app.registry.execute_command(
            "spell", name="wingardium", power=8
        )
        print(result)
    except Exception as e:
        print(f"   执行失败: {e}")

    print("\n✅ 演示6: 自定义命令")
    print("   执行 'greet --name 哈利波特 --language english'")
    try:
        result = app.registry.execute_command(
            "greet", name="哈利波特", language="english"
        )
        print(result)
    except Exception as e:
        print(f"   执行失败: {e}")

    print("\n🧙‍♂️ 魔法命令行处理器演示完成！")
    print("\n💡 提示: 运行此脚本并输入 'start' 启动交互式命令行界面！\n")

    # 检查是否有参数传入 'start'
    if len(sys.argv) > 1 and sys.argv[1] == "start":
        print("🚀 启动交互式命令行界面...\n")
        app.start()


# 运行演示
if __name__ == "__main__":
    main()

# 魔法练习挑战
print("\n🎯 魔法练习挑战：")
print(
    "1. 为命令行处理器添加配置文件支持，允许用户通过配置文件自定义命令和参数"
)
print("2. 实现命令历史记录功能，允许用户使用上下箭头查看和重复之前的命令")
print("3. 添加彩色输出支持，使命令行界面更加美观")
print("4. 实现命令分组功能，将相关的命令组织到不同的组中")
print("5. 开发一个更复杂的实际应用，如文件管理工具、系统监控工具等")
