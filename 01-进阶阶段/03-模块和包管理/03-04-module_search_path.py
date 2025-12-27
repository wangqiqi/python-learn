#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
03-04 模块搜索路径详解
Python魔法学院 - 模块和包管理示例代码
"""

# ========== 模块搜索路径详解 ==========
print("\n" + "=" * 50 + " 模块搜索路径详解 " + "=" * 50)

import importlib
import os
import sys
from types import ModuleType

# 1. Python模块搜索路径机制
print("1. Python模块搜索路径机制:")

print(
    """
Python导入模块时，按照以下顺序搜索：

1. **内置模块**：Python内置的模块，如sys, os, math等
2. **当前目录**：脚本执行时所在的目录
3. **PYTHONPATH环境变量**：用户自定义的路径列表
4. **标准库路径**：Python安装目录下的标准库
5. **第三方包路径**：通过pip安装的包，通常在site-packages目录
6. **.pth文件路径**：通过.pth文件添加的路径
7. **开发包路径**：通过python -m pip install -e添加的开发包
"""
)

# 2. 查看和修改模块搜索路径
print("\n2. 查看和修改模块搜索路径:")

print(f"当前sys.path长度: {len(sys.path)}")
print("前5个搜索路径:")
for i, path in enumerate(sys.path[:5], 1):
    print(f"{i}. {path}")

# 添加自定义搜索路径
print("\n添加自定义搜索路径:")
original_path_count = len(sys.path)
custom_path = "/tmp/custom_modules"
sys.path.insert(0, custom_path)  # 添加到搜索路径开头

print(f"添加路径后sys.path长度: {len(sys.path)}")
print(f"自定义路径是否在开头: {sys.path[0] == custom_path}")

# 从sys.path移除路径
sys.path.remove(custom_path)
print(f"移除路径后sys.path长度: {len(sys.path)}")

# 3. 使用PYTHONPATH环境变量
print("\n3. PYTHONPATH环境变量的影响:")

print("PYTHONPATH环境变量可以添加额外的模块搜索路径")
print("设置方法：")
print("  Linux/Mac: export PYTHONPATH=/path/to/modules:$PYTHONPATH")
print("  Windows: set PYTHONPATH=C:\\path\\to\\modules;%PYTHONPATH%")

# 演示PYTHONPATH的效果
print("\n当前PYTHONPATH:")
pythonpath = os.environ.get("PYTHONPATH", "未设置")
print(f"PYTHONPATH = {pythonpath}")

# 4. .pth文件的使用
print("\n4. .pth文件的使用:")

print(
    """
.pth文件可以自动添加模块搜索路径到sys.path
使用方法：
1. 创建一个.pth文件，如my_modules.pth
2. 在文件中写入模块路径，每行一个路径
3. 将.pth文件放到Python的site-packages目录中
4. Python启动时会自动读取.pth文件并添加路径
"""
)

# 创建示例.pth文件
pth_content = """
# 自定义模块路径
/home/user/my_python_modules
/home/user/projects/shared_modules
/tmp/test_modules
"""

print("示例.pth文件内容:")
print(pth_content)

# 5. 动态修改sys.path
print("\n5. 动态修改sys.path的各种方法:")

# 方法1：直接修改sys.path
print("方法1：直接修改sys.path")
original_paths = sys.path.copy()
sys.path.insert(0, "/tmp/dynamic_path")
print(f"动态添加路径: {sys.path[0]}")
sys.path[:] = original_paths  # 恢复原始路径

# 方法2：使用sys.path.append()
print("\n方法2：使用sys.path.append()")
sys.path.append("/tmp/append_path")
print(f"追加路径: {sys.path[-1]}")
sys.path.pop()  # 移除追加的路径

# 方法3：使用sys.path.insert()
print("\n方法3：使用sys.path.insert()")
sys.path.insert(2, "/tmp/insert_path")
print(f"在索引2处插入路径: {sys.path[2]}")
sys.path.remove("/tmp/insert_path")  # 移除插入的路径

# 6. 模块缓存机制
print("\n6. 模块缓存机制:")

print("Python会缓存已导入的模块，避免重复加载")
print(f"已导入模块数量: {len(sys.modules)}")

# 查看一些常见的已导入模块
common_modules = ["sys", "os", "importlib", "types"]
print("常用模块导入状态:")
for module_name in common_modules:
    status = "已导入" if module_name in sys.modules else "未导入"
    print(f"  {module_name}: {status}")

# 演示模块缓存
print("\n模块缓存演示:")
import math

print(f"导入math后，'math' in sys.modules: {'math' in sys.modules}")
print(f"math模块对象: {sys.modules['math']}")

# 7. 模块搜索的性能优化
print("\n7. 模块搜索的性能优化:")

print("优化建议：")
print("1. 将最常用的模块路径放在sys.path的前面")
print("2. 避免在循环中动态修改sys.path")
print("3. 使用绝对导入而不是相对导入")
print("4. 合理组织包结构，减少嵌套层次")
print("5. 使用.pth文件而不是动态修改sys.path")

# 8. 自定义模块加载器
print("\n8. 自定义模块加载器示例:")


class CustomLoader:
    """自定义模块加载器示例"""

    def __init__(self, module_name, module_content):
        self.module_name = module_name
        self.module_content = module_content

    def load_module(self):
        """加载模块"""
        # 创建模块对象
        module = ModuleType(self.module_name)
        module.__loader__ = self
        module.__file__ = f"<custom>/{self.module_name}.py"

        # 执行模块代码
        try:
            exec(self.module_content, module.__dict__)
            sys.modules[self.module_name] = module
            return module
        except Exception as e:
            raise ImportError(f"加载自定义模块失败: {e}")


# 创建自定义模块
custom_module_code = """
def custom_function():
    return "这是自定义模块中的函数"

CUSTOM_VALUE = 42

class CustomClass:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello from {self.name}!"
"""

# 演示自定义加载器
loader = CustomLoader("my_custom_module", custom_module_code)
custom_module = loader.load_module()

print(f"自定义模块加载成功: {custom_module.custom_function()}")
print(f"自定义模块常量: {custom_module.CUSTOM_VALUE}")

# 使用自定义类
obj = custom_module.CustomClass("CustomLoader")
print(f"自定义类方法: {obj.greet()}")

# 9. 模块搜索路径的调试
print("\n9. 模块搜索路径调试:")


def debug_module_search(module_name):
    """调试模块搜索过程"""
    print(f"\n调试模块 '{module_name}' 的搜索过程:")

    # 检查是否已缓存
    if module_name in sys.modules:
        print(f"✓ 模块已缓存: {sys.modules[module_name]}")
        return

    # 模拟搜索过程
    for i, path in enumerate(sys.path):
        possible_file = os.path.join(path, f"{module_name}.py")
        possible_package = os.path.join(path, module_name, "__init__.py")

        if os.path.isfile(possible_file):
            print(f"✓ 在路径{i}找到模块文件: {possible_file}")
            return
        elif os.path.isfile(possible_package):
            print(f"✓ 在路径{i}找到包: {possible_package}")
            return

    print(f"✗ 未在搜索路径中找到模块 '{module_name}'")


# 测试模块搜索调试
debug_module_search("sys")  # 内置模块
debug_module_search("nonexistent_module")  # 不存在的模块

# 10. 实际应用中的路径管理
print("\n10. 实际应用中的路径管理:")


def setup_project_paths():
    """设置项目路径的实用函数"""
    # 获取项目根目录
    project_root = os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    )

    # 添加项目相关的路径
    paths_to_add = [
        project_root,
        os.path.join(project_root, "src"),
        os.path.join(project_root, "lib"),
        os.path.join(project_root, "shared"),
    ]

    added_paths = []
    for path in paths_to_add:
        if path not in sys.path:
            sys.path.insert(0, path)
            added_paths.append(path)

    print(f"已添加 {len(added_paths)} 个项目路径到sys.path")
    return added_paths


# 演示项目路径设置
added_paths = setup_project_paths()
print("添加的路径:")
for path in added_paths:
    print(f"  {path}")

print("\n" + "=" * 30 + " 模块搜索路径总结 " + "=" * 30)
print("1. sys.path决定了Python查找模块的顺序")
print("2. PYTHONPATH环境变量可以添加自定义路径")
print("3. .pth文件提供了另一种添加路径的方法")
print("4. 合理组织路径顺序可以提高导入性能")
print("5. 了解模块缓存机制有助于调试导入问题")
print("6. 自定义加载器可以实现特殊的模块加载逻辑")
