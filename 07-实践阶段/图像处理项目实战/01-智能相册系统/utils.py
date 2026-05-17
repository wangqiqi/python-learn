#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""工具函数模块

该模块提供各种通用的工具函数。
"""

import os
import sys
import json
import time
import datetime
import logging
import hashlib
import platform
import subprocess
from typing import Dict, List, Tuple, Optional, Any, Union

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def get_file_extension(file_path: str) -> str:
    """获取文件扩展名（小写）
    
    参数:
        file_path: 文件路径
    
    返回:
        文件扩展名（不包含点号）
    """
    _, ext = os.path.splitext(file_path)
    return ext[1:].lower() if ext else ""


def get_file_size(file_path: str) -> Optional[int]:
    """获取文件大小（字节）
    
    参数:
        file_path: 文件路径
    
    返回:
        文件大小（字节），如果文件不存在则返回None
    """
    try:
        return os.path.getsize(file_path)
    except OSError:
        return None


def get_file_creation_time(file_path: str) -> Optional[str]:
    """获取文件创建时间
    
    参数:
        file_path: 文件路径
    
    返回:
        ISO格式的时间字符串，如果获取失败则返回None
    """
    try:
        # 根据操作系统选择不同的方法获取创建时间
        if platform.system() == 'Windows':
            # Windows系统
            ctime = os.path.getctime(file_path)
        else:
            # Unix/Linux/Mac系统
            stat_info = os.stat(file_path)
            # 尝试获取birthtime（创建时间）
            try:
                ctime = stat_info.st_birthtime
            except AttributeError:
                # 如果没有birthtime属性，使用mtime（修改时间）
                ctime = stat_info.st_mtime
        
        # 转换为ISO格式的时间字符串
        return datetime.datetime.fromtimestamp(ctime).isoformat()
    except OSError:
        return None


def get_file_modification_time(file_path: str) -> Optional[str]:
    """获取文件修改时间
    
    参数:
        file_path: 文件路径
    
    返回:
        ISO格式的时间字符串，如果获取失败则返回None
    """
    try:
        mtime = os.path.getmtime(file_path)
        # 转换为ISO格式的时间字符串
        return datetime.datetime.fromtimestamp(mtime).isoformat()
    except OSError:
        return None


def calculate_file_md5(file_path: str) -> Optional[str]:
    """计算文件的MD5哈希值
    
    参数:
        file_path: 文件路径
    
    返回:
        MD5哈希值（十六进制字符串），如果计算失败则返回None
    """
    try:
        hash_md5 = hashlib.md5()
        # 分块读取文件以处理大文件
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except OSError:
        return None


def read_json_file(file_path: str) -> Optional[Dict]:
    """读取JSON文件
    
    参数:
        file_path: JSON文件路径
    
    返回:
        JSON数据（字典），如果读取失败则返回None
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return None


def write_json_file(file_path: str, data: Dict, indent: int = 4) -> bool:
    """写入JSON文件
    
    参数:
        file_path: JSON文件路径
        data: 要写入的数据（字典）
        indent: 缩进空格数
    
    返回:
        是否写入成功
    """
    try:
        # 确保目录存在
        directory = os.path.dirname(file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=indent)
        return True
    except OSError:
        return False


def read_text_file(file_path: str) -> Optional[str]:
    """读取文本文件
    
    参数:
        file_path: 文本文件路径
    
    返回:
        文件内容（字符串），如果读取失败则返回None
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except OSError:
        return None


def write_text_file(file_path: str, content: str) -> bool:
    """写入文本文件
    
    参数:
        file_path: 文本文件路径
        content: 要写入的内容
    
    返回:
        是否写入成功
    """
    try:
        # 确保目录存在
        directory = os.path.dirname(file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    except OSError:
        return False


def ensure_directory_exists(directory_path: str) -> bool:
    """确保目录存在
    
    参数:
        directory_path: 目录路径
    
    返回:
        是否目录存在或创建成功
    """
    try:
        if not os.path.exists(directory_path):
            os.makedirs(directory_path)
        return True
    except OSError:
        return False


def get_files_in_directory(directory_path: str, extensions: Optional[List[str]] = None, recursive: bool = False) -> List[str]:
    """获取目录中的文件列表
    
    参数:
        directory_path: 目录路径
        extensions: 文件扩展名列表（不包含点号），如果为None则返回所有文件
        recursive: 是否递归获取子目录中的文件
    
    返回:
        文件路径列表
    """
    file_paths = []
    
    try:
        if recursive:
            # 递归获取所有文件
            for root, _, files in os.walk(directory_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    # 检查文件扩展名
                    if extensions:
                        file_ext = get_file_extension(file_path)
                        if file_ext in extensions:
                            file_paths.append(file_path)
                    else:
                        file_paths.append(file_path)
        else:
            # 只获取当前目录中的文件
            for file in os.listdir(directory_path):
                file_path = os.path.join(directory_path, file)
                # 确保是文件而不是目录
                if os.path.isfile(file_path):
                    # 检查文件扩展名
                    if extensions:
                        file_ext = get_file_extension(file_path)
                        if file_ext in extensions:
                            file_paths.append(file_path)
                    else:
                        file_paths.append(file_path)
        
    except OSError:
        pass
    
    return file_paths


def format_size(size_bytes: int) -> str:
    """格式化文件大小
    
    参数:
        size_bytes: 文件大小（字节）
    
    返回:
        格式化后的大小字符串（如"1.2 MB"）
    """
    # 定义单位
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    
    # 初始化单位索引
    unit_index = 0
    
    # 转换为合适的单位
    size = float(size_bytes)
    while size >= 1024 and unit_index < len(units) - 1:
        size /= 1024
        unit_index += 1
    
    # 格式化输出
    if unit_index == 0:
        # 字节，不需要小数
        return f"{int(size)} {units[unit_index]}"
    else:
        # 其他单位，保留一位小数
        return f"{size:.1f} {units[unit_index]}"


def format_time(timestamp: Union[str, float, int], format_str: str = "%Y-%m-%d %H:%M:%S") -> Optional[str]:
    """格式化时间
    
    参数:
        timestamp: 时间戳或ISO格式时间字符串
        format_str: 输出格式
    
    返回:
        格式化后的时间字符串，如果解析失败则返回None
    """
    try:
        if isinstance(timestamp, (int, float)):
            # 如果是时间戳
            dt = datetime.datetime.fromtimestamp(timestamp)
        elif isinstance(timestamp, str):
            # 如果是ISO格式字符串
            dt = datetime.datetime.fromisoformat(timestamp)
        else:
            return None
        
        # 格式化时间
        return dt.strftime(format_str)
    except (ValueError, TypeError):
        return None


def is_image_file(file_path: str) -> bool:
    """判断文件是否为图像文件
    
    参数:
        file_path: 文件路径
    
    返回:
        是否为图像文件
    """
    # 常见的图像文件扩展名
    image_extensions = ['jpg', 'jpeg', 'png', 'gif', 'bmp', 'tiff', 'webp', 'svg']
    
    # 获取文件扩展名并检查
    file_ext = get_file_extension(file_path)
    return file_ext in image_extensions


def resize_image_to_fit(image_path: str, max_width: int, max_height: int, output_path: str) -> bool:
    """调整图像大小以适应指定的最大宽度和高度
    
    参数:
        image_path: 源图像路径
        max_width: 最大宽度
        max_height: 最大高度
        output_path: 输出图像路径
    
    返回:
        是否调整成功
    """
    try:
        from PIL import Image
        
        # 打开图像
        with Image.open(image_path) as img:
            # 计算调整后的尺寸
            width, height = img.size
            
            # 计算缩放比例
            scale = min(max_width / width, max_height / height)
            
            # 如果不需要缩放，直接复制文件
            if scale >= 1:
                img.save(output_path)
                return True
            
            # 计算新尺寸
            new_width = int(width * scale)
            new_height = int(height * scale)
            
            # 调整图像大小
            resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # 保存调整后的图像
            resized_img.save(output_path)
            
        return True
    except Exception as e:
        logger.error(f"调整图像大小失败: {str(e)}")
        return False


def convert_bytes_to_hex(byte_data: bytes) -> str:
    """将字节数据转换为十六进制字符串
    
    参数:
        byte_data: 字节数据
    
    返回:
        十六进制字符串
    """
    return byte_data.hex()


def convert_hex_to_bytes(hex_str: str) -> bytes:
    """将十六进制字符串转换为字节数据
    
    参数:
        hex_str: 十六进制字符串
    
    返回:
        字节数据
    """
    return bytes.fromhex(hex_str)


def run_command(command: List[str], cwd: Optional[str] = None, timeout: Optional[int] = None) -> Tuple[bool, str]:
    """运行外部命令
    
    参数:
        command: 命令和参数列表
        cwd: 工作目录
        timeout: 超时时间（秒）
    
    返回:
        (是否成功, 输出或错误信息)
    """
    try:
        # 运行命令
        result = subprocess.run(
            command,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=timeout
        )
        
        # 检查返回码
        if result.returncode == 0:
            return True, result.stdout
        else:
            return False, result.stderr
    except subprocess.TimeoutExpired:
        return False, f"命令执行超时 (超过{timeout}秒)"
    except Exception as e:
        return False, f"命令执行失败: {str(e)}"


def open_file_with_default_app(file_path: str) -> bool:
    """使用默认应用程序打开文件
    
    参数:
        file_path: 文件路径
    
    返回:
        是否打开成功
    """
    try:
        if platform.system() == 'Windows':
            # Windows系统
            os.startfile(file_path)
        elif platform.system() == 'Darwin':
            # macOS系统
            subprocess.run(['open', file_path])
        else:
            # Linux/Unix系统
            subprocess.run(['xdg-open', file_path])
        return True
    except Exception as e:
        logger.error(f"打开文件失败: {str(e)}")
        return False


def open_directory_with_default_app(directory_path: str) -> bool:
    """使用默认应用程序打开目录
    
    参数:
        directory_path: 目录路径
    
    返回:
        是否打开成功
    """
    return open_file_with_default_app(directory_path)


def get_platform_info() -> Dict[str, str]:
    """获取当前平台信息
    
    返回:
        平台信息字典
    """
    return {
        'system': platform.system(),
        'release': platform.release(),
        'version': platform.version(),
        'machine': platform.machine(),
        'processor': platform.processor(),
        'python_version': platform.python_version()
    }


def get_module_version(module_name: str) -> Optional[str]:
    """获取Python模块版本
    
    参数:
        module_name: 模块名称
    
    返回:
        版本字符串，如果模块不存在则返回None
    """
    try:
        module = __import__(module_name)
        return getattr(module, '__version__', None)
    except ImportError:
        return None


def is_python_version_at_least(major: int, minor: int = 0, patch: int = 0) -> bool:
    """检查当前Python版本是否至少为指定版本
    
    参数:
        major: 主版本号
        minor: 次版本号
        patch: 修订号
    
    返回:
        是否满足版本要求
    """
    current_version = tuple(map(int, platform.python_version_tuple()))
    required_version = (major, minor, patch)
    return current_version >= required_version


def timeit(func):
    """装饰器：测量函数执行时间
    
    参数:
        func: 要测量的函数
    
    返回:
        包装后的函数
    """
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        logger.info(f"函数 '{func.__name__}' 执行时间: {end_time - start_time:.4f} 秒")
        return result
    return wrapper


def retry(max_attempts: int = 3, delay: float = 1.0, exceptions: tuple = (Exception,)):
    """装饰器：在遇到异常时重试函数
    
    参数:
        max_attempts: 最大尝试次数
        delay: 重试间隔（秒）
        exceptions: 需要重试的异常类型
    
    返回:
        包装后的函数
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            attempts = 0
            last_exception = None
            
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempts += 1
                    last_exception = e
                    
                    if attempts < max_attempts:
                        logger.warning(f"函数 '{func.__name__}' 尝试 {attempts} 失败: {str(e)}，{delay} 秒后重试...")
                        time.sleep(delay)
                    else:
                        logger.error(f"函数 '{func.__name__}' 尝试 {max_attempts} 次后失败: {str(e)}")
            
            # 如果所有尝试都失败，抛出最后一个异常
            raise last_exception
            
        return wrapper
    return decorator


def sanitize_filename(filename: str) -> str:
    """清理文件名，移除或替换非法字符
    
    参数:
        filename: 原始文件名
    
    返回:
        清理后的文件名
    """
    # 根据操作系统确定非法字符
    if platform.system() == 'Windows':
        # Windows系统非法字符
        illegal_chars = '<>"|?*:\/
    else:
        # Unix/Linux/Mac系统非法字符
        illegal_chars = '/'  # 在Unix系统中，只有/是非法的
    
    # 替换非法字符为下划线
    for char in illegal_chars:
        filename = filename.replace(char, '_')
    
    # 移除前导和尾随空格
    filename = filename.strip()
    
    # 如果文件名过长，截断
    max_length = 255  # 大多数文件系统的文件名最大长度
    if len(filename) > max_length:
        name, ext = os.path.splitext(filename)
        # 保留扩展名，截断主文件名
        name = name[:max_length - len(ext)]
        filename = name + ext
    
    return filename


def create_unique_filename(directory: str, filename: str) -> str:
    """创建唯一的文件名，如果文件已存在则添加数字后缀
    
    参数:
        directory: 目录路径
        filename: 原始文件名
    
    返回:
        唯一的文件名（包含目录路径）
    """
    # 清理文件名
    filename = sanitize_filename(filename)
    
    # 分离文件名和扩展名
    name, ext = os.path.splitext(filename)
    
    # 构建完整路径
    counter = 1
    unique_path = os.path.join(directory, filename)
    
    # 检查文件是否已存在，如果存在则添加数字后缀
    while os.path.exists(unique_path):
        unique_filename = f"{name}_{counter}{ext}"
        unique_path = os.path.join(directory, unique_filename)
        counter += 1
    
    return unique_path


def bytes_to_human_readable(byte_count: int) -> str:
    """将字节数转换为人类可读的格式
    
    参数:
        byte_count: 字节数
    
    返回:
        人类可读的大小字符串
    """
    # 定义单位
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if byte_count < 1024.0:
            return f"{byte_count:.1f} {unit}"
        byte_count /= 1024.0
    return f"{byte_count:.1f} PB"


def get_relative_path(path: str, base: str) -> str:
    """获取相对于base的路径
    
    参数:
        path: 目标路径
        base: 基准路径
    
    返回:
        相对路径
    """
    try:
        return os.path.relpath(path, base)
    except ValueError:
        # 如果路径不在同一驱动器（Windows），返回原始路径
        return path


def safe_remove_file(file_path: str) -> bool:
    """安全删除文件
    
    参数:
        file_path: 文件路径
    
    返回:
        是否删除成功
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
        return True
    except OSError:
        return False


def safe_remove_directory(directory_path: str, recursive: bool = False) -> bool:
    """安全删除目录
    
    参数:
        directory_path: 目录路径
        recursive: 是否递归删除（删除目录及其内容）
    
    返回:
        是否删除成功
    """
    try:
        if os.path.exists(directory_path):
            if recursive:
                # 递归删除目录及其内容
                import shutil
                shutil.rmtree(directory_path)
            else:
                # 只删除空目录
                os.rmdir(directory_path)
        return True
    except OSError:
        return False


def copy_file(source_path: str, destination_path: str) -> bool:
    """复制文件
    
    参数:
        source_path: 源文件路径
        destination_path: 目标文件路径
    
    返回:
        是否复制成功
    """
    try:
        # 确保目标目录存在
        destination_dir = os.path.dirname(destination_path)
        if destination_dir and not os.path.exists(destination_dir):
            os.makedirs(destination_dir)
        
        # 复制文件
        import shutil
        shutil.copy2(source_path, destination_path)
        return True
    except OSError:
        return False


def move_file(source_path: str, destination_path: str) -> bool:
    """移动文件
    
    参数:
        source_path: 源文件路径
        destination_path: 目标文件路径
    
    返回:
        是否移动成功
    """
    try:
        # 确保目标目录存在
        destination_dir = os.path.dirname(destination_path)
        if destination_dir and not os.path.exists(destination_dir):
            os.makedirs(destination_dir)
        
        # 移动文件
        import shutil
        shutil.move(source_path, destination_path)
        return True
    except OSError:
        return False


def get_common_file_type_icons() -> Dict[str, str]:
    """获取常见文件类型的图标（Unicode字符）
    
    返回:
        文件类型到图标的映射字典
    """
    return {
        # 图片文件
        'jpg': '🖼️',
        'jpeg': '🖼️',
        'png': '🖼️',
        'gif': '🖼️',
        'bmp': '🖼️',
        'tiff': '🖼️',
        'webp': '🖼️',
        
        # 文档文件
        'txt': '📄',
        'doc': '📃',
        'docx': '📃',
        'pdf': '📄',
        'xls': '📊',
        'xlsx': '📊',
        'ppt': '📑',
        'pptx': '📑',
        
        # 代码文件
        'py': '🐍',
        'js': '📝',
        'html': '🌐',
        'css': '🎨',
        'java': '☕',
        'c': '🔧',
        'cpp': '🔧',
        'cs': '🔧',
        'php': '🐘',
        'rb': '🐶',
        
        # 音频文件
        'mp3': '🎵',
        'wav': '🎵',
        'ogg': '🎵',
        'flac': '🎵',
        
        # 视频文件
        'mp4': '🎬',
        'avi': '🎬',
        'mov': '🎬',
        'mkv': '🎬',
        
        # 压缩文件
        'zip': '🗜️',
        'rar': '🗜️',
        '7z': '🗜️',
        'tar': '🗜️',
        'gz': '🗜️',
        
        # 目录
        'directory': '📁',
        
        # 其他文件
        'default': '📄'
    }


def get_file_icon(file_path: str) -> str:
    """获取文件的图标（Unicode字符）
    
    参数:
        file_path: 文件路径
    
    返回:
        图标字符
    """
    if os.path.isdir(file_path):
        return get_common_file_type_icons()['directory']
    
    # 获取文件扩展名
    ext = get_file_extension(file_path)
    
    # 返回对应的图标，如果没有则返回默认图标
    return get_common_file_type_icons().get(ext, get_common_file_type_icons()['default'])


def normalize_path(path: str) -> str:
    """规范化路径（处理相对路径、~符号等）
    
    参数:
        path: 原始路径
    
    返回:
        规范化后的路径
    """
    # 展开~符号
    if path.startswith('~'):
        path = os.path.expanduser(path)
    
    # 规范化路径
    return os.path.normpath(path)


def are_paths_equal(path1: str, path2: str) -> bool:
    """比较两个路径是否相等
    
    参数:
        path1: 第一个路径
        path2: 第二个路径
    
    返回:
        是否相等
    """
    # 规范化路径后比较
    try:
        return os.path.normpath(os.path.abspath(path1)) == os.path.normpath(os.path.abspath(path2))
    except OSError:
        # 如果路径无法解析，直接比较字符串
        return path1 == path2


def get_parent_directory(path: str) -> str:
    """获取父目录
    
    参数:
        path: 路径
    
    返回:
        父目录路径
    """
    return os.path.dirname(path)


def get_current_directory() -> str:
    """获取当前工作目录
    
    返回:
        当前工作目录路径
    """
    return os.getcwd()


def set_current_directory(path: str) -> bool:
    """设置当前工作目录
    
    参数:
        path: 新的工作目录路径
    
    返回:
        是否设置成功
    """
    try:
        os.chdir(path)
        return True
    except OSError:
        return False


def get_script_directory() -> str:
    """获取当前脚本的目录
    
    返回:
        当前脚本的目录路径
    """
    # 获取当前脚本的绝对路径
    script_path = os.path.abspath(sys.argv[0])
    
    # 获取脚本所在目录
    return os.path.dirname(script_path)


def log_exception(exc: Exception, message: str = "发生异常") -> None:
    """记录异常信息
    
    参数:
        exc: 异常对象
        message: 附加消息
    """
    import traceback
    logger.error(f"{message}: {str(exc)}")
    logger.error(traceback.format_exc())


def parse_json_string(json_str: str) -> Optional[Dict]:
    """解析JSON字符串
    
    参数:
        json_str: JSON字符串
    
    返回:
        解析后的数据（字典），如果解析失败则返回None
    """
    try:
        return json.loads(json_str)
    except json.JSONDecodeError:
        return None


def format_json_string(data: Dict, indent: int = 4) -> str:
    """格式化JSON字符串
    
    参数:
        data: 要格式化的数据（字典）
        indent: 缩进空格数
    
    返回:
        格式化后的JSON字符串
    """
    return json.dumps(data, ensure_ascii=False, indent=indent)


def is_valid_email(email: str) -> bool:
    """检查电子邮件地址是否有效
    
    参数:
        email: 电子邮件地址
    
    返回:
        是否有效
    """
    import re
    # 简单的电子邮件正则表达式
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(email_regex, email) is not None


def is_valid_url(url: str) -> bool:
    """检查URL是否有效
    
    参数:
        url: URL
    
    返回:
        是否有效
    """
    import re
    # 简单的URL正则表达式
    url_regex = r"^(https?:\/\/)?([\da-z.-]+)\.([a-z.]{2,6})([\/\w .-]*)*\/?$"
    return re.match(url_regex, url) is not None


def split_list(lst: List, chunk_size: int) -> List[List]:
    """将列表分割成多个指定大小的子列表
    
    参数:
        lst: 原始列表
        chunk_size: 每个子列表的大小
    
    返回:
        子列表的列表
    """
    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]


def flatten_list(nested_list: List) -> List:
    """将嵌套列表展平
    
    参数:
        nested_list: 嵌套列表
    
    返回:
        展平后的列表
    """
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


def remove_duplicates(lst: List) -> List:
    """移除列表中的重复元素
    
    参数:
        lst: 原始列表
    
    返回:
        无重复元素的列表
    """
    # 使用集合去重，保持原始顺序
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def count_items(lst: List) -> Dict[Any, int]:
    """统计列表中各元素出现的次数
    
    参数:
        lst: 原始列表
    
    返回:
        元素到次数的映射字典
    """
    counts = {}
    for item in lst:
        counts[item] = counts.get(item, 0) + 1
    return counts


def find_common_elements(lst1: List, lst2: List) -> List:
    """查找两个列表的共同元素
    
    参数:
        lst1: 第一个列表
        lst2: 第二个列表
    
    返回:
        共同元素的列表
    """
    # 使用集合运算
    return list(set(lst1) & set(lst2))


def find_different_elements(lst1: List, lst2: List) -> Tuple[List, List]:
    """查找两个列表的不同元素
    
    参数:
        lst1: 第一个列表
        lst2: 第二个列表
    
    返回:
        (lst1中有但lst2中没有的元素列表, lst2中有但lst1中没有的元素列表)
    """
    # 使用集合运算
    set1 = set(lst1)
    set2 = set(lst2)
    
    return list(set1 - set2), list(set2 - set1)


def format_number(number: Union[int, float], decimal_places: int = 0) -> str:
    """格式化数字（添加千位分隔符）
    
    参数:
        number: 数字
        decimal_places: 小数位数
    
    返回:
        格式化后的数字字符串
    """
    # 检查参数类型
    if not isinstance(number, (int, float)):
        return str(number)
    
    # 构建格式字符串
    format_str = f",.{decimal_places}f"
    
    # 格式化数字
    return f"{number:{format_str}}".rstrip('0').rstrip('.') if '.' in format_str else f"{number:{format_str}}"


def format_percentage(value: float, decimal_places: int = 1) -> str:
    """格式化百分比
    
    参数:
        value: 百分比值（如0.1表示10%）
        decimal_places: 小数位数
    
    返回:
        格式化后的百分比字符串
    """
    # 检查参数类型
    if not isinstance(value, (int, float)):
        return str(value)
    
    # 计算百分比并格式化
    percentage = value * 100
    format_str = f",.{decimal_places}f"
    
    return f"{percentage:{format_str}}%"


def truncate_string(string: str, max_length: int, suffix: str = "...") -> str:
    """截断字符串到指定长度
    
    参数:
        string: 原始字符串
        max_length: 最大长度
        suffix: 截断后的后缀
    
    返回:
        截断后的字符串
    """
    if len(string) <= max_length:
        return string
    
    # 确保后缀不会导致字符串过短
    if max_length <= len(suffix):
        return suffix[:max_length]
    
    # 截断字符串并添加后缀
    return string[:max_length - len(suffix)] + suffix


def sanitize_string_for_filename(string: str, max_length: int = 100) -> str:
    """将字符串清理为可用作文件名的形式
    
    参数:
        string: 原始字符串
        max_length: 最大长度
    
    返回:
        清理后的字符串
    """
    # 替换非字母数字字符为下划线
    import re
    sanitized = re.sub(r'[^a-zA-Z0-9]', '_', string)
    
    # 移除连续的下划线
    sanitized = re.sub(r'_+', '_', sanitized)
    
    # 移除前导和尾随的下划线
    sanitized = sanitized.strip('_')
    
    # 截断到最大长度
    if len(sanitized) > max_length:
        sanitized = sanitized[:max_length]
    
    # 如果结果为空，返回默认值
    if not sanitized:
        sanitized = "file"
    
    return sanitized


def format_duration(seconds: float) -> str:
    """格式化持续时间
    
    参数:
        seconds: 秒数
    
    返回:
        格式化后的持续时间字符串（如"1h 23m 45s"）
    """
    # 计算小时、分钟和秒
    hours, remainder = divmod(int(seconds), 3600)
    minutes, seconds = divmod(remainder, 60)
    
    # 构建结果字符串
    parts = []
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if seconds > 0 or not parts:
        parts.append(f"{seconds}s")
    
    return " ".join(parts)


def get_random_string(length: int = 10, use_digits: bool = True, use_uppercase: bool = True) -> str:
    """生成随机字符串
    
    参数:
        length: 字符串长度
        use_digits: 是否包含数字
        use_uppercase: 是否包含大写字母
    
    返回:
        随机字符串
    """
    import random
    import string
    
    # 构建字符集
    chars = string.ascii_lowercase
    if use_digits:
        chars += string.digits
    if use_uppercase:
        chars += string.ascii_uppercase
    
    # 生成随机字符串
    return ''.join(random.choice(chars) for _ in range(length))


def get_timestamp() -> str:
    """获取当前时间戳字符串
    
    返回:
        时间戳字符串（如"20230520_123456"）
    """
    return datetime.datetime.now().strftime("%Y%m%d_%H%M%S")


def get_date_string(format_str: str = "%Y-%m-%d") -> str:
    """获取当前日期字符串
    
    参数:
        format_str: 日期格式
    
    返回:
        日期字符串
    """
    return datetime.datetime.now().strftime(format_str)


def convert_dict_to_tuple_list(data_dict: Dict) -> List[Tuple[str, Any]]:
    """将字典转换为(键, 值)元组列表
    
    参数:
        data_dict: 字典
    
    返回:
        元组列表
    """
    return [(key, value) for key, value in data_dict.items()]


def convert_tuple_list_to_dict(tuples_list: List[Tuple[str, Any]]) -> Dict:
    """将(键, 值)元组列表转换为字典
    
    参数:
        tuples_list: 元组列表
    
    返回:
        字典
    """
    return {key: value for key, value in tuples_list}


def sort_dict_by_key(data_dict: Dict, reverse: bool = False) -> Dict:
    """按键排序字典
    
    参数:
        data_dict: 字典
        reverse: 是否降序排序
    
    返回:
        排序后的字典
    """
    return dict(sorted(data_dict.items(), key=lambda item: item[0], reverse=reverse))


def sort_dict_by_value(data_dict: Dict, reverse: bool = False) -> Dict:
    """按值排序字典
    
    参数:
        data_dict: 字典
        reverse: 是否降序排序
    
    返回:
        排序后的字典
    """
    return dict(sorted(data_dict.items(), key=lambda item: item[1], reverse=reverse))


def filter_dict_by_key(data_dict: Dict, include_keys: Optional[List[str]] = None, exclude_keys: Optional[List[str]] = None) -> Dict:
    """根据键过滤字典
    
    参数:
        data_dict: 字典
        include_keys: 要包含的键列表
        exclude_keys: 要排除的键列表
    
    返回:
        过滤后的字典
    """
    if include_keys:
        # 只包含指定的键
        return {key: value for key, value in data_dict.items() if key in include_keys}
    elif exclude_keys:
        # 排除指定的键
        return {key: value for key, value in data_dict.items() if key not in exclude_keys}
    else:
        # 如果没有指定过滤条件，返回原始字典
        return data_dict


def merge_dicts(*dicts: Dict) -> Dict:
    """合并多个字典
    
    参数:
        *dicts: 要合并的字典
    
    返回:
        合并后的字典
    """
    result = {}
    for d in dicts:
        result.update(d)
    return result


def deep_merge_dicts(dict1: Dict, dict2: Dict) -> Dict:
    """深度合并两个字典
    
    参数:
        dict1: 第一个字典
        dict2: 第二个字典
    
    返回:
        深度合并后的字典
    """
    result = dict1.copy()
    
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            # 如果两个值都是字典，递归合并
            result[key] = deep_merge_dicts(result[key], value)
        else:
            # 否则，使用dict2的值覆盖dict1的值
            result[key] = value
    
    return result


def validate_dict_structure(data_dict: Dict, required_keys: List[str], optional_keys: Optional[List[str]] = None) -> Tuple[bool, List[str]]:
    """验证字典结构是否符合要求
    
    参数:
        data_dict: 要验证的字典
        required_keys: 必需的键列表
        optional_keys: 可选的键列表
    
    返回:
        (是否有效, 错误消息列表)
    """
    errors = []
    
    # 检查是否是字典
    if not isinstance(data_dict, dict):
        errors.append("数据不是字典类型")
        return False, errors
    
    # 检查必需的键
    for key in required_keys:
        if key not in data_dict:
            errors.append(f"缺少必需的键: {key}")
    
    # 检查可选的键（如果指定了）
    if optional_keys:
        all_allowed_keys = required_keys + optional_keys
        for key in data_dict:
            if key not in all_allowed_keys:
                errors.append(f"存在不允许的键: {key}")
    
    # 返回结果
    return len(errors) == 0, errors

if __name__ == "__main__":
    # 测试工具函数
    print("工具函数测试:")
    
    # 测试文件相关函数
    current_dir = get_current_directory()
    print(f"当前目录: {current_dir}")
    
    # 测试格式化函数
    test_size = 1024 * 1024  # 1MB
    print(f"格式化大小 {test_size} 字节: {format_size(test_size)}")
    
    # 测试时间相关函数
    current_time = get_timestamp()
    print(f"当前时间戳: {current_time}")
    
    # 测试字符串处理函数
    test_string = "这是一个很长的字符串，我们需要将其截断以适应显示区域"
    max_length = 20
    print(f"截断字符串 '{test_string}' 到 {max_length} 个字符: {truncate_string(test_string, max_length)}")
    
    # 测试列表处理函数
    test_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    chunk_size = 3
    print(f"将列表 {test_list} 分割成大小为 {chunk_size} 的子列表: {split_list(test_list, chunk_size)}")
    
    # 测试字典处理函数
    test_dict = {"b": 2, "a": 1, "c": 3}
    print(f"按键排序字典 {test_dict}: {sort_dict_by_key(test_dict)}")
    
    # 测试随机字符串生成
    random_str = get_random_string()
    print(f"生成的随机字符串: {random_str}")
    
    print("工具函数测试完成！")