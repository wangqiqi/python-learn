#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
人脸识别模块

该模块负责照片中的人脸检测和人脸识别功能。
"""

import os
import json
import face_recognition
import numpy as np
import cv2
from PIL import Image
import pickle

class FaceRecognizer:
    """人脸识别器类"""
    
    def __init__(self, config):
        """初始化人脸识别器"""
        self.config = config
        self.known_faces = []  # 已知人脸的编码
        self.known_face_names = []  # 已知人脸的名称
        self.face_encodings_file = os.path.join(self.config.data_dir, "face_encodings.pkl")
        
        # 加载已有的人脸数据
        self._load_face_encodings()
    
    def _load_face_encodings(self):
        """从文件加载人脸编码数据"""
        if os.path.exists(self.face_encodings_file):
            try:
                with open(self.face_encodings_file, "rb") as f:
                    data = pickle.load(f)
                    self.known_faces = data.get("face_encodings", [])
                    self.known_face_names = data.get("face_names", [])
            except Exception as e:
                print(f"加载人脸编码数据失败: {str(e)}")
    
    def _save_face_encodings(self):
        """保存人脸编码数据到文件"""
        try:
            data = {
                "face_encodings": self.known_faces,
                "face_names": self.known_face_names
            }
            
            with open(self.face_encodings_file, "wb") as f:
                pickle.dump(data, f)
        except Exception as e:
            print(f"保存人脸编码数据失败: {str(e)}")
    
    def detect_faces(self, image_path):
        """检测照片中的人脸位置
        
        参数:
            image_path: 照片的路径
            
        返回:
            人脸位置列表，每个元素是(left, top, right, bottom)的元组
        """
        try:
            # 读取图像
            image = face_recognition.load_image_file(image_path)
            
            # 检测人脸位置
            face_locations = face_recognition.face_locations(image)
            
            # 转换为PIL的坐标系统（left, top, right, bottom）
            face_locations_pil = []
            for top, right, bottom, left in face_locations:
                face_locations_pil.append((left, top, right, bottom))
            
            return face_locations_pil
        except Exception as e:
            print(f"检测人脸失败 '{image_path}': {str(e)}")
            return []
    
    def recognize_faces(self, image_path):
        """识别照片中的人脸
        
        参数:
            image_path: 照片的路径
            
        返回:
            元组 (face_locations, face_names):
                face_locations: 人脸位置列表
                face_names: 对应的人脸名称列表
        """
        try:
            # 读取图像
            image = face_recognition.load_image_file(image_path)
            
            # 检测人脸位置
            face_locations = face_recognition.face_locations(image)
            
            # 如果没有人脸，直接返回
            if not face_locations:
                return [], []
            
            # 提取人脸编码
            face_encodings = face_recognition.face_encodings(image, face_locations)
            
            # 识别每张人脸
            face_names = []
            for face_encoding in face_encodings:
                # 与已知人脸进行比较
                matches = face_recognition.compare_faces(self.known_faces, face_encoding)
                name = "Unknown"
                
                # 如果找到匹配的人脸，使用最相似的那个人脸
                if True in matches:
                    first_match_index = matches.index(True)
                    name = self.known_face_names[first_match_index]
                else:
                    # 检查是否有足够相似的人脸
                    face_distances = face_recognition.face_distance(self.known_faces, face_encoding)
                    if face_distances.size > 0:
                        best_match_index = np.argmin(face_distances)
                        if face_distances[best_match_index] < self.config.face_recognition_tolerance:
                            name = self.known_face_names[best_match_index]
                
                face_names.append(name)
            
            # 转换为PIL的坐标系统
            face_locations_pil = []
            for top, right, bottom, left in face_locations:
                face_locations_pil.append((left, top, right, bottom))
            
            return face_locations_pil, face_names
        except Exception as e:
            print(f"识别人脸失败 '{image_path}': {str(e)}")
            return [], []
    
    def add_face(self, image_path, name):
        """添加一个新的人脸到已知人脸库
        
        参数:
            image_path: 包含单个人脸的图像路径
            name: 人脸的名称
        
        返回:
            是否添加成功
        """
        try:
            # 读取图像
            image = face_recognition.load_image_file(image_path)
            
            # 检测人脸位置
            face_locations = face_recognition.face_locations(image)
            
            # 确保只有一个人脸
            if len(face_locations) != 1:
                print(f"添加人脸失败: 图像应该只包含一个人脸，实际包含 {len(face_locations)} 个人脸")
                return False
            
            # 提取人脸编码
            face_encodings = face_recognition.face_encodings(image, face_locations)
            
            if not face_encodings:
                print("添加人脸失败: 无法提取人脸编码")
                return False
            
            # 添加到已知人脸库
            self.known_faces.append(face_encodings[0])
            self.known_face_names.append(name)
            
            # 保存人脸数据
            self._save_face_encodings()
            
            return True
        except Exception as e:
            print(f"添加人脸失败 '{image_path}': {str(e)}")
            return False
    
    def train_from_directory(self, directory):
        """从目录中训练人脸识别模型
        
        目录结构应该是: 目录/人名/照片.jpg
        
        参数:
            directory: 包含训练照片的目录
        
        返回:
            添加的人脸数量
        """
        try:
            # 检查目录是否存在
            if not os.path.exists(directory):
                print(f"训练目录不存在: {directory}")
                return 0
            
            # 支持的图像文件格式
            image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff'}
            
            # 统计添加的人脸数量
            added_count = 0
            
            # 遍历目录中的所有人名文件夹
            for person_name in os.listdir(directory):
                person_dir = os.path.join(directory, person_name)
                
                # 检查是否为目录
                if not os.path.isdir(person_dir):
                    continue
                
                # 遍历该人名下的所有图像文件
                for filename in os.listdir(person_dir):
                    # 获取文件扩展名
                    _, ext = os.path.splitext(filename.lower())
                    
                    # 检查是否为支持的图像格式
                    if ext in image_extensions:
                        image_path = os.path.join(person_dir, filename)
                        
                        # 添加人脸
                        if self.add_face(image_path, person_name):
                            added_count += 1
            
            # 保存人脸数据
            self._save_face_encodings()
            
            return added_count
        except Exception as e:
            print(f"训练模型失败 '{directory}': {str(e)}")
            return 0
    
    def draw_faces(self, image_path):
        """在照片上绘制人脸边框和名称
        
        参数:
            image_path: 照片的路径
        
        返回:
            处理后的图像（numpy数组）
        """
        try:
            # 读取图像
            image = cv2.imread(image_path)
            
            if image is None:
                print(f"无法读取图像 '{image_path}'")
                return None
            
            # 转换为RGB格式，因为face_recognition使用RGB
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # 检测人脸位置
            face_locations = face_recognition.face_locations(rgb_image)
            
            # 提取人脸编码
            face_encodings = face_recognition.face_encodings(rgb_image, face_locations)
            
            # 识别人脸
            face_names = []
            for face_encoding in face_encodings:
                # 与已知人脸进行比较
                matches = face_recognition.compare_faces(self.known_faces, face_encoding)
                name = "Unknown"
                
                # 如果找到匹配的人脸，使用最相似的那个人脸
                if True in matches:
                    first_match_index = matches.index(True)
                    name = self.known_face_names[first_match_index]
                else:
                    # 检查是否有足够相似的人脸
                    face_distances = face_recognition.face_distance(self.known_faces, face_encoding)
                    if face_distances.size > 0:
                        best_match_index = np.argmin(face_distances)
                        if face_distances[best_match_index] < self.config.face_recognition_tolerance:
                            name = self.known_face_names[best_match_index]
                
                face_names.append(name)
            
            # 绘制人脸边框和名称
            for (top, right, bottom, left), name in zip(face_locations, face_names):
                # 绘制人脸边框（绿色，线宽2）
                cv2.rectangle(image, (left, top), (right, bottom), (0, 255, 0), 2)
                
                # 绘制名称标签的背景
                cv2.rectangle(image, (left, bottom - 35), (right, bottom), (0, 255, 0), cv2.FILLED)
                
                # 添加名称文本（白色，字体大小1，线宽2）
                font = cv2.FONT_HERSHEY_DUPLEX
                cv2.putText(image, name, (left + 6, bottom - 6), font, 1.0, (255, 255, 255), 2)
            
            return image
        except Exception as e:
            print(f"绘制人脸失败 '{image_path}': {str(e)}")
            return None
    
    def get_recognition_accuracy(self, test_directory):
        """评估人脸识别的准确率
        
        测试目录结构应该是: 目录/正确人名/照片.jpg
        
        参数:
            test_directory: 包含测试照片的目录
        
        返回:
            准确率（0-1之间的浮点数）
        """
        try:
            # 检查目录是否存在
            if not os.path.exists(test_directory):
                print(f"测试目录不存在: {test_directory}")
                return 0.0
            
            # 支持的图像文件格式
            image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff'}
            
            # 统计正确识别和总识别的数量
            correct_count = 0
            total_count = 0
            
            # 遍历测试目录中的所有人名文件夹
            for correct_name in os.listdir(test_directory):
                person_dir = os.path.join(test_directory, correct_name)
                
                # 检查是否为目录
                if not os.path.isdir(person_dir):
                    continue
                
                # 遍历该人名下的所有图像文件
                for filename in os.listdir(person_dir):
                    # 获取文件扩展名
                    _, ext = os.path.splitext(filename.lower())
                    
                    # 检查是否为支持的图像格式
                    if ext in image_extensions:
                        image_path = os.path.join(person_dir, filename)
                        
                        # 识别人脸
                        _, face_names = self.recognize_faces(image_path)
                        
                        # 如果识别到人脸，检查是否正确
                        if face_names:
                            # 只检查第一张人脸（假设每张照片只有一个人脸）
                            if face_names[0] == correct_name:
                                correct_count += 1
                            total_count += 1
            
            # 计算准确率
            if total_count == 0:
                return 0.0
            
            return correct_count / total_count
        except Exception as e:
            print(f"评估准确率失败 '{test_directory}': {str(e)}")
            return 0.0
    
    def get_known_people(self):
        """获取已识别的所有人名
        
        返回:
            人名列表
        """
        # 使用集合去重，然后排序
        return sorted(list(set(self.known_face_names)))
    
    def rename_person(self, old_name, new_name):
        """重命名一个人
        
        参数:
            old_name: 旧名称
            new_name: 新名称
        
        返回:
            是否重命名成功
        """
        try:
            # 检查旧名称是否存在
            if old_name not in self.known_face_names:
                print(f"重命名失败: 找不到名称 '{old_name}'")
                return False
            
            # 更新所有人脸名称
            for i in range(len(self.known_face_names)):
                if self.known_face_names[i] == old_name:
                    self.known_face_names[i] = new_name
            
            # 保存更新后的人脸数据
            self._save_face_encodings()
            
            return True
        except Exception as e:
            print(f"重命名失败: {str(e)}")
            return False
    
    def delete_person(self, name):
        """删除一个人
        
        参数:
            name: 要删除的人名
        
        返回:
            是否删除成功
        """
        try:
            # 检查名称是否存在
            if name not in self.known_face_names:
                print(f"删除失败: 找不到名称 '{name}'")
                return False
            
            # 创建新的列表，排除要删除的人
            new_known_faces = []
            new_known_face_names = []
            
            for face, face_name in zip(self.known_faces, self.known_face_names):
                if face_name != name:
                    new_known_faces.append(face)
                    new_known_face_names.append(face_name)
            
            # 更新人脸数据
            self.known_faces = new_known_faces
            self.known_face_names = new_known_face_names
            
            # 保存更新后的人脸数据
            self._save_face_encodings()
            
            return True
        except Exception as e:
            print(f"删除失败: {str(e)}")
            return False
    
    def clear_all_faces(self):
        """清除所有已知人脸数据
        
        返回:
            是否清除成功
        """
        try:
            # 清空人脸数据
            self.known_faces = []
            self.known_face_names = []
            
            # 删除人脸编码文件
            if os.path.exists(self.face_encodings_file):
                os.remove(self.face_encodings_file)
            
            return True
        except Exception as e:
            print(f"清除人脸数据失败: {str(e)}")
            return False
    
    def process_batch(self, image_paths):
        """批量处理多张照片
        
        参数:
            image_paths: 照片路径列表
        
        返回:
            处理结果字典，键是照片路径，值是(face_locations, face_names)元组
        """
        # 初始化结果字典
        results = {}
        
        # 遍历每张照片
        for image_path in image_paths:
            try:
                # 识别人脸
                face_locations, face_names = self.recognize_faces(image_path)
                
                # 保存结果
                results[image_path] = (face_locations, face_names)
            except Exception as e:
                print(f"批量处理失败 '{image_path}': {str(e)}")
                results[image_path] = ([], [])
        
        return results

if __name__ == "__main__":
    # 测试人脸识别类
    from config import Config
    config = Config()
    face_recognizer = FaceRecognizer(config)
    
    # 打印已知人物
    print("已知人物:")
    for person in face_recognizer.get_known_people():
        print(f"- {person}")
    
    # 提示用户可以进行的操作
    print("\n可用操作:")
    print("1. 检测人脸")
    print("2. 识别人脸")
    print("3. 添加新的人脸")
    print("4. 从目录训练")
    print("5. 退出")
    
    # 获取用户输入
    choice = input("请输入操作编号: ")
    
    if choice == "1":
        image_path = input("请输入图像路径: ")
        face_locations = face_recognizer.detect_faces(image_path)
        print(f"检测到 {len(face_locations)} 个人脸")
        for i, (left, top, right, bottom) in enumerate(face_locations):
            print(f"人脸 {i+1}: 左上角({left}, {top}), 右下角({right}, {bottom})")
    
    elif choice == "2":
        image_path = input("请输入图像路径: ")
        face_locations, face_names = face_recognizer.recognize_faces(image_path)
        print(f"检测到 {len(face_locations)} 个人脸")
        for i, (location, name) in enumerate(zip(face_locations, face_names)):
            left, top, right, bottom = location
            print(f"人脸 {i+1}: 左上角({left}, {top}), 右下角({right}, {bottom}), 名称: {name}")
    
    elif choice == "3":
        image_path = input("请输入包含单个人脸的图像路径: ")
        name = input("请输入人名: ")
        if face_recognizer.add_face(image_path, name):
            print("添加成功!")
        else:
            print("添加失败!")
    
    elif choice == "4":
        directory = input("请输入包含训练照片的目录路径: ")
        added_count = face_recognizer.train_from_directory(directory)
        print(f"成功添加 {added_count} 个人脸!")
    
    print("程序已退出。")