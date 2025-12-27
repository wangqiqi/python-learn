#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
03-05 动态导入
Python魔法学院 - 模块和包管理示例代码
"""

# ========== 动态导入 ==========
print("\n" + "=" * 50 + " 动态导入 " + "=" * 50)

import importlib
import os
import sys
from typing import Dict, Any, Optional

# 1. 动态导入的基本概念
print("1. 动态导入的基本概念:")

print(
    """
动态导入是指在程序运行时，根据需要动态地导入模块，而不是在文件开头静态导入。

适用场景：
- 插件系统：根据配置动态加载插件
- 条件导入：根据运行环境选择不同的实现
- 延迟加载：只有在需要时才导入大型模块
- 测试框架：根据测试条件动态导入测试模块
- 配置驱动：根据配置文件动态导入功能模块
"""
)

# 2. 使用importlib进行动态导入
print("\n2. 使用importlib进行动态导入:")

# 基础动态导入
print("基础动态导入示例:")
try:
    # 动态导入math模块
    math_module = importlib.import_module("math")
    print(f"动态导入math模块成功: {math_module}")
    print(f"math.pi = {math_module.pi}")
    print(f"math.sqrt(16) = {math_module.sqrt(16)}")
except ImportError as e:
    print(f"导入失败: {e}")

# 动态导入子模块
print("\n动态导入子模块:")
try:
    # 导入os.path子模块
    os_path_module = importlib.import_module("os.path")
    print(f"动态导入os.path成功: {os_path_module}")
    print(
        f"os.path.join示例: {os_path_module.join('home', 'user', 'file.txt')}"
    )
except ImportError as e:
    print(f"导入失败: {e}")

# 3. 条件动态导入
print("\n3. 条件动态导入:")


def import_accelerator():
    """根据可用性条件导入加速器模块"""
    accelerators = [
        ("numpy", "NumPy加速器"),
        ("scipy", "SciPy科学计算"),
        ("pandas", "Pandas数据处理"),
        ("matplotlib", "Matplotlib绘图"),
    ]

    available_modules = {}

    for module_name, description in accelerators:
        try:
            module = importlib.import_module(module_name)
            available_modules[module_name] = {
                "module": module,
                "description": description,
                "available": True,
            }
            print(f"✓ {description}已可用")
        except ImportError:
            available_modules[module_name] = {
                "module": None,
                "description": description,
                "available": False,
            }
            print(f"✗ {description}不可用")

    return available_modules


# 演示条件导入
print("检查可用加速器模块:")
accelerators = import_accelerator()

# 4. 插件系统示例
print("\n4. 插件系统示例:")


class PluginManager:
    """插件管理器"""

    def __init__(self, plugin_directory="plugins"):
        self.plugin_directory = plugin_directory
        self.plugins: Dict[str, Any] = {}
        self._ensure_plugin_directory()

    def _ensure_plugin_directory(self):
        """确保插件目录存在"""
        if not os.path.exists(self.plugin_directory):
            os.makedirs(self.plugin_directory)
            print(f"创建插件目录: {self.plugin_directory}")

            # 创建示例插件
            self._create_sample_plugins()

    def _create_sample_plugins(self):
        """创建示例插件文件"""
        plugins = {
            "text_processor.py": '''
def process(data):
    """文本处理插件"""
    return f"文本处理: {data.upper()}"

def get_info():
    return {"name": "文本处理器", "version": "1.0", "type": "processor"}
''',
            "data_analyzer.py": '''
def process(data):
    """数据分析插件"""
    if isinstance(data, (list, tuple)):
        return f"数据分析: 长度={len(data)}, 平均值={sum(data)/len(data) if data else 0}"
    return f"数据分析: {data}"

def get_info():
    return {"name": "数据分析器", "version": "1.0", "type": "analyzer"}
''',
            "image_processor.py": '''
def process(data):
    """图像处理插件（模拟）"""
    return f"图像处理: 模拟处理 {data}"

def get_info():
    return {"name": "图像处理器", "version": "1.0", "type": "processor"}
''',
        }

        for filename, content in plugins.items():
            filepath = os.path.join(self.plugin_directory, filename)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"创建示例插件: {filename}")

    def discover_plugins(self):
        """发现可用的插件"""
        if not os.path.exists(self.plugin_directory):
            print(f"插件目录不存在: {self.plugin_directory}")
            return []

        plugins = []
        for filename in os.listdir(self.plugin_directory):
            if filename.endswith(".py") and not filename.startswith("__"):
                plugin_name = filename[:-3]  # 移除.py扩展名
                plugins.append(plugin_name)

        return plugins

    def load_plugin(self, plugin_name: str):
        """动态加载插件"""
        try:
            # 构建完整的模块名
            module_name = f"{self.plugin_directory}.{plugin_name}"

            # 动态导入
            plugin_module = importlib.import_module(module_name)

            # 验证插件接口
            if hasattr(plugin_module, "process") and hasattr(
                plugin_module, "get_info"
            ):
                self.plugins[plugin_name] = plugin_module
                info = plugin_module.get_info()
                print(
                    f"✓ 插件 '{plugin_name}' 加载成功: {info['name']} v{info['version']}"
                )
                return plugin_module
            else:
                print(f"✗ 插件 '{plugin_name}' 缺少必要接口")
                return None

        except ImportError as e:
            print(f"✗ 无法加载插件 '{plugin_name}': {e}")
            return None
        except Exception as e:
            print(f"✗ 插件 '{plugin_name}' 加载时出错: {e}")
            return None

    def load_all_plugins(self):
        """加载所有可用插件"""
        plugin_names = self.discover_plugins()
        print(f"发现 {len(plugin_names)} 个插件")

        for plugin_name in plugin_names:
            self.load_plugin(plugin_name)

    def execute_plugin(self, plugin_name: str, data: Any) -> Any:
        """执行指定插件"""
        if plugin_name not in self.plugins:
            raise ValueError(f"插件 '{plugin_name}' 未加载")

        plugin = self.plugins[plugin_name]
        return plugin.process(data)

    def get_plugin_info(self, plugin_name: str) -> Optional[Dict]:
        """获取插件信息"""
        if plugin_name not in self.plugins:
            return None

        plugin = self.plugins[plugin_name]
        return plugin.get_info()


# 演示插件系统
print("插件系统演示:")
pm = PluginManager()

print("\n加载所有插件:")
pm.load_all_plugins()

print(f"\n已加载插件: {list(pm.plugins.keys())}")

# 测试插件执行
test_data = {
    "text_processor": "hello world",
    "data_analyzer": [1, 2, 3, 4, 5],
    "image_processor": "fake_image_data",
}

print("\n执行插件测试:")
for plugin_name, data in test_data.items():
    try:
        result = pm.execute_plugin(plugin_name, data)
        print(f"{plugin_name}: {result}")
    except ValueError as e:
        print(f"{plugin_name}: {e}")

# 5. 延迟导入（Lazy Import）
print("\n5. 延迟导入示例:")


class LazyImporter:
    """延迟导入器"""

    def __init__(self):
        self._modules = {}

    def __getitem__(self, module_name):
        """延迟导入模块"""
        if module_name not in self._modules:
            try:
                self._modules[module_name] = importlib.import_module(
                    module_name
                )
                print(f"延迟导入: {module_name}")
            except ImportError as e:
                raise ImportError(f"无法导入模块 '{module_name}': {e}")

        return self._modules[module_name]


# 使用延迟导入器
lazy_importer = LazyImporter()

print("延迟导入演示:")
print("第一次访问json模块:")
json_module = lazy_importer["json"]
print(f"json.dumps示例: {json_module.dumps({'key': 'value'})}")

print("再次访问json模块（使用缓存）:")
json_module2 = lazy_importer["json"]
print(f"相同对象: {json_module is json_module2}")

# 6. 动态导入的错误处理
print("\n6. 动态导入的错误处理:")


def safe_import(module_name: str, default=None):
    """安全地动态导入模块"""
    try:
        return importlib.import_module(module_name)
    except ImportError as e:
        print(f"警告: 无法导入 '{module_name}': {e}")
        return default
    except Exception as e:
        print(f"错误: 导入 '{module_name}' 时发生意外错误: {e}")
        return default


# 测试安全导入
print("安全导入测试:")
modules_to_test = [
    "json",
    "xml.etree.ElementTree",
    "nonexistent_module",
    "another_fake_module",
]

for module_name in modules_to_test:
    module = safe_import(module_name)
    status = "成功" if module else "失败"
    print(f"  {module_name}: {status}")

# 7. 重新加载模块
print("\n7. 重新加载模块:")

print("模块重新加载在开发调试时很有用")
print("注意：重新加载可能不会更新所有引用")

# 示例：修改并重新加载一个简单的模块
reload_test_code = """
def get_message():
    return "原始消息"

def get_version():
    return "1.0"
"""

# 创建测试模块
test_module_path = "/tmp/reload_test.py"
with open(test_module_path, "w") as f:
    f.write(reload_test_code)

# 添加到路径
if "/tmp" not in sys.path:
    sys.path.insert(0, "/tmp")

try:
    # 首次导入
    import reload_test

    print(f"首次导入: {reload_test.get_message()}")

    # 修改模块内容
    modified_code = reload_test_code.replace(
        "原始消息", "修改后的消息"
    ).replace("1.0", "2.0")
    with open(test_module_path, "w") as f:
        f.write(modified_code)

    # 重新加载
    importlib.reload(reload_test)
    print(f"重新加载后: {reload_test.get_message()}")
    print(f"版本: {reload_test.get_version()}")

except Exception as e:
    print(f"重新加载演示出错: {e}")

# 8. 动态导入的性能考虑
print("\n8. 动态导入的性能考虑:")

import time


def performance_comparison():
    """比较静态导入和动态导入的性能"""
    module_name = "math"
    iterations = 1000

    # 静态导入
    start = time.time()
    for _ in range(iterations):
        import math

        _ = math.sqrt(16)
    static_time = time.time() - start

    # 动态导入
    start = time.time()
    for _ in range(iterations):
        math_module = importlib.import_module("math")
        _ = math_module.sqrt(16)
    dynamic_time = time.time() - start

    print(f"静态导入 {iterations} 次: {static_time:.4f}秒")
    print(f"动态导入 {iterations} 次: {dynamic_time:.4f}秒")
    print(f"动态导入开销: {dynamic_time/static_time:.2f}倍")

    print("\n性能优化建议:")
    print("- 动态导入主要用于条件加载，不要在循环中使用")
    print("- 考虑使用延迟导入来减少启动时间")
    print("- 缓存频繁使用的动态导入模块")


performance_comparison()

# 9. 清理示例文件
print("\n9. 清理示例文件:")


def cleanup_example_files():
    """清理创建的示例文件"""
    files_to_clean = ["/tmp/reload_test.py", "/tmp/custom_modules"]

    for path in files_to_clean:
        try:
            if os.path.isfile(path):
                os.remove(path)
                print(f"删除文件: {path}")
            elif os.path.isdir(path):
                import shutil

                shutil.rmtree(path)
                print(f"删除目录: {path}")
        except Exception as e:
            print(f"清理失败 {path}: {e}")

    # 清理插件目录
    plugin_dir = "plugins"
    if os.path.exists(plugin_dir):
        import shutil

        shutil.rmtree(plugin_dir)
        print(f"删除插件目录: {plugin_dir}")


cleanup_example_files()

print("\n" + "=" * 30 + " 动态导入总结 " + "=" * 30)
print("1. importlib.import_module() 是动态导入的主要方法")
print("2. 动态导入适用于插件系统和条件加载")
print("3. 合理处理ImportError等异常")
print("4. 考虑性能影响，避免在热点路径使用")
print("5. importlib.reload() 可用于开发调试")
print("6. 延迟导入可以减少应用启动时间")
print("7. 插件系统是动态导入的典型应用场景")
