#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
智能相册系统配置文件

该文件包含智能相册系统的所有配置参数。
"""

import os
import json
import datetime
from pathlib import Path

class Config:
    """智能相册系统配置类"""
    
    def __init__(self):
        """初始化配置"""
        # 获取当前脚本的目录
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        
        # 数据存储目录
        self.data_dir = os.path.join(self.base_dir, "data")
        
        # 照片存储目录
        self.photos_dir = os.path.join(self.data_dir, "photos")
        
        # 缩略图存储目录
        self.thumbnails_dir = os.path.join(self.data_dir, "thumbnails")
        
        # 数据库文件路径
        self.db_file = os.path.join(self.data_dir, "photo_db.json")
        
        # 人脸数据存储目录
        self.face_data_dir = os.path.join(self.data_dir, "face_data")
        
        # 人脸编码文件
        self.face_encodings_file = os.path.join(self.face_data_dir, "face_encodings.json")
        
        # 分类模型目录
        self.models_dir = os.path.join(self.data_dir, "models")
        
        # 日志文件
        self.log_file = os.path.join(self.base_dir, "logs", "smart_album.log")
        
        # 缩略图大小（像素）
        self.thumbnail_size = (200, 200)
        
        # 预览图最大尺寸
        self.preview_max_size = (1200, 900)
        
        # 人脸识别参数
        self.face_recognition_tolerance = 0.6  # 人脸识别的容错度，值越小越严格
        self.face_detection_model = "hog"  # 人脸检测模型："hog"（快速但准确度较低）或 "cnn"（准确度高但速度慢）
        self.disable_face_recognition = False  # 是否禁用人脸识别功能
        
        # 聚类参数
        self.dbscan_eps = 0.5  # DBSCAN聚类的eps参数
        self.dbscan_min_samples = 2  # DBSCAN聚类的min_samples参数
        
        # 图像分类参数
        self.image_classification_threshold = 0.6  # 图像分类的置信度阈值
        
        # 创建必要的目录
        self._create_directories()
        
        # 加载配置文件
        self._load_config()
    
    def _create_directories(self):
        """创建必要的目录"""
        # 创建目录列表
        directories = [
            self.data_dir,
            self.photos_dir,
            self.thumbnails_dir,
            self.face_data_dir,
            self.models_dir,
            os.path.dirname(self.log_file)
        ]
        
        # 逐个创建目录
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)
    
    def _load_config(self):
        """加载配置文件"""
        # 配置文件路径
        config_file = os.path.join(self.base_dir, "config.json")
        
        # 如果配置文件存在，则加载
        if os.path.exists(config_file):
            try:
                with open(config_file, "r", encoding="utf-8") as f:
                    config_data = json.load(f)
                    
                    # 更新配置参数
                    for key, value in config_data.items():
                        if hasattr(self, key):
                            setattr(self, key, value)
            except Exception as e:
                print(f"加载配置文件失败: {str(e)}")
    
    def save_config(self):
        """保存配置到文件"""
        # 配置文件路径
        config_file = os.path.join(self.base_dir, "config.json")
        
        # 获取可序列化的配置参数
        config_data = {
            "photos_dir": self.photos_dir,
            "thumbnail_size": self.thumbnail_size,
            "preview_max_size": self.preview_max_size,
            "face_recognition_tolerance": self.face_recognition_tolerance,
            "face_detection_model": self.face_detection_model,
            "disable_face_recognition": self.disable_face_recognition,
            "dbscan_eps": self.dbscan_eps,
            "dbscan_min_samples": self.dbscan_min_samples,
            "image_classification_threshold": self.image_classification_threshold
        }
        
        # 保存配置到文件
        try:
            with open(config_file, "w", encoding="utf-8") as f:
                json.dump(config_data, f, ensure_ascii=False, indent=4)
            return True
        except Exception as e:
            print(f"保存配置文件失败: {str(e)}")
            return False
    
    def get_photo_path(self, photo_id):
        """获取照片的完整路径"""
        return os.path.join(self.photos_dir, photo_id)
    
    def get_thumbnail_path(self, photo_id):
        """获取缩略图的完整路径"""
        return os.path.join(self.thumbnails_dir, f"{photo_id}_thumbnail.jpg")
    
    def get_face_data_path(self, face_id):
        """获取人脸数据的完整路径"""
        return os.path.join(self.face_data_dir, face_id)
    
    def get_model_path(self, model_name):
        """获取模型的完整路径"""
        return os.path.join(self.models_dir, model_name)
    
    def get_recent_photos_dir(self):
        """获取最近导入照片的目录"""
        # 使用当前日期作为目录名
        today = datetime.date.today().strftime("%Y-%m-%d")
        return os.path.join(self.photos_dir, today)
    
    def validate_config(self):
        """验证配置是否有效"""
        # 检查必要的目录是否存在
        required_dirs = [self.photos_dir, self.thumbnails_dir, self.face_data_dir, self.models_dir]
        for dir_path in required_dirs:
            if not os.path.exists(dir_path):
                return False, f"必要的目录不存在: {dir_path}"
        
        # 检查配置参数是否有效
        if self.face_recognition_tolerance < 0 or self.face_recognition_tolerance > 1:
            return False, "人脸识别容错度必须在0到1之间"
        
        if self.dbscan_eps <= 0:
            return False, "DBSCAN聚类的eps参数必须大于0"
        
        if self.dbscan_min_samples <= 0:
            return False, "DBSCAN聚类的min_samples参数必须大于0"
        
        return True, "配置验证通过"

# 创建全局配置对象
if __name__ == "__main__":
    # 测试配置类
    config = Config()
    print(f"基础目录: {config.base_dir}")
    print(f"照片目录: {config.photos_dir}")
    print(f"缩略图目录: {config.thumbnails_dir}")
    print(f"数据库文件: {config.db_file}")
    print(f"人脸数据目录: {config.face_data_dir}")
    print(f"验证结果: {config.validate_config()}")