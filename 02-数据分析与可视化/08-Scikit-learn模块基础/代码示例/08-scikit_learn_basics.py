#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Scikit-learn模块基础代码示例

本文件包含Scikit-learn的常用功能和算法示例，包括数据预处理、特征工程、分类、回归、聚类、模型评估等内容。
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn import datasets
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, MinMaxScaler, OneHotEncoder, SimpleImputer
from sklearn.feature_selection import SelectFromModel, VarianceThreshold
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.svm import SVC, SVR
from sklearn.cluster import KMeans, DBSCAN
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.metrics import confusion_matrix, classification_report, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 设置随机种子，确保结果可重现
np.random.seed(42)


# ========================== 数据预处理与特征工程 ==========================

def data_preprocessing_example():
    """数据预处理与特征工程示例"""
    print("===== 数据预处理与特征工程示例 ======")
    
    # 加载示例数据集
    X, y = datasets.load_breast_cancer(return_X_y=True)
    print(f"原始数据形状: X={X.shape}, y={y.shape}")
    
    # 1. 处理缺失值
    # 为了演示，我们手动创建一些缺失值
    X_with_nan = X.copy()
    # 在10%的数据中随机设置缺失值
    mask = np.random.rand(*X_with_nan.shape) < 0.1
    X_with_nan[mask] = np.nan
    
    # 使用SimpleImputer填充缺失值
    imputer = SimpleImputer(strategy='mean')
    X_imputed = imputer.fit_transform(X_with_nan)
    print(f"处理缺失值后的数据形状: {X_imputed.shape}")
    
    # 2. 特征缩放 - 标准化
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_imputed)
    print(f"标准化后的数据均值: {X_scaled.mean(axis=0).mean():.4f}")
    print(f"标准化后的数据标准差: {X_scaled.std(axis=0).mean():.4f}")
    
    # 3. 特征选择
    # 基于方差的特征选择
    selector_variance = VarianceThreshold(threshold=0.1)
    X_selected_variance = selector_variance.fit_transform(X_scaled)
    print(f"基于方差选择后的特征数量: {X_selected_variance.shape[1]}")
    
    # 基于模型的特征选择
    selector_model = SelectFromModel(RandomForestClassifier(n_estimators=100, random_state=42))
    X_selected_model = selector_model.fit_transform(X_scaled, y)
    print(f"基于模型选择后的特征数量: {X_selected_model.shape[1]}")
    
    # 4. 降维 - PCA
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_scaled)
    print(f"PCA降维后的数据形状: {X_pca.shape}")
    
    # 可视化PCA结果
    plt.figure(figsize=(10, 6))
    plt.scatter(X_pca[:, 0], X_pca[:, 1], c=y, cmap='viridis')
    plt.title('PCA降维结果可视化')
    plt.xlabel('主成分1')
    plt.ylabel('主成分2')
    plt.colorbar(label='类别')
    plt.grid(True)
    plt.tight_layout()
    plt.show()


# ========================== 分类算法示例 ==========================

def classification_example():
    """分类算法示例"""
    print("\n===== 分类算法示例 ======")
    
    # 加载示例数据集
    X, y = datasets.load_breast_cancer(return_X_y=True)
    
    # 数据分割
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # 数据标准化
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 定义分类器列表
    classifiers = {
        '逻辑回归': LogisticRegression(random_state=42),
        '决策树': DecisionTreeClassifier(max_depth=5, random_state=42),
        '随机森林': RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42),
        '支持向量机': SVC(kernel='rbf', C=1.0, gamma='scale', probability=True, random_state=42)
    }
    
    # 训练和评估每个分类器
    results = {}
    
    for name, clf in classifiers.items():
        # 训练模型
        clf.fit(X_train_scaled, y_train)
        
        # 预测
        y_pred = clf.predict(X_test_scaled)
        
        # 评估模型
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        
        # 存储结果
        results[name] = {
            '准确率': accuracy,
            '精确率': precision,
            '召回率': recall,
            'F1分数': f1
        }
        
        # 打印评估结果
        print(f"\n{name}评估结果:")
        print(f"准确率: {accuracy:.4f}")
        print(f"精确率: {precision:.4f}")
        print(f"召回率: {recall:.4f}")
        print(f"F1分数: {f1:.4f}")
        
        # 绘制混淆矩阵
        cm = confusion_matrix(y_test, y_pred)
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
        plt.title(f'{name}混淆矩阵')
        plt.xlabel('预测类别')
        plt.ylabel('真实类别')
        plt.tight_layout()
        plt.show()
    
    # 可视化不同分类器的性能比较
    plt.figure(figsize=(12, 8))
    metrics = list(results[list(results.keys())[0]].keys())
    
    for metric in metrics:
        values = [results[clf][metric] for clf in classifiers.keys()]
        plt.plot(list(classifiers.keys()), values, marker='o', label=metric)
    
    plt.title('不同分类器性能比较')
    plt.xlabel('分类器')
    plt.ylabel('分数')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


# ========================== 回归算法示例 ==========================

def regression_example():
    """回归算法示例"""
    print("\n===== 回归算法示例 ======")
    
    # 加载示例数据集
    X, y = datasets.load_boston(return_X_y=True)  # 注意：在较新版本的sklearn中，load_boston已被移除
    
    # 如果load_boston不可用，使用make_regression生成数据
    if X is None or y is None:
        print("load_boston数据集不可用，使用make_regression生成数据...")
        X, y = datasets.make_regression(n_samples=1000, n_features=10, noise=10, random_state=42)
    
    # 数据分割
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # 数据标准化
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 定义回归器列表
    regressors = {
        '线性回归': LinearRegression(),
        '决策树回归': DecisionTreeRegressor(max_depth=5, random_state=42),
        '随机森林回归': RandomForestRegressor(n_estimators=100, max_depth=5, random_state=42),
        '支持向量机回归': SVR(kernel='rbf', C=1.0, gamma='scale')
    }
    
    # 训练和评估每个回归器
    results = {}
    
    for name, reg in regressors.items():
        # 训练模型
        reg.fit(X_train_scaled, y_train)
        
        # 预测
        y_pred = reg.predict(X_test_scaled)
        
        # 评估模型
        mse = mean_squared_error(y_test, y_pred)
        rmse = mean_squared_error(y_test, y_pred, squared=False)
        r2 = r2_score(y_test, y_pred)
        
        # 存储结果
        results[name] = {
            '均方误差(MSE)': mse,
            '均方根误差(RMSE)': rmse,
            '决定系数(R²)': r2
        }
        
        # 打印评估结果
        print(f"\n{name}评估结果:")
        print(f"均方误差(MSE): {mse:.4f}")
        print(f"均方根误差(RMSE): {rmse:.4f}")
        print(f"决定系数(R²): {r2:.4f}")
        
        # 绘制预测值vs真实值
        plt.figure(figsize=(8, 6))
        plt.scatter(y_test, y_pred)
        plt.plot([min(y_test), max(y_test)], [min(y_test), max(y_test)], 'r--')
        plt.title(f'{name} - 预测值 vs 真实值')
        plt.xlabel('真实值')
        plt.ylabel('预测值')
        plt.grid(True)
        plt.tight_layout()
        plt.show()
    
    # 可视化不同回归器的性能比较（MSE和RMSE越低越好，R²越高越好）
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    metrics = list(results[list(results.keys())[0]].keys())
    
    for i, metric in enumerate(metrics):
        values = [results[reg][metric] for reg in regressors.keys()]
        axes[i].bar(list(regressors.keys()), values)
        axes[i].set_title(f'{metric}比较')
        axes[i].set_xlabel('回归器')
        axes[i].set_ylabel(metric)
        axes[i].tick_params(axis='x', rotation=45)
        axes[i].grid(True, axis='y')
    
    plt.tight_layout()
    plt.show()


# ========================== 聚类算法示例 ==========================

def clustering_example():
    """聚类算法示例"""
    print("\n===== 聚类算法示例 ======")
    
    # 生成示例数据
    X, y_true = datasets.make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=42)
    
    # K-means聚类
    kmeans = KMeans(n_clusters=4, random_state=42)
    y_kmeans = kmeans.fit_predict(X)
    
    # DBSCAN聚类
    dbscan = DBSCAN(eps=0.8, min_samples=5)
    y_dbscan = dbscan.fit_predict(X)
    
    # 可视化聚类结果
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    
    # 原始数据
    axes[0].scatter(X[:, 0], X[:, 1], c=y_true, s=50, cmap='viridis')
    axes[0].set_title('原始数据')
    axes[0].set_xlabel('特征1')
    axes[0].set_ylabel('特征2')
    axes[0].grid(True)
    
    # K-means结果
    axes[1].scatter(X[:, 0], X[:, 1], c=y_kmeans, s=50, cmap='viridis')
    centers = kmeans.cluster_centers_
    axes[1].scatter(centers[:, 0], centers[:, 1], c='red', s=200, alpha=0.7, marker='X')
    axes[1].set_title('K-means聚类结果')
    axes[1].set_xlabel('特征1')
    axes[1].set_ylabel('特征2')
    axes[1].grid(True)
    
    # DBSCAN结果
    axes[2].scatter(X[:, 0], X[:, 1], c=y_dbscan, s=50, cmap='viridis')
    axes[2].set_title('DBSCAN聚类结果')
    axes[2].set_xlabel('特征1')
    axes[2].set_ylabel('特征2')
    axes[2].grid(True)
    
    plt.tight_layout()
    plt.show()


# ========================== 模型评估与选择 ==========================

def model_evaluation_selection_example():
    """模型评估与选择示例"""
    print("\n===== 模型评估与选择示例 ======")
    
    # 加载示例数据集
    X, y = datasets.load_breast_cancer(return_X_y=True)
    
    # 数据分割
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # 数据标准化
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 1. 交叉验证
    print("\n交叉验证示例:")
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    
    # 5折交叉验证
    cv_scores = cross_val_score(clf, X_train_scaled, y_train, cv=5, scoring='accuracy')
    print(f"5折交叉验证准确率: {cv_scores}")
    print(f"平均准确率: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")
    
    # 2. 网格搜索调优
    print("\n网格搜索调优示例:")
    
    # 定义参数网格
    param_grid = {
        'n_estimators': [50, 100, 200],
        'max_depth': [None, 5, 10],
        'min_samples_split': [2, 5, 10]
    }
    
    # 创建网格搜索对象
    grid_search = GridSearchCV(
        RandomForestClassifier(random_state=42),
        param_grid, cv=5, scoring='accuracy', n_jobs=-1
    )
    
    # 执行网格搜索
    grid_search.fit(X_train_scaled, y_train)
    
    # 输出最佳参数和最佳得分
    print(f"最佳参数: {grid_search.best_params_}")
    print(f"最佳交叉验证得分: {grid_search.best_score_:.4f}")
    
    # 获取最佳模型
    best_clf = grid_search.best_estimator_
    
    # 在测试集上评估最佳模型
    y_pred = best_clf.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"测试集准确率: {accuracy:.4f}")
    
    # 打印详细分类报告
    print("\n分类报告:")
    print(classification_report(y_test, y_pred))


# ========================== Pipeline流水线示例 ==========================

def pipeline_example():
    """Pipeline流水线示例"""
    print("\n===== Pipeline流水线示例 ======")
    
    # 加载示例数据集
    X, y = datasets.load_breast_cancer(return_X_y=True)
    
    # 为了演示，我们手动创建一些缺失值
    X_with_nan = X.copy()
    mask = np.random.rand(*X_with_nan.shape) < 0.1
    X_with_nan[mask] = np.nan
    
    # 数据分割
    X_train, X_test, y_train, y_test = train_test_split(
        X_with_nan, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # 创建Pipeline
    pipeline = Pipeline([
        ('imputer', SimpleImputer(strategy='mean')),  # 处理缺失值
        ('scaler', StandardScaler()),  # 数据标准化
        ('feature_selector', SelectFromModel(RandomForestClassifier(n_estimators=100, random_state=42))),  # 特征选择
        ('classifier', RandomForestClassifier(random_state=42))  # 分类器
    ])
    
    # 训练Pipeline
    pipeline.fit(X_train, y_train)
    
    # 在测试集上评估
    y_pred = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Pipeline模型测试集准确率: {accuracy:.4f}")
    
    # 使用GridSearchCV优化Pipeline
    param_grid = {
        'feature_selector__threshold': ['median', 'mean'],
        'classifier__n_estimators': [50, 100, 200],
        'classifier__max_depth': [None, 5, 10]
    }
    
    grid_search = GridSearchCV(pipeline, param_grid, cv=5, scoring='accuracy', n_jobs=-1)
    grid_search.fit(X_train, y_train)
    
    print(f"\n优化后的Pipeline最佳参数: {grid_search.best_params_}")
    print(f"优化后的Pipeline交叉验证最佳得分: {grid_search.best_score_:.4f}")
    
    # 在测试集上评估优化后的Pipeline
    best_pipeline = grid_search.best_estimator_
    y_pred_best = best_pipeline.predict(X_test)
    accuracy_best = accuracy_score(y_test, y_pred_best)
    print(f"优化后的Pipeline测试集准确率: {accuracy_best:.4f}")


# ========================== 信用卡欺诈检测实战案例 ==========================

def credit_card_fraud_detection():
    """信用卡欺诈检测实战案例"""
    print("\n===== 信用卡欺诈检测实战案例 ======")
    
    # 注意：这个案例需要真实的信用卡欺诈数据集
    # 由于我们无法直接加载外部数据，这里我们模拟生成一个类似的数据集
    
    # 生成模拟数据
    # 正常交易（99.8%）和欺诈交易（0.2%）
    n_normal = 284315  # 正常交易数量
    n_fraud = 492      # 欺诈交易数量
    
    # 生成正常交易特征（假设28个匿名特征，服从正态分布）
    np.random.seed(42)
    X_normal = np.random.normal(0, 1, (n_normal, 28))
    
    # 生成欺诈交易特征（与正常交易有差异）
    X_fraud = np.random.normal(2, 1.5, (n_fraud, 28))  # 均值和方差不同
    
    # 合并特征和标签
    X = np.vstack([X_normal, X_fraud])
    y = np.hstack([np.zeros(n_normal), np.ones(n_fraud)])
    
    # 随机打乱数据
    indices = np.arange(len(X))
    np.random.shuffle(indices)
    X = X[indices]
    y = y[indices]
    
    # 数据分割
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # 创建Pipeline
    pipeline = Pipeline([
        ('scaler', StandardScaler()),  # 数据标准化
        ('classifier', RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced'))  # 分类器，处理不平衡数据
    ])
    
    # 训练模型
    pipeline.fit(X_train, y_train)
    
    # 预测
    y_pred = pipeline.predict(X_test)
    y_pred_proba = pipeline.predict_proba(X_test)[:, 1]
    
    # 评估模型
    print("\n模型评估结果:")
    print(f"准确率: {accuracy_score(y_test, y_pred):.4f}")
    print(f"精确率: {precision_score(y_test, y_pred):.4f}")
    print(f"召回率: {recall_score(y_test, y_pred):.4f}")
    print(f"F1分数: {f1_score(y_test, y_pred):.4f}")
    
    # 混淆矩阵
    cm = confusion_matrix(y_test, y_pred)
    print("\n混淆矩阵:")
    print(cm)
    
    # 可视化混淆矩阵
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['正常交易', '欺诈交易'], 
                yticklabels=['正常交易', '欺诈交易'])
    plt.title('信用卡欺诈检测混淆矩阵')
    plt.xlabel('预测类别')
    plt.ylabel('真实类别')
    plt.tight_layout()
    plt.show()
    
    # 特征重要性分析
    # 获取Pipeline中的分类器
    clf = pipeline.named_steps['classifier']
    
    # 获取特征重要性
    feature_importance = clf.feature_importances_
    
    # 排序特征重要性
    indices = np.argsort(feature_importance)[::-1]
    
    # 可视化特征重要性
    plt.figure(figsize=(12, 8))
    plt.title('特征重要性')
    plt.bar(range(28), feature_importance[indices])
    plt.xticks(range(28), [f'V{i+1}' for i in indices], rotation=90)
    plt.xlabel('特征')
    plt.ylabel('重要性')
    plt.grid(True, axis='y')
    plt.tight_layout()
    plt.show()
    
    # 输出最重要的10个特征
    print("\n最重要的10个特征:")
    for i in range(10):
        print(f"{i+1}. V{indices[i]+1}: {feature_importance[indices[i]]:.4f}")


# ========================== 主函数 ==========================

def main():
    """主函数，运行所有示例"""
    print("Scikit-learn模块基础代码示例")
    print("=" * 50)
    
    # 运行各个示例
    data_preprocessing_example()
    classification_example()
    regression_example()
    clustering_example()
    model_evaluation_selection_example()
    pipeline_example()
    credit_card_fraud_detection()
    
    print("\n所有示例运行完毕！")
    print("=" * 50)


if __name__ == "__main__":
    main()