#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
搜索引擎模块

该模块负责照片的搜索和分类功能。
"""

import os
import re
import datetime
import numpy as np
from PIL import Image
import cv2
from sklearn.cluster import KMeans
import hashlib

class SearchEngine:
    """搜索引擎类"""
    
    def __init__(self, photo_manager):
        """初始化搜索引擎
        
        参数:
            photo_manager: PhotoManager实例
        """
        self.photo_manager = photo_manager
        
        # 特征索引（用于快速搜索）
        self.feature_index = {}
        
        # 构建特征索引
        self._build_feature_index()
    
    def _build_feature_index(self):
        """构建特征索引"""
        # 遍历所有照片
        for photo_path in self.photo_manager.photos:
            # 获取照片元数据
            metadata = self.photo_manager.get_photo_metadata(photo_path)
            
            # 提取特征并添加到索引
            self._add_to_feature_index(photo_path, metadata)
    
    def _add_to_feature_index(self, photo_path, metadata):
        """将照片添加到特征索引
        
        参数:
            photo_path: 照片路径
            metadata: 照片元数据
        """
        # 提取文件名特征
        filename = metadata.get("filename", "")
        
        # 提取日期特征
        created_time = metadata.get("created_time", "")
        modified_time = metadata.get("modified_time", "")
        imported_time = metadata.get("imported_time", "")
        
        # 提取尺寸特征
        width = metadata.get("width", 0)
        height = metadata.get("height", 0)
        
        # 提取格式特征
        img_format = metadata.get("format", "")
        
        # 提取分类特征
        categories = self.photo_manager.get_photo_categories(photo_path)
        
        # 提取标签特征
        tags = self.photo_manager.get_photo_tags(photo_path)
        
        # 提取人脸特征
        face_data = self.photo_manager.get_photo_face_data(photo_path)
        people = [face["name"] for face in face_data if face["name"] != "Unknown"]
        
        # 构建特征索引
        self.feature_index[photo_path] = {
            "filename": filename.lower(),
            "created_time": created_time,
            "modified_time": modified_time,
            "imported_time": imported_time,
            "width": width,
            "height": height,
            "format": img_format.lower(),
            "categories": categories,
            "tags": tags,
            "people": people
        }
    
    def search_by_text(self, query, fields=None):
        """文本搜索
        
        参数:
            query: 搜索关键词
            fields: 要搜索的字段列表，如果为None则搜索所有字段
        
        返回:
            匹配的照片路径列表
        """
        # 转换查询为小写以进行大小写不敏感的搜索
        query_lower = query.lower()
        
        # 初始化结果列表
        results = []
        
        # 遍历特征索引
        for photo_path, features in self.feature_index.items():
            # 检查是否匹配
            if self._match_text_query(features, query_lower, fields):
                results.append(photo_path)
        
        return results
    
    def _match_text_query(self, features, query, fields):
        """检查特征是否匹配文本查询
        
        参数:
            features: 照片特征
            query: 搜索关键词
            fields: 要搜索的字段列表
        
        返回:
            是否匹配
        """
        # 如果没有指定字段，则搜索所有字段
        if fields is None:
            fields = ["filename", "categories", "tags", "people"]
        
        # 检查每个指定的字段
        for field in fields:
            # 检查文件名
            if field == "filename" and query in features["filename"]:
                return True
            
            # 检查分类
            elif field == "categories":
                for category in features["categories"]:
                    if query in category.lower():
                        return True
            
            # 检查标签
            elif field == "tags":
                for tag in features["tags"]:
                    if query in tag.lower():
                        return True
            
            # 检查人物
            elif field == "people":
                for person in features["people"]:
                    if query in person.lower():
                        return True
        
        return False
    
    def search_by_date(self, start_date=None, end_date=None):
        """按日期范围搜索
        
        参数:
            start_date: 开始日期（ISO格式字符串或datetime对象）
            end_date: 结束日期（ISO格式字符串或datetime对象）
        
        返回:
            匹配的照片路径列表
        """
        # 转换日期格式
        if isinstance(start_date, str):
            try:
                start_date = datetime.datetime.fromisoformat(start_date)
            except:
                start_date = None
        
        if isinstance(end_date, str):
            try:
                end_date = datetime.datetime.fromisoformat(end_date)
            except:
                end_date = None
        
        # 初始化结果列表
        results = []
        
        # 遍历特征索引
        for photo_path, features in self.feature_index.items():
            # 获取创建时间
            created_time_str = features["created_time"]
            if not created_time_str:
                continue
            
            try:
                created_time = datetime.datetime.fromisoformat(created_time_str)
                
                # 检查是否在日期范围内
                if start_date and created_time < start_date:
                    continue
                
                if end_date and created_time > end_date:
                    continue
                
                # 匹配成功，添加到结果列表
                results.append(photo_path)
            except:
                continue
        
        return results
    
    def search_by_category(self, category):
        """按分类搜索
        
        参数:
            category: 分类名称
        
        返回:
            匹配的照片路径列表
        """
        # 转换分类名称为小写以进行大小写不敏感的搜索
        category_lower = category.lower()
        
        # 初始化结果列表
        results = []
        
        # 遍历特征索引
        for photo_path, features in self.feature_index.items():
            # 检查每个分类
            for cat in features["categories"]:
                if category_lower == cat.lower():
                    results.append(photo_path)
                    break
        
        return results
    
    def search_by_tag(self, tag):
        """按标签搜索
        
        参数:
            tag: 标签名称
        
        返回:
            匹配的照片路径列表
        """
        # 转换标签名称为小写以进行大小写不敏感的搜索
        tag_lower = tag.lower()
        
        # 初始化结果列表
        results = []
        
        # 遍历特征索引
        for photo_path, features in self.feature_index.items():
            # 检查每个标签
            for t in features["tags"]:
                if tag_lower == t.lower():
                    results.append(photo_path)
                    break
        
        return results
    
    def search_by_person(self, person_name):
        """按人物名称搜索
        
        参数:
            person_name: 人物名称
        
        返回:
            匹配的照片路径列表
        """
        # 转换人物名称为小写以进行大小写不敏感的搜索
        person_lower = person_name.lower()
        
        # 初始化结果列表
        results = []
        
        # 遍历特征索引
        for photo_path, features in self.feature_index.items():
            # 检查每个人物
            for person in features["people"]:
                if person_lower == person.lower():
                    results.append(photo_path)
                    break
        
        return results
    
    def search_by_format(self, img_format):
        """按图像格式搜索
        
        参数:
            img_format: 图像格式（如JPEG, PNG等）
        
        返回:
            匹配的照片路径列表
        """
        # 转换格式名称为小写以进行大小写不敏感的搜索
        format_lower = img_format.lower()
        
        # 初始化结果列表
        results = []
        
        # 遍历特征索引
        for photo_path, features in self.feature_index.items():
            if format_lower == features["format"]:
                results.append(photo_path)
        
        return results
    
    def search_by_size(self, min_width=0, min_height=0, max_width=None, max_height=None):
        """按图像尺寸搜索
        
        参数:
            min_width: 最小宽度
            min_height: 最小高度
            max_width: 最大宽度
            max_height: 最大高度
        
        返回:
            匹配的照片路径列表
        """
        # 初始化结果列表
        results = []
        
        # 遍历特征索引
        for photo_path, features in self.feature_index.items():
            # 获取尺寸
            width = features["width"]
            height = features["height"]
            
            # 检查是否满足尺寸要求
            if width < min_width or height < min_height:
                continue
            
            if max_width is not None and width > max_width:
                continue
            
            if max_height is not None and height > max_height:
                continue
            
            # 匹配成功，添加到结果列表
            results.append(photo_path)
        
        return results
    
    def search_by_color(self, color, tolerance=30):
        """按颜色搜索
        
        参数:
            color: RGB颜色元组 (r, g, b)
            tolerance: 颜色容差
        
        返回:
            匹配的照片路径列表
        """
        # 初始化结果列表
        results = []
        
        # 遍历所有照片
        for photo_path in self.photo_manager.photos:
            try:
                # 检查照片是否包含指定颜色
                if self._photo_contains_color(photo_path, color, tolerance):
                    results.append(photo_path)
            except Exception as e:
                print(f"分析照片颜色失败 '{photo_path}': {str(e)}")
                continue
        
        return results
    
    def _photo_contains_color(self, photo_path, target_color, tolerance=30):
        """检查照片是否包含指定颜色
        
        参数:
            photo_path: 照片路径
            target_color: 目标RGB颜色元组 (r, g, b)
            tolerance: 颜色容差
        
        返回:
            是否包含指定颜色
        """
        try:
            # 加载图像并调整大小以提高性能
            img = Image.open(photo_path)
            img = img.resize((100, 100))  # 缩小图像以提高性能
            
            # 转换为RGB模式
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # 获取图像的像素数据
            pixels = list(img.getdata())
            
            # 计算颜色范围
            r_min, r_max = max(0, target_color[0] - tolerance), min(255, target_color[0] + tolerance)
            g_min, g_max = max(0, target_color[1] - tolerance), min(255, target_color[1] + tolerance)
            b_min, b_max = max(0, target_color[2] - tolerance), min(255, target_color[2] + tolerance)
            
            # 检查是否有足够多的像素在颜色范围内
            matching_pixels = 0
            total_pixels = len(pixels)
            
            for r, g, b in pixels:
                if (r_min <= r <= r_max) and (g_min <= g <= g_max) and (b_min <= b <= b_max):
                    matching_pixels += 1
            
            # 如果匹配的像素超过一定比例，则认为包含指定颜色
            # 这里使用5%作为阈值，可以根据需要调整
            return (matching_pixels / total_pixels) > 0.05
        except Exception as e:
            print(f"检查照片颜色失败 '{photo_path}': {str(e)}")
            return False
    
    def search_similar_photos(self, reference_photo_path, top_n=10):
        """搜索相似照片
        
        参数:
            reference_photo_path: 参考照片路径
            top_n: 返回的相似照片数量
        
        返回:
            相似照片路径列表，按相似度排序
        """
        # 初始化结果列表
        results = []
        
        try:
            # 获取参考照片的特征
            reference_features = self._extract_image_features(reference_photo_path)
            
            # 遍历所有照片
            for photo_path in self.photo_manager.photos:
                # 跳过参考照片本身
                if photo_path == reference_photo_path:
                    continue
                
                try:
                    # 获取当前照片的特征
                    current_features = self._extract_image_features(photo_path)
                    
                    # 计算相似度
                    similarity = self._calculate_similarity(reference_features, current_features)
                    
                    # 添加到结果列表
                    results.append((photo_path, similarity))
                except Exception as e:
                    print(f"提取照片特征失败 '{photo_path}': {str(e)}")
                    continue
            
            # 按相似度降序排序
            results.sort(key=lambda x: x[1], reverse=True)
            
            # 返回前top_n个结果
            return [photo_path for photo_path, _ in results[:top_n]]
        except Exception as e:
            print(f"搜索相似照片失败: {str(e)}")
            return []
    
    def _extract_image_features(self, photo_path):
        """提取图像特征
        
        参数:
            photo_path: 照片路径
        
        返回:
            特征向量
        """
        try:
            # 加载图像并调整大小以提高性能
            img = cv2.imread(photo_path)
            
            if img is None:
                raise Exception("无法读取图像")
            
            # 调整大小以提高性能
            img = cv2.resize(img, (128, 128))
            
            # 转换为HSV颜色空间
            hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
            
            # 计算颜色直方图特征
            hist_h = cv2.calcHist([hsv], [0], None, [16], [0, 180])
            hist_s = cv2.calcHist([hsv], [1], None, [16], [0, 256])
            hist_v = cv2.calcHist([hsv], [2], None, [16], [0, 256])
            
            # 归一化直方图
            hist_h = cv2.normalize(hist_h, hist_h).flatten()
            hist_s = cv2.normalize(hist_s, hist_s).flatten()
            hist_v = cv2.normalize(hist_v, hist_v).flatten()
            
            # 合并特征
            features = np.concatenate([hist_h, hist_s, hist_v])
            
            return features
        except Exception as e:
            print(f"提取图像特征失败 '{photo_path}': {str(e)}")
            return np.zeros(48)  # 返回零向量
    
    def _calculate_similarity(self, features1, features2):
        """计算两个特征向量的相似度
        
        参数:
            features1: 第一个特征向量
            features2: 第二个特征向量
        
        返回:
            相似度分数（0-1之间）
        """
        # 使用余弦相似度计算特征向量之间的相似度
        # 余弦相似度范围是-1到1，我们将其映射到0到1之间
        if np.linalg.norm(features1) == 0 or np.linalg.norm(features2) == 0:
            return 0.0
        
        cosine_similarity = np.dot(features1, features2) / (np.linalg.norm(features1) * np.linalg.norm(features2))
        
        # 将余弦相似度映射到0-1范围
        similarity = (cosine_similarity + 1) / 2
        
        return similarity
    
    def cluster_photos(self, num_clusters=5):
        """将照片聚类
        
        参数:
            num_clusters: 聚类数量
        
        返回:
            聚类结果，字典形式，键是聚类ID，值是属于该聚类的照片路径列表
        """
        # 初始化聚类结果
        clusters = {i: [] for i in range(num_clusters)}
        
        try:
            # 提取所有照片的特征
            photo_paths = []
            features_list = []
            
            for photo_path in self.photo_manager.photos:
                try:
                    features = self._extract_image_features(photo_path)
                    photo_paths.append(photo_path)
                    features_list.append(features)
                except Exception as e:
                    print(f"提取照片特征失败 '{photo_path}': {str(e)}")
                    continue
            
            if len(features_list) < num_clusters:
                # 如果照片数量少于聚类数量，调整聚类数量
                num_clusters = len(features_list)
                clusters = {i: [] for i in range(num_clusters)}
            
            # 使用K-means算法进行聚类
            kmeans = KMeans(n_clusters=num_clusters, random_state=42)
            labels = kmeans.fit_predict(features_list)
            
            # 整理聚类结果
            for i, label in enumerate(labels):
                clusters[label].append(photo_paths[i])
            
            return clusters
        except Exception as e:
            print(f"聚类照片失败: {str(e)}")
            # 返回空的聚类结果
            return clusters
    
    def refresh_index(self):
        """刷新特征索引"""
        # 清空现有索引
        self.feature_index = {}
        
        # 重新构建索引
        self._build_feature_index()
        
        return True
    
    def advanced_search(self, query=None, categories=None, tags=None, people=None, 
                       start_date=None, end_date=None, img_format=None,
                       min_width=0, min_height=0, max_width=None, max_height=None):
        """高级搜索（组合多种搜索条件）
        
        参数:
            query: 文本搜索关键词
            categories: 分类列表
            tags: 标签列表
            people: 人物列表
            start_date: 开始日期
            end_date: 结束日期
            img_format: 图像格式
            min_width: 最小宽度
            min_height: 最小高度
            max_width: 最大宽度
            max_height: 最大高度
        
        返回:
            匹配的照片路径列表
        """
        # 初始化结果集为所有照片
        results = set(self.photo_manager.photos)
        
        # 应用文本搜索
        if query:
            text_results = set(self.search_by_text(query))
            results = results.intersection(text_results)
        
        # 应用分类搜索
        if categories:
            category_results = set()
            for category in categories:
                category_results.update(self.search_by_category(category))
            results = results.intersection(category_results)
        
        # 应用标签搜索
        if tags:
            tag_results = set()
            for tag in tags:
                tag_results.update(self.search_by_tag(tag))
            results = results.intersection(tag_results)
        
        # 应用人物搜索
        if people:
            person_results = set()
            for person in people:
                person_results.update(self.search_by_person(person))
            results = results.intersection(person_results)
        
        # 应用日期搜索
        if start_date or end_date:
            date_results = set(self.search_by_date(start_date, end_date))
            results = results.intersection(date_results)
        
        # 应用格式搜索
        if img_format:
            format_results = set(self.search_by_format(img_format))
            results = results.intersection(format_results)
        
        # 应用尺寸搜索
        if min_width > 0 or min_height > 0 or max_width or max_height:
            size_results = set(self.search_by_size(min_width, min_height, max_width, max_height))
            results = results.intersection(size_results)
        
        # 转换为列表并返回
        return list(results)

if __name__ == "__main__":
    # 测试搜索引擎类
    import sys
    from photo_manager import PhotoManager
    from config import Config
    
    # 检查命令行参数
    if len(sys.argv) < 2:
        print("用法: python search_engine.py <搜索关键词>")
        sys.exit(1)
    
    # 获取搜索关键词
    search_query = sys.argv[1]
    
    # 创建配置对象
    config = Config()
    
    # 创建照片管理器
    photo_manager = PhotoManager(config)
    photo_manager.load_photos()
    
    # 创建搜索引擎
    search_engine = SearchEngine(photo_manager)
    
    # 执行文本搜索
    results = search_engine.search_by_text(search_query)
    
    print(f"搜索关键词 '{search_query}' 的结果:")
    for i, photo_path in enumerate(results):
        metadata = photo_manager.get_photo_metadata(photo_path)
        print(f"{i+1}. {metadata.get('filename')}")
    
    print(f"共找到 {len(results)} 张照片")
    
    # 执行日期搜索示例
    # 搜索最近30天的照片
    today = datetime.date.today()
    thirty_days_ago = today - datetime.timedelta(days=30)
    recent_photos = search_engine.search_by_date(start_date=thirty_days_ago.isoformat())
    print(f"\n最近30天的照片数量: {len(recent_photos)}")
    
    # 执行聚类示例
    print("\n正在对照片进行聚类...")
    clusters = search_engine.cluster_photos(num_clusters=3)
    for cluster_id, photos in clusters.items():
        print(f"聚类 {cluster_id}: {len(photos)} 张照片")