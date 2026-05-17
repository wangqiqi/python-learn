#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
照片管理模块

该模块负责照片的导入、组织、存储和管理功能。
"""

import os
import shutil
import json
import datetime
import hashlib
from PIL import Image
import numpy as np
import cv2

class PhotoManager:
    """照片管理类"""
    
    def __init__(self, config):
        """初始化照片管理器"""
        self.config = config
        self.photos = []  # 存储所有照片的路径
        self.photo_metadata = {}  # 存储照片的元数据
        self.categories = {}  # 存储照片的分类信息
        self.tags = {}  # 存储照片的标签信息
        self.face_data = {}  # 存储照片的人脸数据
        
        # 确保数据目录存在
        if not os.path.exists(self.config.data_dir):
            os.makedirs(self.config.data_dir)
    
    def load_photos(self):
        """加载所有照片"""
        # 清空现有数据
        self.photos = []
        self.photo_metadata = {}
        
        # 从数据库文件加载数据
        self._load_from_database()
        
        # 如果数据库为空或不存在，则扫描照片目录
        if not self.photos:
            self._scan_photos_directory()
            self._save_to_database()
    
    def _load_from_database(self):
        """从数据库文件加载数据"""
        if os.path.exists(self.config.db_file):
            try:
                with open(self.config.db_file, "r", encoding="utf-8") as f:
                    db_data = json.load(f)
                    
                    # 加载照片列表
                    self.photos = db_data.get("photos", [])
                    
                    # 加载照片元数据
                    self.photo_metadata = db_data.get("metadata", {})
                    
                    # 加载分类信息
                    self.categories = db_data.get("categories", {})
                    
                    # 加载标签信息
                    self.tags = db_data.get("tags", {})
                    
                    # 加载人脸数据
                    self.face_data = db_data.get("face_data", {})
            except Exception as e:
                print(f"从数据库加载数据失败: {str(e)}")
    
    def _save_to_database(self):
        """保存数据到数据库文件"""
        try:
            db_data = {
                "photos": self.photos,
                "metadata": self.photo_metadata,
                "categories": self.categories,
                "tags": self.tags,
                "face_data": self.face_data,
                "last_updated": datetime.datetime.now().isoformat()
            }
            
            with open(self.config.db_file, "w", encoding="utf-8") as f:
                json.dump(db_data, f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"保存数据到数据库失败: {str(e)}")
    
    def _scan_photos_directory(self):
        """扫描照片目录，加载所有照片"""
        # 支持的图像文件格式
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff'}
        
        # 扫描照片目录
        for root, _, files in os.walk(self.config.photos_dir):
            for file in files:
                # 获取文件扩展名
                _, ext = os.path.splitext(file.lower())
                
                # 检查是否为支持的图像格式
                if ext in image_extensions:
                    # 构建照片的完整路径
                    photo_path = os.path.join(root, file)
                    
                    # 添加到照片列表
                    self.photos.append(photo_path)
                    
                    # 提取元数据
                    self._extract_metadata(photo_path)
                    
                    # 确保存在缩略图
                    self._create_thumbnail(photo_path)
    
    def import_photos(self, source_dir):
        """从源目录导入照片"""
        # 检查源目录是否存在
        if not os.path.exists(source_dir):
            raise FileNotFoundError(f"源目录不存在: {source_dir}")
        
        # 支持的图像文件格式
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff'}
        
        # 获取当前日期作为子目录名
        today = datetime.date.today().strftime("%Y-%m-%d")
        target_dir = os.path.join(self.config.photos_dir, today)
        
        # 创建目标目录
        if not os.path.exists(target_dir):
            os.makedirs(target_dir)
        
        # 导入的照片数量
        imported_count = 0
        
        # 遍历源目录中的所有文件
        for root, _, files in os.walk(source_dir):
            for file in files:
                # 获取文件扩展名
                _, ext = os.path.splitext(file.lower())
                
                # 检查是否为支持的图像格式
                if ext in image_extensions:
                    try:
                        # 源文件路径
                        source_path = os.path.join(root, file)
                        
                        # 计算文件的哈希值，用于去重
                        file_hash = self._calculate_file_hash(source_path)
                        
                        # 新文件名（使用哈希值+扩展名）
                        new_filename = f"{file_hash}{ext}"
                        
                        # 目标文件路径
                        target_path = os.path.join(target_dir, new_filename)
                        
                        # 检查文件是否已存在
                        if not os.path.exists(target_path):
                            # 复制文件
                            shutil.copy2(source_path, target_path)
                            
                            # 添加到照片列表
                            self.photos.append(target_path)
                            
                            # 提取元数据
                            self._extract_metadata(target_path)
                            
                            # 创建缩略图
                            self._create_thumbnail(target_path)
                            
                            # 增加导入计数
                            imported_count += 1
                    except Exception as e:
                        print(f"导入文件失败 '{file}': {str(e)}")
        
        # 保存到数据库
        self._save_to_database()
        
        return imported_count
    
    def _calculate_file_hash(self, file_path):
        """计算文件的MD5哈希值"""
        try:
            hasher = hashlib.md5()
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except Exception as e:
            print(f"计算文件哈希值失败 '{file_path}': {str(e)}")
            # 返回基于时间戳的临时哈希值
            return hashlib.md5(str(datetime.datetime.now().timestamp()).encode()).hexdigest()
    
    def _extract_metadata(self, photo_path):
        """提取照片的元数据"""
        try:
            # 获取文件信息
            file_stats = os.stat(photo_path)
            
            # 创建元数据字典
            metadata = {
                "filename": os.path.basename(photo_path),
                "path": photo_path,
                "size": file_stats.st_size,
                "created_time": datetime.datetime.fromtimestamp(file_stats.st_ctime).isoformat(),
                "modified_time": datetime.datetime.fromtimestamp(file_stats.st_mtime).isoformat(),
                "imported_time": datetime.datetime.now().isoformat()
            }
            
            # 尝试使用PIL获取图像尺寸
            try:
                with Image.open(photo_path) as img:
                    width, height = img.size
                    metadata["width"] = width
                    metadata["height"] = height
                    metadata["format"] = img.format
            except Exception as e:
                print(f"获取图像信息失败 '{photo_path}': {str(e)}")
            
            # 保存元数据
            self.photo_metadata[photo_path] = metadata
        except Exception as e:
            print(f"提取元数据失败 '{photo_path}': {str(e)}")
    
    def _create_thumbnail(self, photo_path):
        """创建照片的缩略图"""
        try:
            # 生成缩略图文件名
            base_name = os.path.basename(photo_path)
            name_without_ext, ext = os.path.splitext(base_name)
            thumbnail_filename = f"{name_without_ext}_thumbnail{ext}"
            
            # 缩略图完整路径
            thumbnail_path = os.path.join(self.config.thumbnails_dir, thumbnail_filename)
            
            # 如果缩略图已存在，直接返回
            if os.path.exists(thumbnail_path):
                return
            
            # 使用PIL创建缩略图
            with Image.open(photo_path) as img:
                # 调整图像大小，保持宽高比
                img.thumbnail(self.config.thumbnail_size, Image.LANCZOS)
                
                # 保存缩略图
                img.save(thumbnail_path)
        except Exception as e:
            print(f"创建缩略图失败 '{photo_path}': {str(e)}")
    
    def get_recent_photos(self, count=50):
        """获取最近导入的照片"""
        # 按导入时间排序照片
        sorted_photos = sorted(
            self.photos,
            key=lambda p: self.photo_metadata.get(p, {}).get("imported_time", "1970-01-01"),
            reverse=True
        )
        
        # 返回最近的指定数量的照片
        return sorted_photos[:count]
    
    def get_photos_with_faces(self):
        """获取包含人脸的照片"""
        # 筛选出包含人脸数据的照片
        photos_with_faces = [photo for photo in self.photos if photo in self.face_data]
        
        return photos_with_faces
    
    def get_photos_by_category(self, category):
        """获取特定分类的照片"""
        # 初始化结果列表
        result = []
        
        # 遍历所有照片的分类信息
        for photo, cats in self.categories.items():
            if category in cats:
                result.append(photo)
        
        return result
    
    def save_categories(self, photo_path, categories):
        """保存照片的分类信息"""
        if photo_path in self.photos:
            self.categories[photo_path] = categories
            self._save_to_database()
    
    def save_tags(self, photo_path, tags):
        """保存照片的标签信息"""
        if photo_path in self.photos:
            self.tags[photo_path] = tags
            self._save_to_database()
    
    def save_face_data(self, photo_path, faces, face_names):
        """保存照片的人脸数据"""
        if photo_path in self.photos:
            # 格式化人脸数据
            face_data = []
            for i, (face, name) in enumerate(zip(faces, face_names)):
                face_data.append({
                    "location": face,
                    "name": name,
                    "face_id": f"{os.path.basename(photo_path)}_face_{i}"
                })
            
            # 保存人脸数据
            self.face_data[photo_path] = face_data
            self._save_to_database()
    
    def get_photo_metadata(self, photo_path):
        """获取照片的元数据"""
        return self.photo_metadata.get(photo_path, {})
    
    def get_photo_categories(self, photo_path):
        """获取照片的分类信息"""
        return self.categories.get(photo_path, [])
    
    def get_photo_tags(self, photo_path):
        """获取照片的标签信息"""
        return self.tags.get(photo_path, [])
    
    def get_photo_face_data(self, photo_path):
        """获取照片的人脸数据"""
        return self.face_data.get(photo_path, [])
    
    def delete_photo(self, photo_path):
        """删除照片"""
        try:
            # 检查照片是否存在
            if not os.path.exists(photo_path):
                return False
            
            # 删除照片文件
            os.remove(photo_path)
            
            # 从列表和字典中移除
            if photo_path in self.photos:
                self.photos.remove(photo_path)
            
            if photo_path in self.photo_metadata:
                del self.photo_metadata[photo_path]
            
            if photo_path in self.categories:
                del self.categories[photo_path]
            
            if photo_path in self.tags:
                del self.tags[photo_path]
            
            if photo_path in self.face_data:
                del self.face_data[photo_path]
            
            # 删除对应的缩略图
            base_name = os.path.basename(photo_path)
            name_without_ext, ext = os.path.splitext(base_name)
            thumbnail_filename = f"{name_without_ext}_thumbnail{ext}"
            thumbnail_path = os.path.join(self.config.thumbnails_dir, thumbnail_filename)
            
            if os.path.exists(thumbnail_path):
                os.remove(thumbnail_path)
            
            # 保存到数据库
            self._save_to_database()
            
            return True
        except Exception as e:
            print(f"删除照片失败 '{photo_path}': {str(e)}")
            return False
    
    def get_all_categories(self):
        """获取所有分类"""
        # 收集所有分类
        all_categories = set()
        for categories in self.categories.values():
            all_categories.update(categories)
        
        return sorted(list(all_categories))
    
    def get_all_tags(self):
        """获取所有标签"""
        # 收集所有标签
        all_tags = set()
        for tags in self.tags.values():
            all_tags.update(tags)
        
        return sorted(list(all_tags))
    
    def get_all_people(self):
        """获取所有识别人物"""
        # 收集所有人物名称
        all_people = set()
        for face_data in self.face_data.values():
            for face in face_data:
                if face["name"] and face["name"] != "Unknown":
                    all_people.add(face["name"])
        
        return sorted(list(all_people))

if __name__ == "__main__":
    # 测试照片管理类
    from config import Config
    config = Config()
    photo_manager = PhotoManager(config)
    
    # 测试加载照片
    print("加载照片...")
    photo_manager.load_photos()
    print(f"已加载 {len(photo_manager.photos)} 张照片")
    
    # 打印前5张照片的元数据
    if photo_manager.photos:
        print("\n前5张照片的元数据:")
        for photo in photo_manager.photos[:5]:
            metadata = photo_manager.get_photo_metadata(photo)
            print(f"文件名: {metadata.get('filename')}")
            print(f"尺寸: {metadata.get('width')}x{metadata.get('height')}")
            print(f"格式: {metadata.get('format')}")
            print(f"导入时间: {metadata.get('imported_time')}")
            print("---")