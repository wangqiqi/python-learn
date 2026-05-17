#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
数据库模块

该模块负责照片数据的存储和持久化。
"""

import os
import json
import sqlite3
import datetime
import logging
import hashlib
from typing import Dict, List, Tuple, Optional, Any

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class Database:
    """数据库类，负责数据的存储和持久化"""
    
    def __init__(self, db_path: str):
        """初始化数据库
        
        参数:
            db_path: 数据库文件路径
        """
        self.db_path = db_path
        
        # 确保数据库目录存在
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)
        
        # 初始化数据库
        self._init_database()
    
    def _init_database(self):
        """初始化数据库结构"""
        try:
            # 连接数据库
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 创建照片表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS photos (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        photo_path TEXT UNIQUE NOT NULL,
                        filename TEXT NOT NULL,
                        width INTEGER,
                        height INTEGER,
                        format TEXT,
                        size INTEGER,
                        created_time TEXT,
                        modified_time TEXT,
                        imported_time TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                        thumbnail_path TEXT,
                        is_favorite INTEGER DEFAULT 0,
                        md5_hash TEXT
                    )
                ''')
                
                # 创建分类表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS categories (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT UNIQUE NOT NULL,
                        description TEXT
                    )
                ''')
                
                # 创建标签表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS tags (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT UNIQUE NOT NULL
                    )
                ''')
                
                # 创建人物表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS people (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT UNIQUE NOT NULL,
                        face_encoding BLOB
                    )
                ''')
                
                # 创建照片-分类关联表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS photo_categories (
                        photo_id INTEGER,
                        category_id INTEGER,
                        PRIMARY KEY (photo_id, category_id),
                        FOREIGN KEY (photo_id) REFERENCES photos (id) ON DELETE CASCADE,
                        FOREIGN KEY (category_id) REFERENCES categories (id) ON DELETE CASCADE
                    )
                ''')
                
                # 创建照片-标签关联表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS photo_tags (
                        photo_id INTEGER,
                        tag_id INTEGER,
                        PRIMARY KEY (photo_id, tag_id),
                        FOREIGN KEY (photo_id) REFERENCES photos (id) ON DELETE CASCADE,
                        FOREIGN KEY (tag_id) REFERENCES tags (id) ON DELETE CASCADE
                    )
                ''')
                
                # 创建照片-人物关联表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS photo_people (
                        photo_id INTEGER,
                        person_id INTEGER,
                        face_location BLOB,
                        confidence REAL,
                        PRIMARY KEY (photo_id, person_id),
                        FOREIGN KEY (photo_id) REFERENCES photos (id) ON DELETE CASCADE,
                        FOREIGN KEY (person_id) REFERENCES people (id) ON DELETE CASCADE
                    )
                ''')
                
                # 创建元数据表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS metadata (
                        key TEXT PRIMARY KEY,
                        value TEXT
                    )
                ''')
                
                # 创建索引以提高查询性能
                cursor.execute('CREATE INDEX IF NOT EXISTS idx_photos_filename ON photos (filename)')
                cursor.execute('CREATE INDEX IF NOT EXISTS idx_photos_created_time ON photos (created_time)')
                cursor.execute('CREATE INDEX IF NOT EXISTS idx_photos_imported_time ON photos (imported_time)')
                
                # 提交更改
                conn.commit()
                
        except sqlite3.Error as e:
            logger.error(f"初始化数据库失败: {str(e)}")
            raise
    
    def add_photo(self, photo_data: Dict) -> Optional[int]:
        """添加照片到数据库
        
        参数:
            photo_data: 照片数据字典
        
        返回:
            照片ID，如果添加失败则返回None
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 检查照片是否已存在
                cursor.execute("SELECT id FROM photos WHERE photo_path = ?", (photo_data['photo_path'],))
                existing_photo = cursor.fetchone()
                
                if existing_photo:
                    # 照片已存在，更新照片数据
                    photo_id = existing_photo[0]
                    self._update_photo(photo_id, photo_data)
                    return photo_id
                
                # 插入新照片
                cursor.execute('''
                    INSERT INTO photos (
                        photo_path, filename, width, height, format, size,
                        created_time, modified_time, imported_time, thumbnail_path,
                        is_favorite, md5_hash
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    photo_data.get('photo_path'),
                    photo_data.get('filename'),
                    photo_data.get('width'),
                    photo_data.get('height'),
                    photo_data.get('format'),
                    photo_data.get('size'),
                    photo_data.get('created_time'),
                    photo_data.get('modified_time'),
                    photo_data.get('imported_time', datetime.datetime.now().isoformat()),
                    photo_data.get('thumbnail_path'),
                    photo_data.get('is_favorite', 0),
                    photo_data.get('md5_hash')
                ))
                
                # 获取新插入的照片ID
                photo_id = cursor.lastrowid
                
                # 提交更改
                conn.commit()
                
                return photo_id
                
        except sqlite3.Error as e:
            logger.error(f"添加照片失败: {str(e)}")
            return None
    
    def _update_photo(self, photo_id: int, photo_data: Dict):
        """更新照片数据
        
        参数:
            photo_id: 照片ID
            photo_data: 照片数据字典
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 构建更新语句
                update_fields = []
                update_values = []
                
                # 添加需要更新的字段
                if 'filename' in photo_data:
                    update_fields.append("filename = ?")
                    update_values.append(photo_data['filename'])
                
                if 'width' in photo_data:
                    update_fields.append("width = ?")
                    update_values.append(photo_data['width'])
                
                if 'height' in photo_data:
                    update_fields.append("height = ?")
                    update_values.append(photo_data['height'])
                
                if 'format' in photo_data:
                    update_fields.append("format = ?")
                    update_values.append(photo_data['format'])
                
                if 'size' in photo_data:
                    update_fields.append("size = ?")
                    update_values.append(photo_data['size'])
                
                if 'created_time' in photo_data:
                    update_fields.append("created_time = ?")
                    update_values.append(photo_data['created_time'])
                
                if 'modified_time' in photo_data:
                    update_fields.append("modified_time = ?")
                    update_values.append(photo_data['modified_time'])
                
                if 'thumbnail_path' in photo_data:
                    update_fields.append("thumbnail_path = ?")
                    update_values.append(photo_data['thumbnail_path'])
                
                if 'is_favorite' in photo_data:
                    update_fields.append("is_favorite = ?")
                    update_values.append(photo_data['is_favorite'])
                
                if 'md5_hash' in photo_data:
                    update_fields.append("md5_hash = ?")
                    update_values.append(photo_data['md5_hash'])
                
                # 如果没有需要更新的字段，直接返回
                if not update_fields:
                    return
                
                # 添加照片ID到参数列表
                update_values.append(photo_id)
                
                # 构建并执行更新语句
                update_sql = f"UPDATE photos SET {', '.join(update_fields)} WHERE id = ?"
                cursor.execute(update_sql, tuple(update_values))
                
                # 提交更改
                conn.commit()
                
        except sqlite3.Error as e:
            logger.error(f"更新照片失败 (ID: {photo_id}): {str(e)}")
            raise
    
    def get_photo_by_id(self, photo_id: int) -> Optional[Dict]:
        """根据ID获取照片信息
        
        参数:
            photo_id: 照片ID
        
        返回:
            照片信息字典，如果照片不存在则返回None
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                # 启用外键约束
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                
                # 查询照片基本信息
                cursor.execute("SELECT * FROM photos WHERE id = ?", (photo_id,))
                photo_row = cursor.fetchone()
                
                if not photo_row:
                    return None
                
                # 构建照片信息字典
                photo_info = self._row_to_photo_dict(photo_row)
                
                # 获取照片的分类
                photo_info['categories'] = self.get_photo_categories(photo_id)
                
                # 获取照片的标签
                photo_info['tags'] = self.get_photo_tags(photo_id)
                
                # 获取照片中的人物
                photo_info['people'] = self.get_photo_people(photo_id)
                
                return photo_info
                
        except sqlite3.Error as e:
            logger.error(f"获取照片信息失败 (ID: {photo_id}): {str(e)}")
            return None
    
    def get_photo_by_path(self, photo_path: str) -> Optional[Dict]:
        """根据路径获取照片信息
        
        参数:
            photo_path: 照片路径
        
        返回:
            照片信息字典，如果照片不存在则返回None
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 查询照片ID
                cursor.execute("SELECT id FROM photos WHERE photo_path = ?", (photo_path,))
                photo_row = cursor.fetchone()
                
                if not photo_row:
                    return None
                
                # 根据ID获取照片信息
                return self.get_photo_by_id(photo_row[0])
                
        except sqlite3.Error as e:
            logger.error(f"获取照片信息失败 (路径: {photo_path}): {str(e)}")
            return None
    
    def get_all_photos(self) -> List[Dict]:
        """获取所有照片信息
        
        返回:
            照片信息字典列表
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 查询所有照片
                cursor.execute("SELECT id FROM photos ORDER BY imported_time DESC")
                photo_ids = [row[0] for row in cursor.fetchall()]
                
                # 获取每张照片的详细信息
                photos = []
                for photo_id in photo_ids:
                    photo_info = self.get_photo_by_id(photo_id)
                    if photo_info:
                        photos.append(photo_info)
                
                return photos
                
        except sqlite3.Error as e:
            logger.error(f"获取所有照片失败: {str(e)}")
            return []
    
    def delete_photo(self, photo_id: int) -> bool:
        """删除照片
        
        参数:
            photo_id: 照片ID
        
        返回:
            是否删除成功
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                # 启用外键约束
                conn.execute("PRAGMA foreign_keys = ON")
                cursor = conn.cursor()
                
                # 删除照片（会级联删除关联的分类、标签和人物）
                cursor.execute("DELETE FROM photos WHERE id = ?", (photo_id,))
                
                # 检查是否有行被删除
                deleted = cursor.rowcount > 0
                
                # 提交更改
                conn.commit()
                
                return deleted
                
        except sqlite3.Error as e:
            logger.error(f"删除照片失败 (ID: {photo_id}): {str(e)}")
            return False
    
    def add_category(self, category_name: str, description: str = "") -> Optional[int]:
        """添加分类
        
        参数:
            category_name: 分类名称
            description: 分类描述
        
        返回:
            分类ID，如果添加失败则返回None
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 检查分类是否已存在
                cursor.execute("SELECT id FROM categories WHERE name = ?", (category_name,))
                existing_category = cursor.fetchone()
                
                if existing_category:
                    return existing_category[0]
                
                # 插入新分类
                cursor.execute(
                    "INSERT INTO categories (name, description) VALUES (?, ?)", 
                    (category_name, description)
                )
                
                # 获取新插入的分类ID
                category_id = cursor.lastrowid
                
                # 提交更改
                conn.commit()
                
                return category_id
                
        except sqlite3.Error as e:
            logger.error(f"添加分类失败 (名称: {category_name}): {str(e)}")
            return None
    
    def get_all_categories(self) -> List[Dict]:
        """获取所有分类
        
        返回:
            分类信息字典列表
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 查询所有分类
                cursor.execute("SELECT id, name, description FROM categories")
                category_rows = cursor.fetchall()
                
                # 构建分类信息列表
                categories = []
                for row in category_rows:
                    categories.append({
                        'id': row[0],
                        'name': row[1],
                        'description': row[2]
                    })
                
                return categories
                
        except sqlite3.Error as e:
            logger.error(f"获取所有分类失败: {str(e)}")
            return []
    
    def add_photo_to_category(self, photo_id: int, category_id: int) -> bool:
        """将照片添加到分类
        
        参数:
            photo_id: 照片ID
            category_id: 分类ID
        
        返回:
            是否添加成功
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 检查照片和分类是否存在
                cursor.execute("SELECT id FROM photos WHERE id = ?", (photo_id,))
                if not cursor.fetchone():
                    logger.warning(f"照片不存在 (ID: {photo_id})")
                    return False
                
                cursor.execute("SELECT id FROM categories WHERE id = ?", (category_id,))
                if not cursor.fetchone():
                    logger.warning(f"分类不存在 (ID: {category_id})")
                    return False
                
                # 添加照片-分类关联
                try:
                    cursor.execute(
                        "INSERT INTO photo_categories (photo_id, category_id) VALUES (?, ?)",
                        (photo_id, category_id)
                    )
                except sqlite3.IntegrityError:
                    # 关联已存在
                    return True
                
                # 提交更改
                conn.commit()
                
                return True
                
        except sqlite3.Error as e:
            logger.error(f"将照片添加到分类失败 (照片ID: {photo_id}, 分类ID: {category_id}): {str(e)}")
            return False
    
    def remove_photo_from_category(self, photo_id: int, category_id: int) -> bool:
        """从分类中移除照片
        
        参数:
            photo_id: 照片ID
            category_id: 分类ID
        
        返回:
            是否移除成功
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 移除照片-分类关联
                cursor.execute(
                    "DELETE FROM photo_categories WHERE photo_id = ? AND category_id = ?",
                    (photo_id, category_id)
                )
                
                # 检查是否有行被删除
                removed = cursor.rowcount > 0
                
                # 提交更改
                conn.commit()
                
                return removed
                
        except sqlite3.Error as e:
            logger.error(f"从分类中移除照片失败 (照片ID: {photo_id}, 分类ID: {category_id}): {str(e)}")
            return False
    
    def get_photo_categories(self, photo_id: int) -> List[Dict]:
        """获取照片的所有分类
        
        参数:
            photo_id: 照片ID
        
        返回:
            分类信息字典列表
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 查询照片的分类
                cursor.execute('''
                    SELECT c.id, c.name, c.description
                    FROM categories c
                    JOIN photo_categories pc ON c.id = pc.category_id
                    WHERE pc.photo_id = ?
                ''', (photo_id,))
                category_rows = cursor.fetchall()
                
                # 构建分类信息列表
                categories = []
                for row in category_rows:
                    categories.append({
                        'id': row[0],
                        'name': row[1],
                        'description': row[2]
                    })
                
                return categories
                
        except sqlite3.Error as e:
            logger.error(f"获取照片分类失败 (照片ID: {photo_id}): {str(e)}")
            return []
    
    def add_tag(self, tag_name: str) -> Optional[int]:
        """添加标签
        
        参数:
            tag_name: 标签名称
        
        返回:
            标签ID，如果添加失败则返回None
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 检查标签是否已存在
                cursor.execute("SELECT id FROM tags WHERE name = ?", (tag_name,))
                existing_tag = cursor.fetchone()
                
                if existing_tag:
                    return existing_tag[0]
                
                # 插入新标签
                cursor.execute("INSERT INTO tags (name) VALUES (?)", (tag_name,))
                
                # 获取新插入的标签ID
                tag_id = cursor.lastrowid
                
                # 提交更改
                conn.commit()
                
                return tag_id
                
        except sqlite3.Error as e:
            logger.error(f"添加标签失败 (名称: {tag_name}): {str(e)}")
            return None
    
    def get_all_tags(self) -> List[Dict]:
        """获取所有标签
        
        返回:
            标签信息字典列表
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 查询所有标签
                cursor.execute("SELECT id, name FROM tags")
                tag_rows = cursor.fetchall()
                
                # 构建标签信息列表
                tags = []
                for row in tag_rows:
                    tags.append({
                        'id': row[0],
                        'name': row[1]
                    })
                
                return tags
                
        except sqlite3.Error as e:
            logger.error(f"获取所有标签失败: {str(e)}")
            return []
    
    def add_tag_to_photo(self, photo_id: int, tag_id: int) -> bool:
        """为照片添加标签
        
        参数:
            photo_id: 照片ID
            tag_id: 标签ID
        
        返回:
            是否添加成功
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 检查照片和标签是否存在
                cursor.execute("SELECT id FROM photos WHERE id = ?", (photo_id,))
                if not cursor.fetchone():
                    logger.warning(f"照片不存在 (ID: {photo_id})")
                    return False
                
                cursor.execute("SELECT id FROM tags WHERE id = ?", (tag_id,))
                if not cursor.fetchone():
                    logger.warning(f"标签不存在 (ID: {tag_id})")
                    return False
                
                # 添加照片-标签关联
                try:
                    cursor.execute(
                        "INSERT INTO photo_tags (photo_id, tag_id) VALUES (?, ?)",
                        (photo_id, tag_id)
                    )
                except sqlite3.IntegrityError:
                    # 关联已存在
                    return True
                
                # 提交更改
                conn.commit()
                
                return True
                
        except sqlite3.Error as e:
            logger.error(f"为照片添加标签失败 (照片ID: {photo_id}, 标签ID: {tag_id}): {str(e)}")
            return False
    
    def remove_tag_from_photo(self, photo_id: int, tag_id: int) -> bool:
        """从照片中移除标签
        
        参数:
            photo_id: 照片ID
            tag_id: 标签ID
        
        返回:
            是否移除成功
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 移除照片-标签关联
                cursor.execute(
                    "DELETE FROM photo_tags WHERE photo_id = ? AND tag_id = ?",
                    (photo_id, tag_id)
                )
                
                # 检查是否有行被删除
                removed = cursor.rowcount > 0
                
                # 提交更改
                conn.commit()
                
                return removed
                
        except sqlite3.Error as e:
            logger.error(f"从照片中移除标签失败 (照片ID: {photo_id}, 标签ID: {tag_id}): {str(e)}")
            return False
    
    def get_photo_tags(self, photo_id: int) -> List[Dict]:
        """获取照片的所有标签
        
        参数:
            photo_id: 照片ID
        
        返回:
            标签信息字典列表
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 查询照片的标签
                cursor.execute('''
                    SELECT t.id, t.name
                    FROM tags t
                    JOIN photo_tags pt ON t.id = pt.tag_id
                    WHERE pt.photo_id = ?
                ''', (photo_id,))
                tag_rows = cursor.fetchall()
                
                # 构建标签信息列表
                tags = []
                for row in tag_rows:
                    tags.append({
                        'id': row[0],
                        'name': row[1]
                    })
                
                return tags
                
        except sqlite3.Error as e:
            logger.error(f"获取照片标签失败 (照片ID: {photo_id}): {str(e)}")
            return []
    
    def add_person(self, person_name: str, face_encoding: Optional[bytes] = None) -> Optional[int]:
        """添加人物
        
        参数:
            person_name: 人物名称
            face_encoding: 人脸编码数据
        
        返回:
            人物ID，如果添加失败则返回None
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 检查人物是否已存在
                cursor.execute("SELECT id FROM people WHERE name = ?", (person_name,))
                existing_person = cursor.fetchone()
                
                if existing_person:
                    # 如果提供了新的人脸编码，则更新
                    if face_encoding:
                        cursor.execute(
                            "UPDATE people SET face_encoding = ? WHERE id = ?",
                            (face_encoding, existing_person[0])
                        )
                        conn.commit()
                    return existing_person[0]
                
                # 插入新人物
                cursor.execute(
                    "INSERT INTO people (name, face_encoding) VALUES (?, ?)",
                    (person_name, face_encoding)
                )
                
                # 获取新插入的人物ID
                person_id = cursor.lastrowid
                
                # 提交更改
                conn.commit()
                
                return person_id
                
        except sqlite3.Error as e:
            logger.error(f"添加人物失败 (名称: {person_name}): {str(e)}")
            return None
    
    def get_all_people(self) -> List[Dict]:
        """获取所有人物
        
        返回:
            人物信息字典列表
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 查询所有人脸
                cursor.execute("SELECT id, name FROM people")
                person_rows = cursor.fetchall()
                
                # 构建人物信息列表
                people = []
                for row in person_rows:
                    people.append({
                        'id': row[0],
                        'name': row[1]
                    })
                
                return people
                
        except sqlite3.Error as e:
            logger.error(f"获取所有人脸失败: {str(e)}")
            return []
    
    def add_person_to_photo(self, photo_id: int, person_id: int, face_location: Optional[bytes] = None, confidence: float = 0.0) -> bool:
        """为照片添加人物
        
        参数:
            photo_id: 照片ID
            person_id: 人物ID
            face_location: 人脸位置信息
            confidence: 置信度
        
        返回:
            是否添加成功
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 检查照片和人物是否存在
                cursor.execute("SELECT id FROM photos WHERE id = ?", (photo_id,))
                if not cursor.fetchone():
                    logger.warning(f"照片不存在 (ID: {photo_id})")
                    return False
                
                cursor.execute("SELECT id FROM people WHERE id = ?", (person_id,))
                if not cursor.fetchone():
                    logger.warning(f"人物不存在 (ID: {person_id})")
                    return False
                
                # 添加照片-人物关联
                try:
                    cursor.execute(
                        "INSERT INTO photo_people (photo_id, person_id, face_location, confidence) VALUES (?, ?, ?, ?)",
                        (photo_id, person_id, face_location, confidence)
                    )
                except sqlite3.IntegrityError:
                    # 关联已存在，更新人脸位置和置信度
                    cursor.execute(
                        "UPDATE photo_people SET face_location = ?, confidence = ? WHERE photo_id = ? AND person_id = ?",
                        (face_location, confidence, photo_id, person_id)
                    )
                
                # 提交更改
                conn.commit()
                
                return True
                
        except sqlite3.Error as e:
            logger.error(f"为照片添加人物失败 (照片ID: {photo_id}, 人物ID: {person_id}): {str(e)}")
            return False
    
    def remove_person_from_photo(self, photo_id: int, person_id: int) -> bool:
        """从照片中移除人物
        
        参数:
            photo_id: 照片ID
            person_id: 人物ID
        
        返回:
            是否移除成功
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 移除照片-人物关联
                cursor.execute(
                    "DELETE FROM photo_people WHERE photo_id = ? AND person_id = ?",
                    (photo_id, person_id)
                )
                
                # 检查是否有行被删除
                removed = cursor.rowcount > 0
                
                # 提交更改
                conn.commit()
                
                return removed
                
        except sqlite3.Error as e:
            logger.error(f"从照片中移除人物失败 (照片ID: {photo_id}, 人物ID: {person_id}): {str(e)}")
            return False
    
    def get_photo_people(self, photo_id: int) -> List[Dict]:
        """获取照片中的所有人脸
        
        参数:
            photo_id: 照片ID
        
        返回:
            人物信息字典列表
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 查询照片中的人物
                cursor.execute('''
                    SELECT p.id, p.name, pp.face_location, pp.confidence
                    FROM people p
                    JOIN photo_people pp ON p.id = pp.person_id
                    WHERE pp.photo_id = ?
                ''', (photo_id,))
                person_rows = cursor.fetchall()
                
                # 构建人物信息列表
                people = []
                for row in person_rows:
                    people.append({
                        'id': row[0],
                        'name': row[1],
                        'face_location': row[2],
                        'confidence': row[3]
                    })
                
                return people
                
        except sqlite3.Error as e:
            logger.error(f"获取照片中的人物失败 (照片ID: {photo_id}): {str(e)}")
            return []
    
    def set_metadata(self, key: str, value: str) -> bool:
        """设置元数据
        
        参数:
            key: 元数据键
            value: 元数据值
        
        返回:
            是否设置成功
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 检查元数据是否已存在
                cursor.execute("SELECT key FROM metadata WHERE key = ?", (key,))
                existing_metadata = cursor.fetchone()
                
                if existing_metadata:
                    # 更新元数据
                    cursor.execute("UPDATE metadata SET value = ? WHERE key = ?", (value, key))
                else:
                    # 插入新元数据
                    cursor.execute("INSERT INTO metadata (key, value) VALUES (?, ?)", (key, value))
                
                # 提交更改
                conn.commit()
                
                return True
                
        except sqlite3.Error as e:
            logger.error(f"设置元数据失败 (键: {key}): {str(e)}")
            return False
    
    def get_metadata(self, key: str) -> Optional[str]:
        """获取元数据
        
        参数:
            key: 元数据键
        
        返回:
            元数据值，如果不存在则返回None
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 查询元数据
                cursor.execute("SELECT value FROM metadata WHERE key = ?", (key,))
                metadata_row = cursor.fetchone()
                
                if metadata_row:
                    return metadata_row[0]
                else:
                    return None
                
        except sqlite3.Error as e:
            logger.error(f"获取元数据失败 (键: {key}): {str(e)}")
            return None
    
    def _row_to_photo_dict(self, row: Tuple) -> Dict:
        """将数据库行转换为照片信息字典
        
        参数:
            row: 数据库行
        
        返回:
            照片信息字典
        """
        return {
            'id': row[0],
            'photo_path': row[1],
            'filename': row[2],
            'width': row[3],
            'height': row[4],
            'format': row[5],
            'size': row[6],
            'created_time': row[7],
            'modified_time': row[8],
            'imported_time': row[9],
            'thumbnail_path': row[10],
            'is_favorite': bool(row[11]),
            'md5_hash': row[12]
        }
    
    def backup_database(self, backup_path: str) -> bool:
        """备份数据库
        
        参数:
            backup_path: 备份文件路径
        
        返回:
            是否备份成功
        """
        try:
            # 确保备份目录存在
            backup_dir = os.path.dirname(backup_path)
            if backup_dir and not os.path.exists(backup_dir):
                os.makedirs(backup_dir)
            
            # 关闭所有数据库连接，然后复制文件
            # 这里我们简单地使用文件复制的方式进行备份
            # 在实际应用中，可能需要更复杂的备份策略
            import shutil
            shutil.copy2(self.db_path, backup_path)
            
            logger.info(f"数据库备份成功: {backup_path}")
            return True
            
        except Exception as e:
            logger.error(f"数据库备份失败: {str(e)}")
            return False
    
    def optimize_database(self) -> bool:
        """优化数据库
        
        返回:
            是否优化成功
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                # 执行VACUUM命令优化数据库
                conn.execute("VACUUM")
                
                # 分析数据库以优化查询
                conn.execute("ANALYZE")
                
                logger.info("数据库优化成功")
                return True
                
        except sqlite3.Error as e:
            logger.error(f"数据库优化失败: {str(e)}")
            return False

# 工具函数：将Python对象转换为适合存储在SQLite中的二进制数据
def python_to_sqlite_binary(obj: Any) -> bytes:
    """将Python对象转换为适合存储在SQLite中的二进制数据
    
    参数:
        obj: Python对象
    
    返回:
        二进制数据
    """
    # 这里我们使用JSON进行序列化
    # 在实际应用中，可能需要根据对象类型选择不同的序列化方法
    return json.dumps(obj).encode('utf-8')

# 工具函数：将SQLite二进制数据转换回Python对象
def sqlite_binary_to_python(data: bytes) -> Any:
    """将SQLite二进制数据转换回Python对象
    
    参数:
        data: 二进制数据
    
    返回:
        Python对象
    """
    # 如果数据为None，则返回None
    if data is None:
        return None
    
    # 使用JSON进行反序列化
    try:
        return json.loads(data.decode('utf-8'))
    except:
        # 如果反序列化失败，返回原始数据
        return data

if __name__ == "__main__":
    # 测试数据库类
    import sys
    
    # 检查命令行参数
    if len(sys.argv) < 2:
        print("用法: python database.py <数据库文件路径>")
        sys.exit(1)
    
    # 获取数据库文件路径
    db_path = sys.argv[1]
    
    # 创建数据库实例
    db = Database(db_path)
    print(f"数据库已创建: {db_path}")
    
    # 添加测试数据
    print("添加测试数据...")
    
    # 添加测试分类
    category_id = db.add_category("旅行", "旅行照片")
    print(f"添加分类: ID = {category_id}")
    
    # 添加测试标签
    tag_id = db.add_tag("风景")
    print(f"添加标签: ID = {tag_id}")
    
    # 添加测试人物
    person_id = db.add_person("张三")
    print(f"添加人物: ID = {person_id}")
    
    # 显示所有分类
    categories = db.get_all_categories()
    print(f"所有分类 ({len(categories)}):")
    for category in categories:
        print(f"  - {category['name']}: {category['description']}")
    
    # 显示所有标签
    tags = db.get_all_tags()
    print(f"所有标签 ({len(tags)}):")
    for tag in tags:
        print(f"  - {tag['name']}")
    
    # 显示所有人脸
    people = db.get_all_people()
    print(f"所有人脸 ({len(people)}):")
    for person in people:
        print(f"  - {person['name']}")
    
    print("数据库测试完成！")