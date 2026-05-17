# Scikit-learn模块进阶代码示例

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing, load_digits, fetch_20newsgroups
from sklearn.model_selection import train_test_split, GridSearchCV, RandomizedSearchCV, cross_val_score
from sklearn.preprocessing import StandardScaler, PolynomialFeatures, MinMaxScaler
from sklearn.feature_selection import RFE, SelectFromModel, VarianceThreshold
from sklearn.decomposition import PCA, TruncatedSVD
from sklearn.manifold import TSNE
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression, LogisticRegression, Lasso, Ridge
from sklearn.metrics import mean_squared_error, r2_score, classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 设置随机种子，确保结果可重现
np.random.seed(42)

# ------------------------------ 高级特征工程 ------------------------------

def advanced_feature_engineering():
    """高级特征工程技术示例"""
    print("\n===== 高级特征工程 =====")
    
    # 加载数据集
    dataset = fetch_california_housing()
    X, y = dataset.data, dataset.target
    feature_names = dataset.feature_names
    
    # 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 1. 多项式特征和交互特征
    print("\n1. 多项式特征和交互特征:")
    
    # 创建一个只包含前两个特征的子集用于演示
    X_train_subset = X_train[:, :2]
    X_test_subset = X_test[:, :2]
    
    # 原始特征的模型
    lr_original = LinearRegression()
    lr_original.fit(X_train_subset, y_train)
    y_pred_original = lr_original.predict(X_test_subset)
    mse_original = mean_squared_error(y_test, y_pred_original)
    r2_original = r2_score(y_test, y_pred_original)
    
    print(f"原始特征 - MSE: {mse_original:.4f}, R²: {r2_original:.4f}")
    
    # 添加多项式特征
    poly = PolynomialFeatures(degree=2, interaction_only=False, include_bias=False)
    X_train_poly = poly.fit_transform(X_train_subset)
    X_test_poly = poly.transform(X_test_subset)
    
    # 多项式特征的模型
    lr_poly = LinearRegression()
    lr_poly.fit(X_train_poly, y_train)
    y_pred_poly = lr_poly.predict(X_test_poly)
    mse_poly = mean_squared_error(y_test, y_pred_poly)
    r2_poly = r2_score(y_test, y_pred_poly)
    
    print(f"多项式特征 - MSE: {mse_poly:.4f}, R²: {r2_poly:.4f}")
    print(f"特征数量从 {X_train_subset.shape[1]} 增加到 {X_train_poly.shape[1]}")
    
    # 2. 特征选择
    print("\n2. 特征选择:")
    
    # 使用随机森林进行特征重要性评估
    rf = RandomForestRegressor(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    
    # 获取特征重要性
    feature_importance = rf.feature_importances_
    
    # 可视化特征重要性
    plt.figure(figsize=(12, 6))
    indices = np.argsort(feature_importance)[::-1]
    plt.title('特征重要性')
    plt.bar(range(X_train.shape[1]), feature_importance[indices])
    plt.xticks(range(X_train.shape[1]), [feature_names[i] for i in indices], rotation=45)
    plt.tight_layout()
    plt.show()
    
    # 使用SelectFromModel进行特征选择
    selector = SelectFromModel(rf, threshold='median', prefit=True)
    X_train_selected = selector.transform(X_train)
    X_test_selected = selector.transform(X_test)
    
    print(f"选择的特征数量: {X_train_selected.shape[1]}")
    print(f"选择的特征: {[feature_names[i] for i in np.where(selector.get_support())[0]]}")
    
    # 使用RFE进行递归特征消除
    estimator = LinearRegression()
    rfe = RFE(estimator, n_features_to_select=4, step=1)
    rfe.fit(X_train, y_train)
    
    X_train_rfe = rfe.transform(X_train)
    X_test_rfe = rfe.transform(X_test)
    
    print(f"RFE选择的特征: {[feature_names[i] for i in np.where(rfe.support_)[0]]}")
    
    # 3. 降维技术
    print("\n3. 降维技术:")
    
    # 使用PCA进行降维
    pca = PCA(n_components=4)
    X_train_pca = pca.fit_transform(X_train)
    X_test_pca = pca.transform(X_test)
    
    print(f"PCA解释的方差比例: {np.sum(pca.explained_variance_ratio_):.4f}")
    
    # 可视化PCA结果
    plt.figure(figsize=(10, 8))
    plt.scatter(X_train_pca[:, 0], X_train_pca[:, 1], c=y_train, cmap='viridis', alpha=0.5)
    plt.colorbar(label='房价')
    plt.xlabel('主成分1')
    plt.ylabel('主成分2')
    plt.title('PCA降维结果可视化')
    plt.tight_layout()
    plt.show()
    
    # 使用t-SNE进行降维（仅用于可视化，通常不用于模型训练）
    # 为了节省时间，只使用部分数据
    n_samples = 1000
    X_train_tsne = X_train[:n_samples]
    y_train_tsne = y_train[:n_samples]
    
    tsne = TSNE(n_components=2, perplexity=30, random_state=42)
    X_train_tsne_result = tsne.fit_transform(X_train_tsne)
    
    plt.figure(figsize=(10, 8))
    plt.scatter(X_train_tsne_result[:, 0], X_train_tsne_result[:, 1], c=y_train_tsne, cmap='viridis', alpha=0.5)
    plt.colorbar(label='房价')
    plt.xlabel('t-SNE维度1')
    plt.ylabel('t-SNE维度2')
    plt.title('t-SNE降维结果可视化')
    plt.tight_layout()
    plt.show()

# ------------------------------ 集成学习进阶 ------------------------------

def ensemble_learning_advanced():
    """集成学习进阶示例"""
    print("\n===== 集成学习进阶 =====")
    
    # 加载数据集
    dataset = fetch_california_housing()
    X, y = dataset.data, dataset.target
    
    # 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 1. 梯度提升树
    print("\n1. 梯度提升树:")
    
    # 创建梯度提升回归器
    gb = GradientBoostingRegressor(n_estimators=100, learning_rate=0.1, max_depth=3, random_state=42)
    gb.fit(X_train, y_train)
    
    # 评估模型
    y_pred_gb = gb.predict(X_test)
    mse_gb = mean_squared_error(y_test, y_pred_gb)
    r2_gb = r2_score(y_test, y_pred_gb)
    
    print(f"梯度提升树 - MSE: {mse_gb:.4f}, R²: {r2_gb:.4f}")
    
    # 可视化特征重要性
    plt.figure(figsize=(12, 6))
    feature_importance = gb.feature_importances_
    indices = np.argsort(feature_importance)[::-1]
    plt.title('梯度提升树特征重要性')
    plt.bar(range(X_train.shape[1]), feature_importance[indices])
    plt.xticks(range(X_train.shape[1]), [dataset.feature_names[i] for i in indices], rotation=45)
    plt.tight_layout()
    plt.show()
    
    # 2. 堆叠集成（手动实现简化版）
    print("\n2. 堆叠集成（简化版）:")
    
    # 创建基础模型
    model1 = RandomForestRegressor(n_estimators=100, random_state=42)
    model2 = GradientBoostingRegressor(n_estimators=100, random_state=42)
    model3 = Ridge(alpha=1.0, random_state=42)
    
    # 在训练集上训练基础模型
    model1.fit(X_train, y_train)
    model2.fit(X_train, y_train)
    model3.fit(X_train, y_train)
    
    # 在验证集上生成预测（这里简化为直接在测试集上预测）
    y_pred1 = model1.predict(X_test)
    y_pred2 = model2.predict(X_test)
    y_pred3 = model3.predict(X_test)
    
    # 创建元特征（基础模型的预测结果）
    meta_features = np.column_stack((y_pred1, y_pred2, y_pred3))
    
    # 训练元模型（这里简化为使用简单平均）
    y_pred_stack = np.mean(meta_features, axis=1)
    
    # 评估堆叠模型
    mse_stack = mean_squared_error(y_test, y_pred_stack)
    r2_stack = r2_score(y_test, y_pred_stack)
    
    print(f"堆叠集成 - MSE: {mse_stack:.4f}, R²: {r2_stack:.4f}")
    
    # 比较不同模型的性能
    models = ['随机森林', '梯度提升', 'Ridge回归', '堆叠集成']
    mse_scores = [
        mean_squared_error(y_test, y_pred1),
        mse_gb,
        mean_squared_error(y_test, y_pred3),
        mse_stack
    ]
    r2_scores = [
        r2_score(y_test, y_pred1),
        r2_gb,
        r2_score(y_test, y_pred3),
        r2_stack
    ]
    
    # 可视化比较结果
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    axes[0].bar(models, mse_scores)
    axes[0].set_title('不同模型的MSE比较')
    axes[0].set_ylabel('MSE值')
    axes[0].tick_params(axis='x', rotation=45)
    
    axes[1].bar(models, r2_scores)
    axes[1].set_title('不同模型的R²比较')
    axes[1].set_ylabel('R²值')
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.show()

# ------------------------------ 超参数优化进阶 ------------------------------

def hyperparameter_optimization():
    """超参数优化进阶示例"""
    print("\n===== 超参数优化进阶 =====")
    
    # 加载数据集
    dataset = fetch_california_housing()
    X, y = dataset.data, dataset.target
    
    # 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 创建Pipeline
    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('regressor', RandomForestRegressor(random_state=42))
    ])
    
    # 1. 网格搜索
    print("\n1. 网格搜索:")
    
    # 定义参数网格
    param_grid = {
        'regressor__n_estimators': [50, 100, 200],
        'regressor__max_depth': [None, 10, 20, 30],
        'regressor__min_samples_split': [2, 5, 10]
    }
    
    # 创建网格搜索对象
    grid_search = GridSearchCV(
        estimator=pipeline,
        param_grid=param_grid,
        cv=3,
        scoring='neg_mean_squared_error',
        n_jobs=-1,
        verbose=1
    )
    
    # 执行网格搜索
    grid_search.fit(X_train, y_train)
    
    # 打印最佳参数和最佳得分
    print(f"最佳参数: {grid_search.best_params_}")
    print(f"最佳交叉验证得分: {-grid_search.best_score_:.4f}")
    
    # 使用最佳模型进行预测
    best_model_grid = grid_search.best_estimator_
    y_pred_grid = best_model_grid.predict(X_test)
    mse_grid = mean_squared_error(y_test, y_pred_grid)
    r2_grid = r2_score(y_test, y_pred_grid)
    
    print(f"网格搜索优化模型 - MSE: {mse_grid:.4f}, R²: {r2_grid:.4f}")
    
    # 2. 随机搜索
    print("\n2. 随机搜索:")
    
    # 定义参数分布
    param_dist = {
        'regressor__n_estimators': np.arange(50, 251, 50),
        'regressor__max_depth': [None, 10, 20, 30, 40, 50],
        'regressor__min_samples_split': np.arange(2, 21, 2),
        'regressor__min_samples_leaf': np.arange(1, 11, 2),
        'regressor__max_features': ['auto', 'sqrt', 'log2', None]
    }
    
    # 创建随机搜索对象
    random_search = RandomizedSearchCV(
        estimator=pipeline,
        param_distributions=param_dist,
        n_iter=20,
        cv=3,
        scoring='neg_mean_squared_error',
        n_jobs=-1,
        random_state=42,
        verbose=1
    )
    
    # 执行随机搜索
    random_search.fit(X_train, y_train)
    
    # 打印最佳参数和最佳得分
    print(f"最佳参数: {random_search.best_params_}")
    print(f"最佳交叉验证得分: {-random_search.best_score_:.4f}")
    
    # 使用最佳模型进行预测
    best_model_random = random_search.best_estimator_
    y_pred_random = best_model_random.predict(X_test)
    mse_random = mean_squared_error(y_test, y_pred_random)
    r2_random = r2_score(y_test, y_pred_random)
    
    print(f"随机搜索优化模型 - MSE: {mse_random:.4f}, R²: {r2_random:.4f}")
    
    # 比较优化结果
    results = {
        '普通随机森林': {
            'MSE': mean_squared_error(y_test, RandomForestRegressor(random_state=42).fit(X_train, y_train).predict(X_test)),
            'R²': r2_score(y_test, RandomForestRegressor(random_state=42).fit(X_train, y_train).predict(X_test))
        },
        '网格搜索优化': {'MSE': mse_grid, 'R²': r2_grid},
        '随机搜索优化': {'MSE': mse_random, 'R²': r2_random}
    }
    
    # 可视化比较结果
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    models = list(results.keys())
    mse_values = [results[model]['MSE'] for model in models]
    r2_values = [results[model]['R²'] for model in models]
    
    axes[0].bar(models, mse_values)
    axes[0].set_title('不同超参数优化方法的MSE比较')
    axes[0].set_ylabel('MSE值')
    axes[0].tick_params(axis='x', rotation=45)
    
    axes[1].bar(models, r2_values)
    axes[1].set_title('不同超参数优化方法的R²比较')
    axes[1].set_ylabel('R²值')
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.show()

# ------------------------------ 模型解释性 ------------------------------

def model_interpretability():
    """模型解释性示例"""
    print("\n===== 模型解释性 =====")
    
    # 加载数据集
    dataset = fetch_california_housing()
    X, y = dataset.data, dataset.target
    feature_names = dataset.feature_names
    
    # 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 训练模型
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # 1. 特征重要性
    print("\n1. 特征重要性:")
    
    # 获取特征重要性
    feature_importance = model.feature_importances_
    
    # 排序特征重要性
    indices = np.argsort(feature_importance)[::-1]
    
    # 可视化特征重要性
    plt.figure(figsize=(12, 6))
    plt.title('随机森林特征重要性')
    plt.bar(range(X.shape[1]), feature_importance[indices])
    plt.xticks(range(X.shape[1]), [feature_names[i] for i in indices], rotation=45)
    plt.tight_layout()
    plt.show()
    
    # 2. 部分依赖图
    print("\n2. 部分依赖图:")
    
    # 为了简化，我们手动实现一个简单的部分依赖图
    def partial_dependence(model, X, feature_idx, feature_name, grid_resolution=100):
        """生成简单的部分依赖图"""
        # 创建特征网格
        feature_min = X[:, feature_idx].min()
        feature_max = X[:, feature_idx].max()
        grid = np.linspace(feature_min, feature_max, grid_resolution)
        
        # 复制数据并设置特征为网格值
        X_grid = np.copy(X)
        y_preds = []
        
        for val in grid:
            X_grid[:, feature_idx] = val
            y_pred = model.predict(X_grid)
            y_preds.append(np.mean(y_pred))
        
        # 绘制部分依赖图
        plt.figure(figsize=(10, 6))
        plt.plot(grid, y_preds, 'b-', linewidth=2)
        plt.xlabel(feature_name)
        plt.ylabel('平均预测值')
        plt.title(f'特征"{feature_name}"的部分依赖图')
        plt.grid(True)
        plt.tight_layout()
        plt.show()
    
    # 为最重要的两个特征生成部分依赖图
    for i in indices[:2]:
        partial_dependence(model, X_test, i, feature_names[i])
    
    # 3. 个体预测解释
    print("\n3. 个体预测解释:")
    
    # 选择一个样本进行解释
    sample_idx = 0
    sample = X_test[sample_idx].reshape(1, -1)
    sample_pred = model.predict(sample)[0]
    
    print(f"样本 {sample_idx} 的预测值: {sample_pred:.4f}")
    print(f"样本 {sample_idx} 的真实值: {y_test[sample_idx]:.4f}")
    
    # 简单的个体预测解释
    # 计算每个特征对预测的贡献（基于特征重要性和特征值）
    contributions = feature_importance * (sample[0] - np.mean(X_train, axis=0))
    base_value = np.mean(y_train)  # 基准值
    
    # 创建贡献DataFrame
    contrib_df = pd.DataFrame({
        '特征': [feature_names[i] for i in range(len(feature_names))],
        '特征值': sample[0],
        '贡献': contributions
    })
    
    # 按贡献大小排序
    contrib_df = contrib_df.sort_values('贡献', ascending=False)
    
    print("\n特征贡献分析:")
    print(contrib_df.to_string(index=False))
    
    print(f"\n基准值 + 总贡献 = {base_value:.4f} + {np.sum(contributions):.4f} = {base_value + np.sum(contributions):.4f}")
    print(f"模型预测值: {sample_pred:.4f}")
    
    # 可视化特征贡献
    plt.figure(figsize=(12, 8))
    plt.barh(contrib_df['特征'], contrib_df['贡献'], color=['green' if c > 0 else 'red' for c in contrib_df['贡献']])
    plt.axvline(x=0, color='black', linestyle='-', alpha=0.3)
    plt.xlabel('贡献值')
    plt.title(f'样本 {sample_idx} 的特征贡献分析')
    plt.grid(True, axis='x')
    plt.tight_layout()
    plt.show()

# ------------------------------ 处理不平衡数据 ------------------------------

def handling_imbalanced_data():
    """处理不平衡数据示例"""
    print("\n===== 处理不平衡数据 =====")
    
    # 创建不平衡数据集
    # 我们将使用digits数据集，但人为地使其不平衡
    digits = load_digits()
    X, y = digits.data, digits.target
    
    # 将数字分为两类：'8' 和 '非8'
    y_binary = np.where(y == 8, 1, 0)
    
    # 计算类别分布
    class_counts = np.bincount(y_binary)
    print(f"类别分布: 类别0 (非8): {class_counts[0]}, 类别1 (8): {class_counts[1]}")
    print(f"不平衡比例: {class_counts[0]/class_counts[1]:.2f}:1")
    
    # 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(X, y_binary, test_size=0.2, random_state=42, stratify=y_binary)
    
    # 1. 不处理不平衡，直接训练模型
    print("\n1. 不处理不平衡:")
    
    model_vanilla = LogisticRegression(random_state=42, max_iter=1000)
    model_vanilla.fit(X_train, y_train)
    
    y_pred_vanilla = model_vanilla.predict(X_test)
    
    print("分类报告:")
    print(classification_report(y_test, y_pred_vanilla))
    
    # 混淆矩阵
    cm_vanilla = confusion_matrix(y_test, y_pred_vanilla)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm_vanilla, annot=True, fmt='d', cmap='Blues')
    plt.title('不处理不平衡数据的混淆矩阵')
    plt.xlabel('预测标签')
    plt.ylabel('真实标签')
    plt.tight_layout()
    plt.show()
    
    # 2. 使用类别权重
    print("\n2. 使用类别权重:")
    
    # 计算类别权重
    class_weight = {0: 1.0, 1: class_counts[0]/class_counts[1]}
    print(f"使用的类别权重: {class_weight}")
    
    model_weighted = LogisticRegression(random_state=42, max_iter=1000, class_weight=class_weight)
    model_weighted.fit(X_train, y_train)
    
    y_pred_weighted = model_weighted.predict(X_test)
    
    print("分类报告:")
    print(classification_report(y_test, y_pred_weighted))
    
    # 混淆矩阵
    cm_weighted = confusion_matrix(y_test, y_pred_weighted)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm_weighted, annot=True, fmt='d', cmap='Blues')
    plt.title('使用类别权重的混淆矩阵')
    plt.xlabel('预测标签')
    plt.ylabel('真实标签')
    plt.tight_layout()
    plt.show()
    
    # 3. 调整决策阈值
    print("\n3. 调整决策阈值:")
    
    # 获取概率预测
    y_pred_proba = model_vanilla.predict_proba(X_test)[:, 1]
    
    # 尝试不同的阈值
    thresholds = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    precision_scores = []
    recall_scores = []
    f1_scores = []
    
    from sklearn.metrics import precision_score, recall_score, f1_score
    
    for thresh in thresholds:
        y_pred_thresh = (y_pred_proba >= thresh).astype(int)
        precision_scores.append(precision_score(y_test, y_pred_thresh))
        recall_scores.append(recall_score(y_test, y_pred_thresh))
        f1_scores.append(f1_score(y_test, y_pred_thresh))
    
    # 可视化不同阈值的性能
    plt.figure(figsize=(12, 6))
    plt.plot(thresholds, precision_scores, 'b-', label='精确率')
    plt.plot(thresholds, recall_scores, 'g-', label='召回率')
    plt.plot(thresholds, f1_scores, 'r-', label='F1分数')
    plt.axvline(x=0.5, color='k', linestyle='--', alpha=0.3, label='默认阈值')
    plt.xlabel('决策阈值')
    plt.ylabel('分数')
    plt.title('不同决策阈值对模型性能的影响')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
    
    # 选择F1分数最高的阈值
    best_idx = np.argmax(f1_scores)
    best_threshold = thresholds[best_idx]
    
    print(f"最佳阈值: {best_threshold}, 对应的F1分数: {f1_scores[best_idx]:.4f}")
    
    # 使用最佳阈值进行预测
    y_pred_best = (y_pred_proba >= best_threshold).astype(int)
    
    print("使用最佳阈值的分类报告:")
    print(classification_report(y_test, y_pred_best))

# ------------------------------ 多领域应用 ------------------------------

def multi_domain_applications():
    """多领域应用示例"""
    print("\n===== 多领域应用 =====")
    
    # 1. 文本分类
    print("\n1. 文本分类:")
    
    # 加载20个新闻组数据集（只选择4个类别以简化）
    categories = ['alt.atheism', 'soc.religion.christian', 'comp.graphics', 'sci.med']
    train_data = fetch_20newsgroups(subset='train', categories=categories, shuffle=True, random_state=42)
    test_data = fetch_20newsgroups(subset='test', categories=categories, shuffle=True, random_state=42)
    
    print(f"训练集样本数: {len(train_data.data)}")
    print(f"测试集样本数: {len(test_data.data)}")
    print(f"类别: {train_data.target_names}")
    
    # 从sklearn中导入文本特征提取工具
    from sklearn.feature_extraction.text import TfidfVectorizer
    
    # 创建Pipeline进行文本分类
    text_pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(max_features=5000, stop_words='english')),
        ('classifier', LogisticRegression(random_state=42, max_iter=1000))
    ])
    
    # 训练模型
    text_pipeline.fit(train_data.data, train_data.target)
    
    # 评估模型
    y_pred_text = text_pipeline.predict(test_data.data)
    
    print("文本分类评估报告:")
    print(classification_report(test_data.target, y_pred_text, target_names=test_data.target_names))
    
    # 特征重要性分析（如果模型支持）
    if hasattr(text_pipeline.named_steps['classifier'], 'coef_'):
        # 获取特征重要性
        feature_importance = text_pipeline.named_steps['classifier'].coef_[0]
        
        # 获取特征名称
        feature_names = text_pipeline.named_steps['tfidf'].get_feature_names_out()
        
        # 排序特征重要性（前20个最具区分性的特征）
        top_n = 20
        indices = np.argsort(np.abs(feature_importance))[::-1][:top_n]
        
        # 可视化特征重要性
        plt.figure(figsize=(12, 8))
        plt.barh(range(len(indices)), feature_importance[indices], align='center')
        plt.yticks(range(len(indices)), [feature_names[i] for i in indices])
        plt.xlabel('系数值')
        plt.title(f'文本分类模型前{top_n}个最具区分性的特征')
        plt.grid(True, axis='x')
        plt.tight_layout()
        plt.show()

# ------------------------------ 模型部署 ------------------------------

def model_deployment():
    """模型部署示例"""
    print("\n===== 模型部署 =====")
    
    # 加载数据集
    dataset = fetch_california_housing()
    X, y = dataset.data, dataset.target
    
    # 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 训练模型
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # 评估模型
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)
    
    print("模型评估结果:")
    print(f"均方误差(MSE): {mse:.4f}")
    print(f"均方根误差(RMSE): {rmse:.4f}")
    print(f"决定系数(R²): {r2:.4f}")
    
    # 保存模型（使用joblib）
    import joblib
    import os
    
    # 创建模型保存目录
    model_dir = "saved_models"
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)
    
    # 保存模型
    model_path = os.path.join(model_dir, "random_forest_housing_model.joblib")
    joblib.dump(model, model_path)
    
    print(f"\n模型已保存至: {model_path}")
    
    # 加载模型
    loaded_model = joblib.load(model_path)
    
    # 使用加载的模型进行预测
    loaded_y_pred = loaded_model.predict(X_test)
    
    # 验证加载的模型性能
    loaded_mse = mean_squared_error(y_test, loaded_y_pred)
    loaded_rmse = np.sqrt(loaded_mse)
    loaded_r2 = r2_score(y_test, loaded_y_pred)
    
    print("\n加载的模型评估结果:")
    print(f"均方误差(MSE): {loaded_mse:.4f}")
    print(f"均方根误差(RMSE): {loaded_rmse:.4f}")
    print(f"决定系数(R²): {loaded_r2:.4f}")
    
    # 验证两个模型的预测结果是否相同
    predictions_same = np.allclose(y_pred, loaded_y_pred)
    print(f"\n原始模型和加载模型的预测结果是否相同: {predictions_same}")

# ------------------------------ 主函数 ------------------------------

def main():
    """主函数，调用各个示例函数"""
    
    # 调用各个示例函数
    # 可以根据需要注释掉不需要运行的部分
    advanced_feature_engineering()
    ensemble_learning_advanced()
    hyperparameter_optimization()
    model_interpretability()
    handling_imbalanced_data()
    multi_domain_applications()
    model_deployment()

if __name__ == "__main__":
    main()