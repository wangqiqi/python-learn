#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""智能相册系统 - 环境设置和快速启动脚本

该脚本用于帮助用户快速设置智能相册系统的运行环境并启动系统。
功能包括：
1. 检查Python环境
2. 安装所需依赖
3. 生成示例照片
4. 启动智能相册系统
"""

import os
import sys
import subprocess
import platform
import time
import shutil

# 检查是否以管理员/root权限运行
def check_admin权限():
    """检查是否以管理员/root权限运行"""
    if platform.system() == "Windows":
        try:
            # 尝试获取Windows管理员权限
            import ctypes
            is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
        except:
            is_admin = False
    else:
        # Linux/Mac系统检查是否为root用户
        is_admin = os.geteuid() == 0
    
    return is_admin

# 安装依赖
def install_dependencies():
    """安装项目所需的依赖包"""
    print("正在安装项目依赖...")
    
    # 检查requirements.txt文件是否存在
    if not os.path.exists("requirements.txt"):
        print("错误：requirements.txt文件不存在！")
        return False
    
    # 使用pip安装依赖
    try:
        # 检查pip是否可用
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "--version"])
        except subprocess.CalledProcessError:
            print("pip未找到，尝试安装pip...")
            try:
                from ensurepip import bootstrap
                bootstrap()
                print("pip安装成功！")
            except Exception as e:
                print(f"安装pip失败: {e}")
                return False
        
        # 升级pip（可选）
        print("正在升级pip...")
        subprocess.call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        
        # 先安装基础依赖
        print("正在安装基础依赖包...")
        basic_packages = ["Pillow>=9.0.0", "numpy>=1.22.0"]
        for package in basic_packages:
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            except Exception as e:
                print(f"安装{package}失败: {e}")
                # 尝试使用较低版本
                if "Pillow" in package:
                    print(f"尝试安装较低版本的{package.split('>=')[0]}...")
                    subprocess.call([sys.executable, "-m", "pip", "install", package.split('>=')[0]])
        
        # 安装face_recognition依赖的特殊处理
        print("正在安装face_recognition相关依赖...")
        # 先安装dlib（face_recognition的依赖）
        try:
            if platform.system() == "Windows":
                # Windows上尝试安装预编译的dlib
                print("Windows系统：尝试安装dlib...")
                # 先尝试直接安装
                subprocess.check_call([sys.executable, "-m", "pip", "install", "dlib"])
            else:
                # Linux/Mac上直接安装
                subprocess.check_call([sys.executable, "-m", "pip", "install", "dlib"])
        except Exception as e:
            print(f"直接安装dlib失败: {e}")
            print("跳过dlib的直接安装，稍后通过face_recognition一并安装...")
        
        # 安装剩余依赖
        print("正在安装剩余依赖包...")
        with open("requirements.txt", "r") as f:
            requirements = f.read().splitlines()
            
        # 过滤掉空行和重复的Pillow
        filtered_requirements = []
        installed_packages = set()
        for req in requirements:
            req = req.strip()
            if req and not req.startswith('#'):
                package_name = req.split('>=')[0].split('==')[0].strip()
                if package_name not in installed_packages:
                    filtered_requirements.append(req)
                    installed_packages.add(package_name)
        
        # 安装所有过滤后的依赖
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", *filtered_requirements
            ])
        except Exception as e:
            print(f"批量安装依赖失败，尝试逐个安装...")
            success_count = 0
            fail_count = 0
            
            for req in filtered_requirements:
                try:
                    subprocess.check_call([sys.executable, "-m", "pip", "install", req])
                    success_count += 1
                except Exception as e:
                    print(f"安装{req}失败: {e}")
                    fail_count += 1
            
            print(f"依赖安装完成：成功{success_count}个，失败{fail_count}个")
            
            # 如果face_recognition安装失败，提供替代方案
            if fail_count > 0:
                for req in filtered_requirements:
                    if "face_recognition" in req:
                        print("\nface_recognition库安装失败，提供以下替代方案：")
                        print("1. 尝试使用较低版本的face_recognition")
                        print("2. 使用OpenCV自带的人脸识别功能替代")
                        print("3. 跳过人脸识别功能，继续使用其他功能")
                        
                        # 自动修改配置文件，禁用人脸识别功能
                        try:
                            if os.path.exists("config.py"):
                                with open("config.py", "r") as f:
                                    config_content = f.read()
                                
                                # 添加禁用人脸识别的配置
                                if "# 禁用人脸识别功能" not in config_content:
                                    config_content += "\n\n# 禁用人脸识别功能（因依赖安装失败）\nDISABLE_FACE_RECOGNITION = True\n"
                                    with open("config.py", "w") as f:
                                        f.write(config_content)
                                    print("已自动修改配置文件，禁用人脸识别功能。")
                        except Exception as e:
                            print(f"修改配置文件失败: {e}")
        
        print("依赖安装过程完成！")
        return True
    except Exception as e:
        print(f"安装依赖过程中发生错误: {e}")
        print("\n请尝试手动安装依赖：")
        print(f"{sys.executable} -m pip install -r requirements.txt")
        
        # 特殊处理face_recognition库的安装提示
        print("\n注意：face_recognition库可能需要额外的系统依赖：")
        if platform.system() == "Windows":
            print("  - Windows用户：建议从 https://www.lfd.uci.edu/~gohlke/pythonlibs/#dlib 下载预编译的dlib库")
            print("    例如：pip install dlib-19.22.99-cp39-cp39-win_amd64.whl")
            print("    然后再安装face_recognition: pip install face_recognition")
        elif platform.system() == "Linux":
            print("  - Linux用户：请先安装系统依赖：sudo apt-get install build-essential cmake libopenblas-dev liblapack-dev libjpeg-dev")
        elif platform.system() == "Darwin":  # macOS
            print("  - macOS用户：请先安装Homebrew，然后运行：brew install cmake")
        
        return False

# 生成示例照片
def generate_sample_photos():
    """生成示例照片"""
    print("\n正在生成示例照片...")
    
    # 检查sample_photos目录是否存在，不存在则创建
    sample_dir = "sample_photos"
    if not os.path.exists(sample_dir):
        os.makedirs(sample_dir)
    
    # 检查generate_sample_photos.py文件是否存在
    if not os.path.exists("generate_sample_photos.py"):
        print("警告：generate_sample_photos.py文件不存在，将创建简单的示例照片。")
        create_simple_sample_photos(sample_dir)
        return True
    
    try:
        # 先检查PIL模块是否可用
        try:
            from PIL import Image, ImageDraw
            print("PIL模块已成功加载。")
        except ImportError:
            print("PIL模块不可用，尝试创建简单的示例照片...")
            create_simple_sample_photos(sample_dir)
            return True
            
        subprocess.check_call([sys.executable, "generate_sample_photos.py"])
        print("示例照片生成成功！")
        return True
    except subprocess.CalledProcessError as e:
        print(f"生成示例照片失败: {e}")
        print("尝试创建简单的示例照片...")
        create_simple_sample_photos(sample_dir)
        return True
    except Exception as e:
        print(f"生成示例照片时发生错误: {e}")
        print("尝试创建简单的示例照片...")
        create_simple_sample_photos(sample_dir)
        return True

def create_simple_sample_photos(sample_dir):
    """创建简单的示例照片（当复杂生成失败时使用）"""
    try:
        # 尝试使用PIL创建简单的彩色方块照片
        from PIL import Image, ImageDraw
        
        # 定义几种简单的照片类型
        photo_types = [
            ("风景", [(255, 0, 0), (0, 255, 0), (0, 0, 255)]),  # 红、绿、蓝渐变
            ("人物", [(255, 200, 180), (255, 255, 255), (200, 200, 200)]),  # 肤色、白色、灰色
            ("城市", [(0, 0, 0), (50, 50, 50), (255, 255, 255)]),  # 黑色、灰色、白色
            ("动物", [(150, 75, 0), (255, 255, 255), (0, 128, 0)]),  # 棕色、白色、绿色
            ("食物", [(255, 0, 0), (255, 165, 0), (255, 255, 0)])  # 红色、橙色、黄色
        ]
        
        # 创建10张简单的示例照片
        for i in range(10):
            # 选择照片类型和颜色
            photo_type, colors = photo_types[i % len(photo_types)]
            
            # 创建图像
            width, height = 800, 600
            image = Image.new('RGB', (width, height), color='white')
            draw = ImageDraw.Draw(image)
            
            # 绘制渐变背景
            for y in range(height):
                # 简单的三色渐变
                if y < height / 3:
                    color = colors[0]
                elif y < height * 2 / 3:
                    color = colors[1]
                else:
                    color = colors[2]
                draw.line([(0, y), (width, y)], fill=color)
            
            # 添加文字标签
            try:
                draw.text((width // 2 - 50, height // 2 - 10), f"{photo_type}示例", fill=(0, 0, 0))
            except:
                pass
            
            # 保存照片
            file_name = f"sample_{photo_type}_{i+1:02d}.jpg"
            file_path = os.path.join(sample_dir, file_name)
            image.save(file_path, 'JPEG', quality=95)
            
        print(f"已创建{len(photo_types)}张简单的示例照片到{sample_dir}目录。")
    except Exception as e:
        print(f"创建简单示例照片也失败: {e}")
        print("您可以手动添加一些照片到sample_photos目录来测试系统功能。")

# 启动智能相册系统
def start_photo_system():
    """启动智能相册系统"""
    print("\n正在启动智能相册系统...")
    
    # 检查main.py文件是否存在
    if not os.path.exists("main.py"):
        print("错误：main.py文件不存在，无法启动系统！")
        return False
    
    try:
        # 使用subprocess启动系统，不阻塞当前脚本
        if platform.system() == "Windows":
            subprocess.Popen([sys.executable, "main.py"], creationflags=subprocess.CREATE_NEW_CONSOLE)
        else:
            subprocess.Popen([sys.executable, "main.py"])
        
        print("智能相册系统已成功启动！")
        return True
    except Exception as e:
        print(f"启动系统失败: {e}")
        print("\n尝试以调试模式启动系统...")
        try:
            subprocess.Popen([sys.executable, "-m", "pdb", "main.py"])
            return True
        except Exception as e2:
            print(f"调试模式启动也失败: {e2}")
            print("您可以尝试手动运行：python main.py")
            return False

# 显示欢迎信息
def show_welcome_message():
    """显示欢迎信息"""
    welcome_text = """\n=======================================================================
欢迎使用 智能相册系统

这是一个基于Python的智能相册管理应用，具有以下功能：
- 照片导入与管理
- 人脸识别与标记
- 智能搜索（按日期、人物、内容等）
- 图像处理与编辑
- 照片分类与组织

本脚本将帮助您快速设置环境并启动系统。
======================================================================="""
    print(welcome_text)

# 显示完成信息
def show_completion_message():
    """显示完成信息"""
    completion_text = """\n=======================================================================
设置完成！

智能相册系统已经启动。您可以：
1. 使用系统的导入功能添加自己的照片
2. 尝试使用人脸识别功能标记照片中的人物
3. 使用搜索功能查找特定照片
4. 体验各种图像处理工具

如果您在使用过程中遇到问题，请查看README.md或快速入门指南.md获取帮助。
======================================================================="""
    print(completion_text)

# 主函数
def main():
    """主函数"""
    # 显示欢迎信息
    show_welcome_message()
    
    # 检查Python版本
    python_version = platform.python_version()
    print(f"\n当前Python版本: {python_version}")
    
    # 建议使用Python 3.7+（face_recognition库的要求）
    major, minor, patch = map(int, python_version.split('.'))
    if major < 3 or (major == 3 and minor < 7):
        print("警告：推荐使用Python 3.7或更高版本以获得最佳体验。")
    
    # 检查是否已有已安装的依赖
    try:
        from PIL import Image
        print("检测到已安装Pillow库。")
        has_basic_deps = True
    except ImportError:
        has_basic_deps = False
    
    # 如果没有基础依赖，默认安装
    if not has_basic_deps:
        print("未检测到基础依赖，建议安装。")
        install_deps = 'y'
    else:
        # 询问用户是否要安装依赖
        install_deps = input("\n是否需要安装/更新项目依赖？(y/n): ").strip().lower() or 'n'
    
    if install_deps == 'y':
        # 安装依赖
        if not install_dependencies():
            # 如果安装依赖失败，询问用户是否继续
            continue_without_deps = input("\n依赖安装失败，是否继续？(y/n): ").strip().lower() or 'n'
            if continue_without_deps != 'y':
                print("程序已退出。")
                return
    
    # 检查sample_photos目录是否已有照片
    sample_dir = "sample_photos"
    has_sample_photos = False
    if os.path.exists(sample_dir):
        photo_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
        for file in os.listdir(sample_dir):
            if any(file.lower().endswith(ext) for ext in photo_extensions):
                has_sample_photos = True
                break
    
    # 如果已有示例照片，询问是否重新生成
    if has_sample_photos:
        generate_photos = input("\n检测到已有示例照片，是否重新生成？(y/n): ").strip().lower() or 'n'
    else:
        generate_photos = input("\n是否需要生成示例照片？(y/n): ").strip().lower() or 'y'
    
    if generate_photos == 'y':
        # 生成示例照片
        generate_sample_photos()
    
    # 询问用户是否要启动系统
    start_system = input("\n是否立即启动智能相册系统？(y/n): ").strip().lower() or 'y'
    if start_system == 'y':
        # 启动系统
        start_photo_system()
        
        # 显示完成信息
        show_completion_message()
    else:
        print("\n您可以稍后通过运行python main.py来启动智能相册系统。")
        print("感谢使用！")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n程序被用户中断。")
    except Exception as e:
        print(f"程序运行出错: {e}")
        import traceback
        traceback.print_exc()
    
    # 等待用户按回车退出
    input("\n按回车键退出...")