#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AI项目代码示例
此文件包含多种人工智能应用的示例代码，包括：
1. 图像分类应用
2. 自然语言处理应用
3. 推荐系统应用
4. 预测分析应用
5. 机器学习基础算法

使用方法：
    python 05-ai_project_examples.py --app <应用名称>

应用名称可以是：image_classification, nlp_sentiment, recommendation, prediction, ml_basics
"""

import os
import sys
import argparse
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import random
from datetime import datetime

# 设置随机种子以保证结果可复现
random.seed(42)
np.random.seed(42)

class AIProjectExamples:
    """AI项目代码示例集合"""
    
    def __init__(self):
        """初始化AI项目示例"""
        # 检查是否安装了必要的依赖库
        self.check_dependencies()
        # 创建数据目录
        self.data_dir = "data"
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def check_dependencies(self):
        """检查是否安装了必要的依赖库"""
        try:
            import sklearn
        except ImportError:
            print("请安装scikit-learn: pip install scikit-learn")
            
        try:
            import tensorflow
        except ImportError:
            print("警告: TensorFlow未安装，部分图像分类功能将不可用")
            
        try:
            import nltk
        except ImportError:
            print("警告: NLTK未安装，部分NLP功能将不可用")
            
        try:
            import surprise
        except ImportError:
            print("警告: Surprise未安装，推荐系统功能将不可用")
    
    def generate_sample_data(self, data_type="image", size=100):
        """生成示例数据
        
        Args:
            data_type: 数据类型，可以是'image', 'text', 'ratings', 'timeseries'
            size: 生成的数据量
            
        Returns:
            生成的数据文件路径
        """
        print(f"正在生成{data_type}类型的示例数据...")
        
        if data_type == "image":
            # 生成图像分类的示例数据
            # 实际使用时，这里会生成图像文件
            # 为了简化，我们这里只生成标签文件
            labels = [random.randint(0, 9) for _ in range(size)]
            df = pd.DataFrame({'image_id': range(size), 'label': labels})
            file_path = os.path.join(self.data_dir, "image_labels.csv")
            df.to_csv(file_path, index=False)
            print(f"已生成图像标签文件: {file_path}")
            return file_path
        
        elif data_type == "text":
            # 生成文本情感分析的示例数据
            positive_sentences = [
                "I love this product!",
                "This is amazing!",
                "Best purchase ever!",
                "Highly recommended.",
                "Excellent quality!"
            ]
            
            negative_sentences = [
                "I hate this product.",
                "Terrible experience.",
                "Worst purchase ever.",
                "Not recommended.",
                "Poor quality."
            ]
            
            texts = []
            sentiments = []
            
            for _ in range(size//2):
                texts.append(random.choice(positive_sentences))
                sentiments.append(1)
                
            for _ in range(size//2):
                texts.append(random.choice(negative_sentences))
                sentiments.append(0)
            
            # 打乱顺序
            combined = list(zip(texts, sentiments))
            random.shuffle(combined)
            texts, sentiments = zip(*combined)
            
            df = pd.DataFrame({'text': texts, 'sentiment': sentiments})
            file_path = os.path.join(self.data_dir, "sentiment_data.csv")
            df.to_csv(file_path, index=False)
            print(f"已生成情感分析数据文件: {file_path}")
            return file_path
        
        elif data_type == "ratings":
            # 生成推荐系统的评分数据
            user_ids = [random.randint(1, 50) for _ in range(size)]
            item_ids = [random.randint(1, 100) for _ in range(size)]
            ratings = [random.randint(1, 5) for _ in range(size)]
            
            df = pd.DataFrame({'user_id': user_ids, 'item_id': item_ids, 'rating': ratings})
            file_path = os.path.join(self.data_dir, "ratings.csv")
            df.to_csv(file_path, index=False)
            print(f"已生成评分数据文件: {file_path}")
            return file_path
        
        elif data_type == "timeseries":
            # 生成时间序列预测的数据
            dates = pd.date_range(start="2023-01-01", periods=size)
            # 生成带趋势和噪声的时间序列数据
            values = np.linspace(10, 100, size) + np.random.normal(0, 10, size)
            
            df = pd.DataFrame({'date': dates, 'value': values})
            file_path = os.path.join(self.data_dir, "timeseries_data.csv")
            df.to_csv(file_path, index=False)
            print(f"已生成时间序列数据文件: {file_path}")
            return file_path
        
        else:
            raise ValueError("不支持的数据类型，请选择'image', 'text', 'ratings'或'timeseries'")
    
    def image_classification_example(self):
        """图像分类应用示例"""
        print("\n==== 图像分类应用示例 ====")
        
        try:
            import tensorflow as tf
            from tensorflow.keras.models import Sequential
            from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
            
            print("1. 正在构建简单的图像分类模型...")
            
            # 构建一个简单的CNN模型
            model = Sequential([
                Conv2D(32, (3, 3), activation='relu', input_shape=(32, 32, 3)),
                MaxPooling2D(2, 2),
                Conv2D(64, (3, 3), activation='relu'),
                MaxPooling2D(2, 2),
                Conv2D(128, (3, 3), activation='relu'),
                MaxPooling2D(2, 2),
                Flatten(),
                Dropout(0.5),
                Dense(128, activation='relu'),
                Dense(10, activation='softmax')
            ])
            
            # 编译模型
            model.compile(optimizer='adam',
                         loss='sparse_categorical_crossentropy',
                         metrics=['accuracy'])
            
            print("2. 模型架构:")
            model.summary()
            
            # 加载CIFAR-10数据集进行演示
            print("3. 正在加载CIFAR-10数据集...")
            (train_images, train_labels), (test_images, test_labels) = tf.keras.datasets.cifar10.load_data()
            
            # 数据预处理
            train_images = train_images / 255.0
            test_images = test_images / 255.0
            
            # 定义类别名称
            class_names = ['airplane', 'automobile', 'bird', 'cat', 'deer',
                          'dog', 'frog', 'horse', 'ship', 'truck']
            
            # 简单训练模型（仅用于演示）
            print("4. 开始训练模型（仅训练1个epoch用于演示）...")
            model.fit(train_images[:1000], train_labels[:1000], epochs=1, validation_split=0.1)
            
            # 评估模型
            print("5. 评估模型性能...")
            test_loss, test_acc = model.evaluate(test_images[:100], test_labels[:100], verbose=2)
            print(f"测试准确率: {test_acc:.4f}")
            
            # 保存模型
            model_path = os.path.join(self.data_dir, "image_classifier_model.h5")
            model.save(model_path)
            print(f"6. 模型已保存至: {model_path}")
            
            print("\n图像分类应用示例完成！")
            
        except ImportError:
            print("错误: 无法运行图像分类示例，因为未安装TensorFlow。")
            print("请运行: pip install tensorflow")
        except Exception as e:
            print(f"运行图像分类示例时出错: {str(e)}")
    
    def nlp_sentiment_analysis_example(self):
        """自然语言处理-情感分析示例"""
        print("\n==== 自然语言处理-情感分析示例 ====")
        
        try:
            import nltk
            from sklearn.feature_extraction.text import TfidfVectorizer
            from sklearn.model_selection import train_test_split
            from sklearn.naive_bayes import MultinomialNB
            from sklearn.metrics import accuracy_score, classification_report
            
            # 下载必要的NLTK资源
            print("1. 正在下载必要的NLTK资源...")
            nltk.download('stopwords', quiet=True)
            nltk.download('wordnet', quiet=True)
            nltk.download('punkt', quiet=True)
            
            # 生成示例数据
            data_file = self.generate_sample_data(data_type="text", size=200)
            
            # 加载数据
            print("2. 加载情感分析数据...")
            data = pd.read_csv(data_file)
            
            # 简单的文本预处理
            print("3. 预处理文本数据...")
            stop_words = set(nltk.corpus.stopwords.words('english'))
            lemmatizer = nltk.stem.WordNetLemmatizer()
            
            def preprocess_text(text):
                # 转换为小写
                text = text.lower()
                # 分词
                words = nltk.word_tokenize(text)
                # 移除停用词和非字母字符
                words = [word for word in words if word.isalpha() and word not in stop_words]
                # 词形还原
                words = [lemmatizer.lemmatize(word) for word in words]
                return ' '.join(words)
            
            data['processed_text'] = data['text'].apply(preprocess_text)
            
            # 特征提取
            print("4. 提取文本特征...")
            vectorizer = TfidfVectorizer(max_features=1000)
            X = vectorizer.fit_transform(data['processed_text'])
            y = data['sentiment']
            
            # 划分训练集和测试集
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            # 训练模型
            print("5. 训练情感分析模型...")
            model = MultinomialNB()
            model.fit(X_train, y_train)
            
            # 评估模型
            print("6. 评估模型性能...")
            y_pred = model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            print(f"准确率: {accuracy:.4f}")
            print("分类报告:")
            print(classification_report(y_test, y_pred))
            
            # 测试模型
            print("7. 测试模型预测...")
            test_sentences = [
                "This product is amazing!",
                "I really hate this service.",
                "It's okay, not great but not terrible."
            ]
            
            for sentence in test_sentences:
                processed = preprocess_text(sentence)
                vec = vectorizer.transform([processed])
                prediction = model.predict(vec)[0]
                sentiment = "正面" if prediction == 1 else "负面"
                print(f"句子: '{sentence}' -> 情感: {sentiment}")
            
            print("\n自然语言处理-情感分析示例完成！")
            
        except ImportError:
            print("错误: 无法运行情感分析示例，因为未安装必要的库。")
            print("请运行: pip install nltk scikit-learn pandas")
        except Exception as e:
            print(f"运行情感分析示例时出错: {str(e)}")
    
    def recommendation_system_example(self):
        """推荐系统应用示例"""
        print("\n==== 推荐系统应用示例 ====")
        
        try:
            from surprise import Dataset, Reader, KNNBasic
            from surprise.model_selection import train_test_split
            from surprise import accuracy
            
            # 生成示例数据
            data_file = self.generate_sample_data(data_type="ratings", size=500)
            
            # 加载数据
            print("1. 加载评分数据...")
            data = pd.read_csv(data_file)
            
            # 定义Reader对象
            reader = Reader(rating_scale=(1, 5))
            
            # 加载数据到Surprise
            print("2. 准备数据用于模型训练...")
            data_surprise = Dataset.load_from_df(data[['user_id', 'item_id', 'rating']], reader)
            
            # 划分训练集和测试集
            trainset, testset = train_test_split(data_surprise, test_size=0.2, random_state=42)
            
            # 训练模型
            print("3. 训练协同过滤推荐模型...")
            model = KNNBasic(sim_options={'name': 'cosine', 'user_based': True})
            model.fit(trainset)
            
            # 评估模型
            print("4. 评估模型性能...")
            predictions = model.test(testset)
            rmse = accuracy.rmse(predictions)
            print(f"RMSE: {rmse:.4f}")
            
            # 为用户生成推荐
            print("5. 为用户生成推荐...")
            def get_recommendations(user_id, n=5):
                # 获取所有物品
                all_items = set(data['item_id'].unique())
                # 获取用户已评分的物品
                user_rated_items = set(data[data['user_id'] == user_id]['item_id'])
                # 获取用户未评分的物品
                items_to_predict = list(all_items - user_rated_items)
                
                # 为每个未评分的物品生成预测评分
                predictions = []
                for item_id in items_to_predict[:50]:  # 仅考虑前50个物品以加快速度
                    pred = model.predict(user_id, item_id)
                    predictions.append((item_id, pred.est))
                
                # 按预测评分排序并返回前n个
                predictions.sort(key=lambda x: x[1], reverse=True)
                return predictions[:n]
            
            # 为随机选择的用户生成推荐
            sample_user_id = random.choice(data['user_id'].unique())
            recommendations = get_recommendations(sample_user_id, n=5)
            
            print(f"为用户 {sample_user_id} 推荐的前5个物品:")
            for item_id, predicted_rating in recommendations:
                print(f"物品ID: {item_id}, 预测评分: {predicted_rating:.2f}")
            
            print("\n推荐系统应用示例完成！")
            
        except ImportError:
            print("错误: 无法运行推荐系统示例，因为未安装必要的库。")
            print("请运行: pip install scikit-surprise pandas")
        except Exception as e:
            print(f"运行推荐系统示例时出错: {str(e)}")
    
    def time_series_prediction_example(self):
        """时间序列预测示例"""
        print("\n==== 时间序列预测示例 ====")
        
        try:
            from sklearn.linear_model import LinearRegression
            from sklearn.metrics import mean_squared_error
            
            # 生成示例数据
            data_file = self.generate_sample_data(data_type="timeseries", size=365)
            
            # 加载数据
            print("1. 加载时间序列数据...")
            data = pd.read_csv(data_file)
            data['date'] = pd.to_datetime(data['date'])
            
            # 创建时间特征
            print("2. 创建时间特征...")
            data['day_of_year'] = data['date'].dt.dayofyear
            data['month'] = data['date'].dt.month
            
            # 可视化数据
            print("3. 可视化时间序列数据...")
            plt.figure(figsize=(10, 6))
            plt.plot(data['date'], data['value'])
            plt.title('时间序列数据')
            plt.xlabel('日期')
            plt.ylabel('数值')
            plt.grid(True)
            
            # 保存图表
            chart_path = os.path.join(self.data_dir, "timeseries_chart.png")
            plt.savefig(chart_path)
            print(f"图表已保存至: {chart_path}")
            
            # 准备训练数据
            print("4. 准备训练数据...")
            # 使用前300天作为训练数据，后65天作为测试数据
            train_data = data[:300]
            test_data = data[300:]
            
            # 特征和标签
            X_train = train_data[['day_of_year', 'month']]
            y_train = train_data['value']
            X_test = test_data[['day_of_year', 'month']]
            y_test = test_data['value']
            
            # 训练线性回归模型
            print("5. 训练时间序列预测模型...")
            model = LinearRegression()
            model.fit(X_train, y_train)
            
            # 预测
            print("6. 进行预测并评估模型...")
            y_pred = model.predict(X_test)
            
            # 评估模型
            mse = mean_squared_error(y_test, y_pred)
            rmse = np.sqrt(mse)
            print(f"测试集RMSE: {rmse:.4f}")
            
            # 可视化预测结果
            print("7. 可视化预测结果...")
            plt.figure(figsize=(10, 6))
            plt.plot(train_data['date'], train_data['value'], label='训练数据')
            plt.plot(test_data['date'], test_data['value'], label='真实值')
            plt.plot(test_data['date'], y_pred, label='预测值', linestyle='--')
            plt.title('时间序列预测结果')
            plt.xlabel('日期')
            plt.ylabel('数值')
            plt.legend()
            plt.grid(True)
            
            # 保存预测图表
            pred_chart_path = os.path.join(self.data_dir, "timeseries_prediction.png")
            plt.savefig(pred_chart_path)
            print(f"预测图表已保存至: {pred_chart_path}")
            
            print("\n时间序列预测示例完成！")
            
        except ImportError:
            print("错误: 无法运行时间序列预测示例，因为未安装必要的库。")
            print("请运行: pip install scikit-learn pandas matplotlib numpy")
        except Exception as e:
            print(f"运行时间序列预测示例时出错: {str(e)}")
    
    def ml_basics_example(self):
        """机器学习基础算法示例"""
        print("\n==== 机器学习基础算法示例 ====")
        
        try:
            from sklearn.datasets import load_iris, make_classification
            from sklearn.model_selection import train_test_split, cross_val_score
            from sklearn.preprocessing import StandardScaler
            from sklearn.linear_model import LogisticRegression
            from sklearn.tree import DecisionTreeClassifier
            from sklearn.ensemble import RandomForestClassifier
            from sklearn.svm import SVC
            from sklearn.neighbors import KNeighborsClassifier
            from sklearn.metrics import classification_report, confusion_matrix
            
            # 加载数据集
            print("1. 加载鸢尾花数据集...")
            iris = load_iris()
            X, y = iris.data, iris.target
            
            # 划分训练集和测试集
            print("2. 划分训练集和测试集...")
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            # 数据标准化
            print("3. 数据标准化处理...")
            scaler = StandardScaler()
            X_train_scaled = scaler.fit_transform(X_train)
            X_test_scaled = scaler.transform(X_test)
            
            # 定义多种分类算法
            print("4. 定义多种分类算法...")
            algorithms = {
                "逻辑回归": LogisticRegression(max_iter=1000),
                "决策树": DecisionTreeClassifier(),
                "随机森林": RandomForestClassifier(),
                "支持向量机": SVC(),
                "K最近邻": KNeighborsClassifier()
            }
            
            # 训练和评估每种算法
            print("5. 训练和评估每种算法...")
            results = []
            
            for name, model in algorithms.items():
                # 交叉验证
                cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=5)
                cv_mean = cv_scores.mean()
                
                # 训练模型
                model.fit(X_train_scaled, y_train)
                
                # 在测试集上评估
                test_score = model.score(X_test_scaled, y_test)
                
                results.append({"算法": name, "交叉验证得分": cv_mean, "测试集得分": test_score})
                
                print(f"{name}: 交叉验证得分 = {cv_mean:.4f}, 测试集得分 = {test_score:.4f}")
            
            # 可视化结果
            print("6. 可视化算法性能比较...")
            results_df = pd.DataFrame(results)
            
            plt.figure(figsize=(12, 6))
            plt.bar(results_df['算法'], results_df['交叉验证得分'], width=0.3, label='交叉验证得分')
            plt.bar(results_df['算法'].apply(lambda x: x + ' '), results_df['测试集得分'], width=0.3, label='测试集得分')
            plt.title('不同算法性能比较')
            plt.xlabel('算法')
            plt.ylabel('准确率')
            plt.ylim(0.8, 1.0)
            plt.legend()
            plt.grid(True, axis='y')
            
            # 保存图表
            algo_chart_path = os.path.join(self.data_dir, "algorithm_comparison.png")
            plt.savefig(algo_chart_path)
            print(f"算法比较图表已保存至: {algo_chart_path}")
            
            # 使用随机森林进行更详细的评估
            print("7. 使用随机森林进行更详细的评估...")
            rf_model = RandomForestClassifier()
            rf_model.fit(X_train_scaled, y_train)
            y_pred = rf_model.predict(X_test_scaled)
            
            print("混淆矩阵:")
            print(confusion_matrix(y_test, y_pred))
            
            print("分类报告:")
            print(classification_report(y_test, y_pred, target_names=iris.target_names))
            
            # 特征重要性分析
            print("8. 特征重要性分析...")
            feature_importance = pd.DataFrame({
                '特征': iris.feature_names,
                '重要性': rf_model.feature_importances_
            }).sort_values('重要性', ascending=False)
            
            print("特征重要性排序:")
            print(feature_importance)
            
            print("\n机器学习基础算法示例完成！")
            
        except ImportError:
            print("错误: 无法运行机器学习基础算法示例，因为未安装必要的库。")
            print("请运行: pip install scikit-learn pandas matplotlib numpy")
        except Exception as e:
            print(f"运行机器学习基础算法示例时出错: {str(e)}")


def main():
    """主函数"""
    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(description='AI项目代码示例')
    parser.add_argument('--app', type=str, default='all',
                       help='要运行的应用示例: image_classification, nlp_sentiment, recommendation, prediction, ml_basics, all')
    
    # 解析命令行参数
    args = parser.parse_args()
    
    # 创建AI项目示例对象
    ai_examples = AIProjectExamples()
    
    # 根据参数运行相应的示例
    if args.app == 'image_classification' or args.app == 'all':
        ai_examples.image_classification_example()
        
    if args.app == 'nlp_sentiment' or args.app == 'all':
        ai_examples.nlp_sentiment_analysis_example()
        
    if args.app == 'recommendation' or args.app == 'all':
        ai_examples.recommendation_system_example()
        
    if args.app == 'prediction' or args.app == 'all':
        ai_examples.time_series_prediction_example()
        
    if args.app == 'ml_basics' or args.app == 'all':
        ai_examples.ml_basics_example()
        
    # 如果参数不正确，显示帮助信息
    if args.app not in ['image_classification', 'nlp_sentiment', 'recommendation', 'prediction', 'ml_basics', 'all']:
        parser.print_help()


if __name__ == "__main__":
    main()