#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
03-03 相对导入与绝对导入
Python魔法学院 - 模块和包管理示例代码
"""

# ========== 相对导入与绝对导入 ==========
print("\n" + "=" * 50 + " 相对导入与绝对导入 " + "=" * 50)

# 1. 理解导入的类型
print("1. Python中的导入类型:")

print(
    """
Python支持两种主要的导入方式：

1. 绝对导入（Absolute Imports）
   - 从项目的根目录开始的完整路径导入
   - 清晰明确，推荐使用
   - 示例：from myproject.utils.helpers import function_name

2. 相对导入（Relative Imports）
   - 相对于当前模块的导入
   - 使用点号表示相对位置
   - 只能在包内部使用
   - 示例：from .helpers import function_name
"""
)

# 2. 创建示例包结构来演示导入
import os
import sys
import tempfile


def create_example_package():
    """创建示例包结构"""
    # 创建临时目录
    temp_dir = tempfile.mkdtemp()
    package_dir = os.path.join(temp_dir, "mypackage")

    # 创建包结构
    os.makedirs(os.path.join(package_dir, "subpackage"), exist_ok=True)

    # 创建主包的__init__.py
    with open(os.path.join(package_dir, "__init__.py"), "w") as f:
        f.write(
            """
from . import main_module
from .subpackage import sub_module

__version__ = "1.0.0"

def package_function():
    return "这是主包的函数"
"""
        )

    # 创建主模块
    with open(os.path.join(package_dir, "main_module.py"), "w") as f:
        f.write(
            """
def main_function():
    return "这是主模块的函数"

class MainClass:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name
"""
        )

    # 创建子包的__init__.py
    with open(
        os.path.join(package_dir, "subpackage", "__init__.py"), "w"
    ) as f:
        f.write(
            """
from . import sub_module

def subpackage_function():
    return "这是子包的函数"
"""
        )

    # 创建子模块
    with open(
        os.path.join(package_dir, "subpackage", "sub_module.py"), "w"
    ) as f:
        f.write(
            """
def sub_function():
    return "这是子模块的函数"

class SubClass:
    def __init__(self, value):
        self.value = value

    def get_value(self):
        return self.value

# 在子模块中使用相对导入
from . import helper_module

def use_helper():
    return helper_module.helper_function()
"""
        )

    # 创建辅助模块
    with open(
        os.path.join(package_dir, "subpackage", "helper_module.py"), "w"
    ) as f:
        f.write(
            """
def helper_function():
    return "这是辅助模块的函数"

# 演示相对导入的不同写法
def demonstrate_imports():
    # 绝对导入（不推荐在包内部使用）
    # import mypackage.main_module  # 这在包内部可能不可用

    # 相对导入
    from .. import main_module
    from ..main_module import main_function
    from . import sub_module

    return {
        "main_module": main_module.main_function(),
        "main_function": main_function(),
        "sub_module": sub_module.sub_function()
    }
"""
        )

    return temp_dir, package_dir


# 创建示例包
temp_dir, package_dir = create_example_package()

# 添加到Python路径
sys.path.insert(0, temp_dir)

print(f"\n创建的示例包路径: {package_dir}")

# 3. 演示绝对导入
print("\n3. 绝对导入示例:")

try:
    # 绝对导入整个包
    import mypackage

    print(f"包版本: {mypackage.__version__}")
    print(f"包函数: {mypackage.package_function()}")

    # 绝对导入特定模块
    import mypackage.main_module as main_mod

    print(f"主模块函数: {main_mod.main_function()}")

    # 绝对导入子模块
    import mypackage.subpackage.sub_module as sub_mod

    print(f"子模块函数: {sub_mod.sub_function()}")

except ImportError as e:
    print(f"绝对导入错误: {e}")

# 4. 演示相对导入（通过执行模块）
print("\n4. 相对导入示例:")

# 执行子模块来演示相对导入
try:
    import subprocess
    import sys

    # 运行子模块中的演示函数
    helper_module_path = os.path.join(
        package_dir, "subpackage", "helper_module.py"
    )

    # 创建一个测试脚本
    test_script = os.path.join(temp_dir, "test_relative_imports.py")
    with open(test_script, "w") as f:
        f.write(
            f"""
import sys
sys.path.insert(0, r'{temp_dir}')

# 测试相对导入
from mypackage.subpackage.helper_module import demonstrate_imports

print("相对导入演示:")
result = demonstrate_imports()
for key, value in result.items():
    print(f"  {key}: {value}")
"""
        )

    # 执行测试脚本
    result = subprocess.run(
        [sys.executable, test_script], capture_output=True, text=True
    )
    if result.returncode == 0:
        print("相对导入测试结果:")
        print(result.stdout.strip())
    else:
        print(f"执行出错: {result.stderr}")

except Exception as e:
    print(f"相对导入演示错误: {e}")

# 5. 导入方式的比较
print("\n5. 不同导入方式的比较:")

comparison = """
绝对导入 vs 相对导入：

绝对导入：
  优点：
    - 路径清晰明确
    - 不受当前文件位置影响
    - IDE支持更好
    - 重构时更容易处理
  缺点：
    - 导入路径可能很长
    - 包重命名时需要修改所有导入

相对导入：
  优点：
    - 导入路径简短
    - 包重命名时无需修改
    - 明确表达模块关系
  缺点：
    - 只在包内部使用
    - 难以在顶级脚本中使用
    - IDE支持相对较差
    - 可能导致循环导入问题

推荐使用原则：
1. 在包内部：优先使用相对导入
2. 在主脚本中：使用绝对导入
3. 避免在顶级模块中使用相对导入
4. 保持导入路径的清晰和一致性
"""

print(comparison)

# 6. 常见的导入问题
print("\n6. 常见的导入问题和解决方案:")

issues = """
1. ImportError: No module named 'xxx'
   解决方案：
   - 检查模块路径是否正确
   - 确认包结构完整（有__init__.py）
   - 检查Python路径设置

2. 循环导入（Circular Import）
   原因：两个模块相互导入
   解决方案：
   - 重新组织代码结构
   - 使用延迟导入
   - 将共享代码移到单独模块

3. 相对导入在脚本中无法使用
   原因：脚本作为主模块运行时没有包上下文
   解决方案：
   - 使用绝对导入
   - 或者将脚本移到包外部

4. 包导入时的初始化问题
   原因：__init__.py中的代码执行失败
   解决方案：
   - 检查__init__.py中的语法错误
   - 避免在__init__.py中执行复杂操作
"""

print(issues)

# 7. 最佳实践
print("\n7. 导入的最佳实践:")

best_practices = """
1. 遵循PEP 8导入规范
2. 导入分组：标准库 → 第三方库 → 本地模块
3. 使用绝对导入为主，相对导入为辅
4. 避免使用from module import *
5. 导入语句放在文件开头
6. 使用别名简化长模块名
7. 保持导入路径的清晰性
8. 定期检查和清理未使用的导入
"""

print(best_practices)

# 清理临时文件
import shutil

try:
    shutil.rmtree(temp_dir)
    print(f"\n已清理临时目录: {temp_dir}")
except Exception as e:
    print(f"清理失败: {e}")

print("\n" + "=" * 30 + " 导入管理总结 " + "=" * 30)
print("1. 理解绝对导入和相对导入的区别")
print("2. 在包内部优先使用相对导入")
print("3. 在主脚本中使用绝对导入")
print("4. 避免循环导入问题")
print("5. 遵循导入的最佳实践")
print("6. 合理组织包和模块结构")
