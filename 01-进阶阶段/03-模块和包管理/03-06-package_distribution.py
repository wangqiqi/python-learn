#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
03-06 包的发布与分发
Python魔法学院 - 模块和包管理示例代码
"""

# ========== 包的发布与分发 ==========
print("\n" + "=" * 50 + " 包的发布与分发 " + "=" * 50)

import os
import sys
from pathlib import Path
import shutil
import tempfile

# 1. 包发布的基本概念
print("1. 包发布的基本概念:")

print(
    """
Python包的发布和分发是将你的代码分享给其他人的过程。

主要方式：
1. **源码分发**：发布源代码，用户通过pip安装
2. **二进制分发**：发布编译后的wheel文件，更快安装
3. **开发模式安装**：用于开发和测试

常用工具：
- setuptools: 包构建和分发的核心工具
- wheel: 创建wheel格式的包
- twine: 上传包到PyPI
- build: 统一的构建工具
"""
)

# 2. 创建示例包结构
print("\n2. 创建示例包结构:")


def create_example_package():
    """创建用于演示的示例包"""
    # 创建临时目录
    temp_dir = tempfile.mkdtemp()
    package_name = "magic_calculator"
    package_dir = os.path.join(temp_dir, package_name)

    # 创建包目录结构
    os.makedirs(
        os.path.join(package_dir, "src", "magic_calculator"), exist_ok=True
    )
    os.makedirs(os.path.join(package_dir, "tests"), exist_ok=True)

    # 创建核心模块
    with open(
        os.path.join(package_dir, "src", "magic_calculator", "__init__.py"),
        "w",
    ) as f:
        f.write(
            '''"""
Magic Calculator - 一个神奇的计算器包
"""

__version__ = "1.0.0"
__author__ = "Python魔法学院"
__description__ = "提供各种神奇的计算功能"

from .calculator import Calculator
from .utils import format_result

__all__ = ["Calculator", "format_result"]
'''
        )

    # 创建计算器模块
    with open(
        os.path.join(package_dir, "src", "magic_calculator", "calculator.py"),
        "w",
    ) as f:
        f.write(
            '''"""
计算器核心功能
"""

class Calculator:
    """神奇计算器类"""

    def __init__(self):
        self.history = []

    def add(self, a, b):
        """加法运算"""
        result = a + b
        self._add_to_history("add", a, b, result)
        return result

    def multiply(self, a, b):
        """乘法运算"""
        result = a * b
        self._add_to_history("multiply", a, b, result)
        return result

    def power(self, base, exponent):
        """幂运算"""
        result = base ** exponent
        self._add_to_history("power", base, exponent, result)
        return result

    def _add_to_history(self, operation, *args):
        """添加操作到历史记录"""
        self.history.append({
            "operation": operation,
            "args": args[:-1],  # 除了结果外的参数
            "result": args[-1]  # 最后一个参数是结果
        })

    def get_history(self):
        """获取计算历史"""
        return self.history.copy()
'''
        )

    # 创建工具模块
    with open(
        os.path.join(package_dir, "src", "magic_calculator", "utils.py"), "w"
    ) as f:
        f.write(
            '''"""
工具函数
"""

def format_result(result, format_type="default"):
    """格式化结果"""
    if format_type == "currency":
        return f"¥{result:.2f}"
    elif format_type == "scientific":
        return f"{result:.2e}"
    elif format_type == "percentage":
        return f"{result:.1%}"
    else:
        return str(result)

def validate_number(value, allow_zero=True):
    """验证数字"""
    try:
        num = float(value)
        if not allow_zero and num == 0:
            raise ValueError("零值不被允许")
        return num
    except (ValueError, TypeError):
        raise ValueError(f"'{value}' 不是有效的数字")
'''
        )

    # 创建测试文件
    with open(
        os.path.join(package_dir, "tests", "test_calculator.py"), "w"
    ) as f:
        f.write(
            '''"""
测试计算器功能
"""

import pytest
from magic_calculator import Calculator, format_result

class TestCalculator:
    def test_add(self):
        calc = Calculator()
        assert calc.add(2, 3) == 5
        assert len(calc.get_history()) == 1

    def test_multiply(self):
        calc = Calculator()
        assert calc.multiply(4, 5) == 20
        assert len(calc.get_history()) == 1

    def test_power(self):
        calc = Calculator()
        assert calc.power(2, 3) == 8
        assert len(calc.get_history()) == 1

    def test_history(self):
        calc = Calculator()
        calc.add(1, 2)
        calc.multiply(3, 4)
        history = calc.get_history()
        assert len(history) == 2
        assert history[0]["operation"] == "add"
        assert history[1]["operation"] == "multiply"

def test_format_result():
    assert format_result(123.456) == "123.456"
    assert format_result(123.456, "currency") == "¥123.46"
    assert format_result(0.123, "percentage") == "12.3%"
'''
        )

    # 创建README.md
    with open(os.path.join(package_dir, "README.md"), "w") as f:
        f.write(
            """# Magic Calculator

一个神奇的计算器包，提供各种计算功能。

## 安装

```bash
pip install magic-calculator
```

## 使用

```python
from magic_calculator import Calculator

calc = Calculator()
result = calc.add(2, 3)
print(result)  # 输出: 5
```

## 功能特性

- 基本的算术运算
- 计算历史记录
- 结果格式化
- 输入验证

## 开发

```bash
# 安装开发依赖
pip install -e .[dev]

# 运行测试
pytest
```

## 许可证

MIT License
"""
        )

    # 创建pyproject.toml (现代Python包的标准配置)
    with open(os.path.join(package_dir, "pyproject.toml"), "w") as f:
        f.write(
            """[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "magic-calculator"
version = "1.0.0"
description = "一个神奇的计算器包"
readme = "README.md"
license = {text = "MIT"}
authors = [
    {name = "Python魔法学院", email = "magic@example.com"}
]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
]
requires-python = ">=3.8"
dependencies = []

[project.optional-dependencies]
dev = [
    "pytest>=7.0",
    "black>=22.0",
    "flake8>=4.0",
]
docs = [
    "sphinx>=5.0",
]

[project.urls]
Homepage = "https://github.com/example/magic-calculator"
Documentation = "https://magic-calculator.readthedocs.io/"
Repository = "https://github.com/example/magic-calculator.git"
Issues = "https://github.com/example/magic-calculator/issues"

[tool.setuptools.packages.find]
where = ["src"]

[tool.setuptools.package-data]
magic_calculator = ["*.txt", "*.md"]

[tool.pytest.ini_options]
minversion = "7.0"
addopts = "-ra -q"
testpaths = ["tests"]
"""
        )

    # 创建setup.py (传统方式，保持兼容性)
    with open(os.path.join(package_dir, "setup.py"), "w") as f:
        f.write(
            '''"""
传统setup.py文件
现代Python项目推荐使用pyproject.toml
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="magic-calculator",
    version="1.0.0",
    author="Python魔法学院",
    author_email="magic@example.com",
    description="一个神奇的计算器包",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/example/magic-calculator",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[],
    extras_require={
        "dev": ["pytest>=7.0", "black>=22.0", "flake8>=4.0"],
        "docs": ["sphinx>=5.0"],
    },
)
'''
        )

    # 创建MANIFEST.in (指定包含额外文件)
    with open(os.path.join(package_dir, "MANIFEST.in"), "w") as f:
        f.write(
            """include README.md
include LICENSE
recursive-include tests *.py
global-exclude *.pyc
global-exclude __pycache__
"""
        )

    # 创建LICENSE文件
    with open(os.path.join(package_dir, "LICENSE"), "w") as f:
        f.write(
            """MIT License

Copyright (c) 2024 Python魔法学院

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
        )

    print(f"创建示例包: {package_dir}")
    return temp_dir, package_dir


# 创建示例包
temp_dir, package_dir = create_example_package()

# 3. 演示包的构建和安装
print("\n3. 演示包的构建和安装:")

# 检查是否安装了构建工具
try:
    import build

    build_available = True
    print("✓ build工具已安装")
except ImportError:
    build_available = False
    print("✗ build工具未安装，跳过构建演示")

if build_available:
    try:
        # 切换到包目录
        original_cwd = os.getcwd()
        os.chdir(package_dir)

        print(f"\n在目录 {package_dir} 中构建包...")

        # 使用build构建包
        import subprocess

        result = subprocess.run(
            [sys.executable, "-m", "build", "--wheel", "--sdist"],
            capture_output=True,
            text=True,
            cwd=package_dir,
        )

        if result.returncode == 0:
            print("✓ 包构建成功")

            # 检查构建产物
            dist_dir = os.path.join(package_dir, "dist")
            if os.path.exists(dist_dir):
                files = os.listdir(dist_dir)
                print(f"构建产物: {files}")

                # 演示安装（开发模式）
                print("\n演示开发模式安装...")
                install_result = subprocess.run(
                    [sys.executable, "-m", "pip", "install", "-e", "."],
                    capture_output=True,
                    text=True,
                    cwd=package_dir,
                )

                if install_result.returncode == 0:
                    print("✓ 开发模式安装成功")

                    # 测试导入
                    try:
                        import magic_calculator

                        print(f"✓ 可以导入包: {magic_calculator.__version__}")

                        calc = magic_calculator.Calculator()
                        result = calc.add(10, 20)
                        print(f"✓ 包功能正常: 10 + 20 = {result}")

                        # 清理安装
                        subprocess.run(
                            [
                                sys.executable,
                                "-m",
                                "pip",
                                "uninstall",
                                "-y",
                                "magic-calculator",
                            ],
                            capture_output=True,
                        )

                    except ImportError as e:
                        print(f"✗ 导入失败: {e}")
                else:
                    print(f"✗ 安装失败: {install_result.stderr}")
        else:
            print(f"✗ 构建失败: {result.stderr}")

        # 恢复原始目录
        os.chdir(original_cwd)

    except Exception as e:
        print(f"构建演示出错: {e}")
        os.chdir(original_cwd)

# 4. 包发布到PyPI的流程
print("\n4. 包发布到PyPI的流程:")

pypi_steps = """
发布包到PyPI的完整流程：

1. 准备工作
   - 创建PyPI账户：https://pypi.org/account/register/
   - 安装发布工具：pip install twine build
   - 准备包文件：pyproject.toml, setup.py, README.md, LICENSE

2. 构建分发包
   python -m build

3. 检查构建产物
   ls dist/
   # 应该看到 .whl 和 .tar.gz 文件

4. 上传到测试PyPI（推荐先测试）
   twine upload --repository testpypi dist/*

5. 在测试环境安装测试
   pip install --index-url https://test.pypi.org/simple/ your-package

6. 上传到正式PyPI
   twine upload dist/*

7. 验证安装
   pip install your-package

注意事项：
- 版本号必须遵循PEP 440
- 包名在PyPI上必须唯一
- 包含完整的元数据（作者、描述、许可证等）
- 编写高质量的README和文档
"""

print(pypi_steps)

# 5. 版本管理
print("\n5. 版本管理:")

version_examples = """
Python包版本号遵循PEP 440规范：

格式：MAJOR.MINOR.PATCH[PRE-RELEASE][DEV]

示例：
- 1.0.0: 稳定版本
- 1.0.1: 补丁版本
- 1.1.0: 次要版本
- 2.0.0: 主要版本
- 1.0.0a1: alpha预发布
- 1.0.0b2: beta预发布
- 1.0.0rc1: 候选发布
- 1.0.0.dev1: 开发版本

更新策略：
- PATCH: 向后兼容的bug修复
- MINOR: 向后兼容的新功能
- MAJOR: 不向后兼容的重大变更
"""

print(version_examples)

# 6. 包的维护和更新
print("\n6. 包的维护和更新:")

maintenance_tips = """
包维护最佳实践：

1. 持续集成
   - 使用GitHub Actions等CI工具
   - 自动化测试和构建

2. 依赖管理
   - 定期更新依赖包
   - 使用安全扫描工具
   - 明确指定版本范围

3. 文档维护
   - 保持README更新
   - 提供使用示例
   - 更新变更日志

4. 用户支持
   - 及时响应issue
   - 提供清晰的错误信息
   - 维护兼容性

5. 安全更新
   - 监控安全漏洞
   - 及时发布安全补丁
   - 通知用户重要更新
"""

print(maintenance_tips)

# 7. 清理示例文件
print("\n7. 清理示例文件:")

try:
    shutil.rmtree(temp_dir)
    print(f"✓ 清理完成: {temp_dir}")
except Exception as e:
    print(f"清理失败: {e}")

print("\n" + "=" * 30 + " 包的发布与分发总结 " + "=" * 30)
print("1. 使用pyproject.toml进行现代包配置")
print("2. 支持多种分发格式：源码和wheel")
print("3. 通过PyPI分享包给全球用户")
print("4. 遵循语义化版本控制")
print("5. 维护包的长期可用性和安全性")
print("6. 提供完善的文档和测试")
print("7. 积极响应社区反馈和需求")
