#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Flask项目结构生成器 - 代码验证模块
用于验证生成的Flask项目代码是否存在语法错误
"""

import os
import sys
import subprocess
import re
from concurrent.futures import ThreadPoolExecutor

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

class CodeValidator:
    """代码验证器类"""
    
    def __init__(self, project_path):
        """初始化代码验证器"""
        self.project_path = project_path
        self.python_files = []
        self.errors = []
        self.success_count = 0
        
    def find_python_files(self):
        """查找项目中所有的Python文件"""
        self.python_files = []
        for root, _, files in os.walk(self.project_path):
            for file in files:
                if file.endswith('.py'):
                    file_path = os.path.join(root, file)
                    # 跳过__pycache__目录下的文件
                    if '__pycache__' not in file_path:
                        self.python_files.append(file_path)
        
    def check_file_syntax(self, file_path):
        """检查单个Python文件的语法"""
        try:
            # 使用python -m py_compile命令检查语法
            result = subprocess.run(
                [sys.executable, '-m', 'py_compile', file_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True
            )
            
            # 检查是否有语法错误
            if result.returncode != 0:
                # 提取错误信息
                error_msg = result.stderr.strip()
                if error_msg:
                    # 格式化错误信息，去掉一些多余的信息
                    formatted_error = self.format_error_message(file_path, error_msg)
                    return False, formatted_error
                return False, f"文件 {file_path} 存在语法错误"
            
            # 检查是否有全角字符（可能导致语法错误）
            if self.has_fullwidth_chars(file_path):
                return False, f"文件 {file_path} 包含全角字符,请替换为半角字符"
            
            return True, None
            
        except Exception as e:
            return False, f"检查文件 {file_path} 时出错: {str(e)}"
    
    def format_error_message(self, file_path, error_msg):
        """格式化错误信息"""
        # 提取关键错误信息
        lines = error_msg.split('\n')
        for line in lines:
            if file_path in line and (': SyntaxError:' in line or ': error:' in line):
                # 提取行号和错误信息
                match = re.search(r'line (\d+)', line)
                if match:
                    line_number = match.group(1)
                    # 提取错误描述
                    error_desc = line.split(':', 3)[-1].strip()
                    return f"{file_path} (第{line_number}行): {error_desc}"
        return error_msg
    
    def has_fullwidth_chars(self, file_path):
        """检查文件中是否包含全角字符（除了注释和字符串中的）"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
                # 正则表达式匹配全角字符（不包括注释和字符串中的）
                # 这是一个简单的实现，可能不是100%准确
                # 全角字符的Unicode范围
                fullwidth_ranges = [
                    ('！', '～'),  # 全角标点、数字、字母
                    ('　', '〿'),  # 全角空白和符号
                    ('一', '鿿'),  # 汉字（这里我们保留汉字，因为可能是注释）
                ]
                
                # 首先移除注释和字符串
                # 这是一个简化的实现，可能不适用于所有情况
                # 但对于基本的验证足够了
                def remove_comments_and_strings(text):
                    # 移除多行注释
                    text = re.sub(r'"""[\s\S]*?"""', '', text)
                    text = re.sub(r"'''[\s\S]*?'''", '', text)
                    # 移除单行注释
                    text = re.sub(r'#[^\n]*', '', text)
                    # 移除字符串
                    text = re.sub(r'"[^"\\]*(\\.[^"\\]*)*"', '', text)
                    text = re.sub(r"'[^'\\]*(\\.[^'\\]*)*'", '', text)
                    return text
                
                # 移除注释和字符串后检查
                clean_content = remove_comments_and_strings(content)
                
                # 检查全角字符（除了汉字）
                for char in clean_content:
                    if ('！' <= char <= '～') or ('　' <= char <= '〿'):
                        # 检查是否是全角逗号，这是常见的问题
                        if char == '，':  # 全角逗号
                            return True
                        # 其他全角字符也需要注意
                        if char not in ['\uff08', '\uff09', '\uff1a', '\uff1b', '\uff1a', '\uff1b']:  # 括号和冒号等可能在字符串中有意义
                            return True
                
            return False
        except Exception as e:
            print(f"检查文件 {file_path} 中的全角字符时出错: {str(e)}")
            return False
    
    def validate_all_files(self):
        """验证所有Python文件"""
        print(f"\n开始验证Flask项目代码...")
        print(f"项目路径: {self.project_path}")
        
        # 查找所有Python文件
        self.find_python_files()
        
        if not self.python_files:
            print("未找到Python文件！")
            return False
        
        print(f"共找到 {len(self.python_files)} 个Python文件需要验证。\n")
        
        # 使用线程池进行并行验证
        max_workers = min(4, len(self.python_files))  # 最多4个线程
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # 提交所有任务
            future_to_file = {
                executor.submit(self.check_file_syntax, file_path): file_path 
                for file_path in self.python_files
            }
            
            # 处理结果
            for i, future in enumerate(future_to_file):
                file_path = future_to_file[future]
                relative_path = os.path.relpath(file_path, self.project_path)
                
                try:
                    success, error_msg = future.result()
                    
                    if success:
                        self.success_count += 1
                        # 显示进度
                        sys.stdout.write(f"\r验证进度: {i+1}/{len(self.python_files)} - 成功: {self.success_count}")
                        sys.stdout.flush()
                    else:
                        self.errors.append((file_path, error_msg))
                        # 立即显示错误
                        print(f"\r验证进度: {i+1}/{len(self.python_files)} - 发现错误！")
                        print(f"❌ {relative_path}: {error_msg}")
                except Exception as e:
                    self.errors.append((file_path, str(e)))
                    print(f"\r验证进度: {i+1}/{len(self.python_files)} - 发生异常！")
                    print(f"❌ {relative_path}: {str(e)}")
        
        # 显示最终结果
        print("\n\n验证结果汇总:")
        print(f"总文件数: {len(self.python_files)}")
        print(f"成功通过: {self.success_count}")
        print(f"失败数量: {len(self.errors)}")
        
        if self.errors:
            print("\n详细错误信息:")
            for i, (file_path, error_msg) in enumerate(self.errors, 1):
                relative_path = os.path.relpath(file_path, self.project_path)
                print(f"{i}. {relative_path}: {error_msg}")
            
            print("\n❌ 验证失败！请修复上述错误后再试。")
            return False
        else:
            print("\n✅ 验证成功！所有Python文件语法正确。")
            return True

# 主函数用于直接运行验证器
if __name__ == '__main__':
    # 默认项目路径为当前目录
    project_path = os.path.dirname(os.path.abspath(__file__))
    
    # 如果有命令行参数，使用第一个参数作为项目路径
    if len(sys.argv) > 1:
        project_path = sys.argv[1]
        
    # 确保项目路径存在
    if not os.path.isdir(project_path):
        print(f"错误: 项目路径 '{project_path}' 不存在！")
        sys.exit(1)
    
    # 创建验证器并运行验证
    validator = CodeValidator(project_path)
    success = validator.validate_all_files()
    
    # 根据验证结果设置退出码
    sys.exit(0 if success else 1)