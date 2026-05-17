#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
智能相册系统主程序

这是智能相册系统的主入口文件，负责启动应用程序并集成各个功能模块。
"""

import os
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import cv2
import numpy as np
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# 设置matplotlib支持中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]

# 导入项目模块
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from config import Config
from photo_manager import PhotoManager
from image_classifier import ImageClassifier
from search_engine import SearchEngine

class SmartPhotoAlbum:
    """智能相册系统主类"""
    
    def __init__(self, root, face_recognition_installed=True):
        """初始化智能相册系统"""
        # 设置主窗口
        self.root = root
        self.root.title("智能相册系统")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        
        # 初始化配置和模块
        self.config = Config()
        
        # 如果人脸识别库未安装，则自动禁用人脸识别功能
        if not face_recognition_installed:
            self.config.disable_face_recognition = True
        
        self.photo_manager = PhotoManager(self.config)
        
        # 根据配置决定是否初始化人脸识别模块
        self.face_recognizer = None
        if not self.config.disable_face_recognition:
            try:
                from face_recognizer import FaceRecognizer
                self.face_recognizer = FaceRecognizer(self.config)
            except ImportError:
                messagebox.showwarning("警告", "无法导入人脸识别模块，人脸相关功能将被禁用")
                self.config.disable_face_recognition = True
        
        self.image_classifier = ImageClassifier(self.config)
        self.search_engine = SearchEngine(self.config)
        
        # 当前选中的照片
        self.current_photo = None
        
        # 创建用户界面
        self.create_ui()
        
        # 加载现有照片（如果有）
        self.load_photos()
        
    def create_ui(self):
        """创建用户界面"""
        # 创建主布局
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 创建顶部工具栏
        self.create_toolbar()
        
        # 创建左侧导航栏
        self.create_sidebar()
        
        # 创建主内容区
        self.create_content_area()
        
        # 创建底部状态栏
        self.create_statusbar()
    
    def create_toolbar(self):
        """创建顶部工具栏"""
        toolbar = ttk.Frame(self.main_frame, padding="5")
        toolbar.pack(fill=tk.X, side=tk.TOP)
        
        # 导入照片按钮
        import_btn = ttk.Button(toolbar, text="导入照片", command=self.import_photos)
        import_btn.pack(side=tk.LEFT, padx=5)
        
        # 搜索框
        search_frame = ttk.Frame(toolbar)
        search_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        
        ttk.Label(search_frame, text="搜索: ").pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=50)
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        search_entry.bind("<Return>", lambda event: self.search_photos())
        
        # 搜索按钮
        search_btn = ttk.Button(search_frame, text="搜索", command=self.search_photos)
        search_btn.pack(side=tk.LEFT, padx=5)
        
        # 高级搜索按钮
        advanced_search_btn = ttk.Button(toolbar, text="高级搜索", command=self.advanced_search)
        advanced_search_btn.pack(side=tk.LEFT, padx=5)
        
    def create_sidebar(self):
        """创建左侧导航栏"""
        sidebar = ttk.LabelFrame(self.main_frame, text="导航", padding="10")
        sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # 创建标签页控制
        self.nav_notebook = ttk.Notebook(sidebar)
        self.nav_notebook.pack(fill=tk.BOTH, expand=True)
        
        # 分类标签页
        self.category_frame = ttk.Frame(self.nav_notebook)
        self.nav_notebook.add(self.category_frame, text="分类")
        
        # 创建分类树
        self.category_tree = ttk.Treeview(self.category_frame)
        self.category_tree.pack(fill=tk.BOTH, expand=True)
        self.category_tree.heading("#0", text="照片分类")
        
        # 添加默认分类
        self.category_tree.insert("", tk.END, text="所有照片", iid="all_photos")
        self.category_tree.insert("", tk.END, text="最近导入", iid="recent")
        self.category_tree.insert("", tk.END, text="带有人脸的照片", iid="with_faces")
        
        # 绑定分类选择事件
        self.category_tree.bind("<<TreeviewSelect>>", self.on_category_select)
        
        # 人脸标签页
        self.faces_frame = ttk.Frame(self.nav_notebook)
        self.nav_notebook.add(self.faces_frame, text="人脸")
        
        # 标签标签页
        self.tags_frame = ttk.Frame(self.nav_notebook)
        self.nav_notebook.add(self.tags_frame, text="标签")
    
    def create_content_area(self):
        """创建主内容区"""
        content_frame = ttk.Frame(self.main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建标签页控制
        self.content_notebook = ttk.Notebook(content_frame)
        self.content_notebook.pack(fill=tk.BOTH, expand=True)
        
        # 网格视图标签页
        self.grid_view_frame = ttk.Frame(self.content_notebook)
        self.content_notebook.add(self.grid_view_frame, text="网格视图")
        
        # 创建滚动条
        scrollbar = ttk.Scrollbar(self.grid_view_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 创建画布用于显示照片网格
        self.canvas = tk.Canvas(self.grid_view_frame, yscrollcommand=scrollbar.set)
        self.canvas.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        scrollbar.config(command=self.canvas.yview)
        
        # 创建照片网格框架
        self.photos_frame = ttk.Frame(self.canvas)
        self.canvas_frame = self.canvas.create_window((0, 0), window=self.photos_frame, anchor="nw")
        
        # 绑定事件以调整画布大小
        self.photos_frame.bind("<Configure>", self.on_frame_configure)
        self.canvas.bind("<Configure>", self.on_canvas_configure)
        
        # 大图预览标签页
        self.preview_frame = ttk.Frame(self.content_notebook)
        self.content_notebook.add(self.preview_frame, text="照片预览")
        
        # 创建预览画布
        self.preview_canvas = tk.Canvas(self.preview_frame, bg="#f0f0f0")
        self.preview_canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def create_statusbar(self):
        """创建底部状态栏"""
        self.status_var = tk.StringVar(value="就绪")
        statusbar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        statusbar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def on_frame_configure(self, event):
        """当照片框架配置改变时更新画布滚动区域"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def on_canvas_configure(self, event):
        """当画布配置改变时调整照片框架宽度"""
        self.canvas.itemconfig(self.canvas_frame, width=event.width)
    
    def import_photos(self):
        """导入照片功能"""
        # 显示文件夹选择对话框
        folder_path = filedialog.askdirectory(title="选择照片文件夹")
        
        if not folder_path:
            return
        
        # 更新状态栏
        self.status_var.set(f"正在导入照片...")
        self.root.update_idletasks()
        
        # 在新线程中执行导入操作，避免界面卡顿
        def import_task():
            try:
                # 导入照片
                imported_count = self.photo_manager.import_photos(folder_path)
                
                # 处理导入的照片
                self.process_imported_photos()
                
                # 更新界面
                self.root.after(0, self.update_photo_grid)
                self.root.after(0, lambda: self.status_var.set(f"成功导入 {imported_count} 张照片"))
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("导入失败", f"导入照片时发生错误: {str(e)}"))
                self.root.after(0, lambda: self.status_var.set("就绪"))
        
        # 启动导入线程
        import_thread = threading.Thread(target=import_task)
        import_thread.daemon = True
        import_thread.start()
    
    def process_imported_photos(self):
        """处理导入的照片（人脸识别、分类等）"""
        # 获取最新导入的照片
        recent_photos = self.photo_manager.get_recent_photos(100)  # 获取最近100张照片
        
        # 对每张照片进行处理
        for photo_path in recent_photos:
            # 1. 人脸识别
            faces = self.face_recognizer.detect_faces(photo_path)
            if faces:
                # 提取人脸特征
                face_encodings = self.face_recognizer.extract_face_encodings(photo_path, faces)
                # 识别人脸
                face_names = self.face_recognizer.recognize_faces(face_encodings)
                # 保存人脸识别结果
                self.photo_manager.save_face_data(photo_path, faces, face_names)
            
            # 2. 图像分类
            categories = self.image_classifier.classify_image(photo_path)
            # 保存分类结果
            self.photo_manager.save_categories(photo_path, categories)
            
            # 3. 提取标签
            tags = self.image_classifier.extract_tags(photo_path)
            # 保存标签
            self.photo_manager.save_tags(photo_path, tags)
    
    def load_photos(self):
        """加载现有照片"""
        # 更新状态栏
        self.status_var.set("正在加载照片...")
        self.root.update_idletasks()
        
        # 在新线程中执行加载操作
        def load_task():
            try:
                # 加载照片
                self.photo_manager.load_photos()
                
                # 更新界面
                self.root.after(0, self.update_photo_grid)
                self.root.after(0, lambda: self.status_var.set(f"共加载 {len(self.photo_manager.photos)} 张照片"))
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("加载失败", f"加载照片时发生错误: {str(e)}"))
                self.root.after(0, lambda: self.status_var.set("就绪"))
        
        # 启动加载线程
        load_thread = threading.Thread(target=load_task)
        load_thread.daemon = True
        load_thread.start()
    
    def update_photo_grid(self):
        """更新照片网格"""
        # 清空现有照片
        for widget in self.photos_frame.winfo_children():
            widget.destroy()
        
        # 获取当前分类的照片
        current_selection = self.category_tree.selection()
        if not current_selection:
            current_selection = ["all_photos"]
        
        selected_category = current_selection[0]
        
        # 根据分类获取照片
        if selected_category == "all_photos":
            photos = self.photo_manager.photos
        elif selected_category == "recent":
            photos = self.photo_manager.get_recent_photos(50)
        elif selected_category == "with_faces":
            photos = self.photo_manager.get_photos_with_faces()
        else:
            # 如果是自定义分类
            photos = self.photo_manager.get_photos_by_category(selected_category)
        
        # 计算照片网格布局
        columns = 5
        thumbnail_size = 150
        
        # 显示照片缩略图
        for i, photo_path in enumerate(photos):
            # 计算位置
            row = i // columns
            col = i % columns
            
            # 创建缩略图
            thumbnail = self.create_thumbnail(photo_path, thumbnail_size)
            if thumbnail:
                # 创建缩略图框架
                thumb_frame = ttk.Frame(self.photos_frame, width=thumbnail_size, height=thumbnail_size)
                thumb_frame.grid(row=row, column=col, padx=5, pady=5)
                
                # 创建标签显示缩略图
                thumb_label = ttk.Label(thumb_frame, image=thumbnail)
                thumb_label.image = thumbnail  # 保持引用，防止被垃圾回收
                thumb_label.pack(fill=tk.BOTH, expand=True)
                
                # 绑定点击事件
                thumb_label.bind("<Button-1>", lambda event, path=photo_path: self.view_photo(path))
    
    def create_thumbnail(self, photo_path, size):
        """创建照片缩略图"""
        try:
            # 检查文件是否存在
            if not os.path.exists(photo_path):
                return None
            
            # 使用PIL打开图像
            image = Image.open(photo_path)
            
            # 调整图像大小，保持宽高比
            image.thumbnail((size, size))
            
            # 转换为PhotoImage对象
            thumbnail = ImageTk.PhotoImage(image)
            
            return thumbnail
        except Exception as e:
            print(f"创建缩略图失败: {str(e)}")
            return None
    
    def view_photo(self, photo_path):
        """查看照片大图"""
        # 保存当前选中的照片
        self.current_photo = photo_path
        
        # 切换到预览标签页
        self.content_notebook.select(self.preview_frame)
        
        # 显示照片
        self.show_photo_preview(photo_path)
        
    def show_photo_preview(self, photo_path):
        """显示照片预览"""
        try:
            # 检查文件是否存在
            if not os.path.exists(photo_path):
                self.preview_canvas.delete("all")
                self.preview_canvas.create_text(self.preview_canvas.winfo_width()//2, 
                                               self.preview_canvas.winfo_height()//2, 
                                               text="照片文件不存在")
                return
            
            # 打开图像
            image = Image.open(photo_path)
            
            # 获取画布大小
            canvas_width = self.preview_canvas.winfo_width()
            canvas_height = self.preview_canvas.winfo_height()
            
            # 计算调整后的尺寸，保持宽高比
            img_width, img_height = image.size
            ratio = min(canvas_width / img_width, canvas_height / img_height)
            new_width = int(img_width * ratio)
            new_height = int(img_height * ratio)
            
            # 调整图像大小
            image = image.resize((new_width, new_height), Image.LANCZOS)
            
            # 转换为PhotoImage对象
            photo = ImageTk.PhotoImage(image)
            
            # 清除画布
            self.preview_canvas.delete("all")
            
            # 在画布中心显示图像
            x = (canvas_width - new_width) // 2
            y = (canvas_height - new_height) // 2
            self.preview_canvas.create_image(x, y, anchor=tk.NW, image=photo)
            
            # 保存引用，防止被垃圾回收
            self.preview_photo = photo
            
            # 绑定调整大小事件，当画布大小改变时重新调整图像
            self.preview_canvas.bind("<Configure>", lambda event: self.on_preview_resize(photo_path))
            
        except Exception as e:
            print(f"显示照片预览失败: {str(e)}")
            self.preview_canvas.delete("all")
            self.preview_canvas.create_text(self.preview_canvas.winfo_width()//2, 
                                           self.preview_canvas.winfo_height()//2, 
                                           text=f"无法显示照片: {str(e)}")
    
    def on_preview_resize(self, photo_path):
        """当预览画布大小改变时重新调整图像"""
        # 取消之前的绑定，避免重复调用
        self.preview_canvas.unbind("<Configure>")
        
        # 重新显示照片
        self.show_photo_preview(photo_path)
    
    def on_category_select(self, event):
        """当选择分类时更新照片网格"""
        self.update_photo_grid()
    
    def search_photos(self):
        """搜索照片功能"""
        # 获取搜索关键词
        search_text = self.search_var.get().strip()
        
        if not search_text:
            messagebox.showinfo("提示", "请输入搜索关键词")
            return
        
        # 更新状态栏
        self.status_var.set(f"正在搜索 '{search_text}'...")
        self.root.update_idletasks()
        
        # 在新线程中执行搜索操作
        def search_task():
            try:
                # 执行搜索
                search_results = self.search_engine.search_photos(search_text)
                
                # 更新界面
                self.root.after(0, lambda: self.display_search_results(search_results, search_text))
                self.root.after(0, lambda: self.status_var.set(f"找到 {len(search_results)} 张匹配的照片"))
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("搜索失败", f"搜索照片时发生错误: {str(e)}"))
                self.root.after(0, lambda: self.status_var.set("就绪"))
        
        # 启动搜索线程
        search_thread = threading.Thread(target=search_task)
        search_thread.daemon = True
        search_thread.start()
    
    def display_search_results(self, search_results, search_text):
        """显示搜索结果"""
        # 清空现有照片
        for widget in self.photos_frame.winfo_children():
            widget.destroy()
        
        # 添加搜索结果标签到分类树（如果不存在）
        if not self.category_tree.exists(f"search:{search_text}"):
            # 先删除之前的搜索结果
            for item in self.category_tree.get_children():
                if item.startswith("search:"):
                    self.category_tree.delete(item)
            
            # 添加新的搜索结果标签
            self.category_tree.insert("", tk.END, text=f"搜索结果: '{search_text}'", iid=f"search:{search_text}")
        
        # 选中搜索结果标签
        self.category_tree.selection_set(f"search:{search_text}")
        
        # 计算照片网格布局
        columns = 5
        thumbnail_size = 150
        
        # 显示搜索结果的缩略图
        for i, photo_path in enumerate(search_results):
            # 计算位置
            row = i // columns
            col = i % columns
            
            # 创建缩略图
            thumbnail = self.create_thumbnail(photo_path, thumbnail_size)
            if thumbnail:
                # 创建缩略图框架
                thumb_frame = ttk.Frame(self.photos_frame, width=thumbnail_size, height=thumbnail_size)
                thumb_frame.grid(row=row, column=col, padx=5, pady=5)
                
                # 创建标签显示缩略图
                thumb_label = ttk.Label(thumb_frame, image=thumbnail)
                thumb_label.image = thumbnail  # 保持引用，防止被垃圾回收
                thumb_label.pack(fill=tk.BOTH, expand=True)
                
                # 绑定点击事件
                thumb_label.bind("<Button-1>", lambda event, path=photo_path: self.view_photo(path))
    
    def advanced_search(self):
        """高级搜索功能"""
        messagebox.showinfo("高级搜索", "高级搜索功能开发中...")

if __name__ == "__main__":
    # 检查基础依赖
    try:
        import cv2
        import numpy
        import PIL
        import sklearn
        import matplotlib
    except ImportError as e:
        print(f"错误: 缺少必要的基础依赖库: {str(e)}")
        print("请运行 'pip install -r requirements.txt' 安装所有必要的依赖")
        sys.exit(1)
    
    # 检查人脸识别依赖，但允许在导入失败时禁用该功能
    face_recognition_installed = True
    try:
        import face_recognition
    except ImportError:
        face_recognition_installed = False
        print("警告: 无法导入face_recognition库，人脸相关功能将被禁用")
        
    # 创建主窗口
    root = tk.Tk()
    
    # 设置窗口图标（如果有）
    # root.iconbitmap("icon.ico")
    
    # 创建应用程序
    app = SmartPhotoAlbum(root, face_recognition_installed)
    
    # 启动主循环
    root.mainloop()