# Scikit-learn模块进阶

> 探索Scikit-learn的高级功能和技巧，提升机器学习建模的深度和广度。

## 一、课程介绍

在掌握了Scikit-learn的基础知识后，本节课将带你深入探索Scikit-learn的高级功能和技巧。我们将学习如何处理更复杂的机器学习问题，包括高级特征工程、集成学习、超参数优化、模型解释性、不平衡数据处理等内容，并通过实际案例展示如何将这些技术应用到不同领域的问题中。

## 二、学习目标

通过本节课的学习，你将能够：

1. 掌握高级特征工程技术，包括特征生成、特征选择和特征提取
2. 理解和应用集成学习算法，如梯度提升树和随机森林的进阶用法
3. 学习高级的超参数优化方法，如随机搜索和贝叶斯优化
4. 掌握模型解释性工具，如SHAP和LIME
5. 学会处理不平衡数据集的方法
6. 了解Scikit-learn在时间序列预测、文本分类、图像分类和推荐系统中的应用
7. 学习如何将训练好的模型部署到生产环境

## 三、高级特征工程

### 3.1 特征生成

特征生成是从现有数据中创建新特征的过程，可以显著提高模型性能。

**多项式特征**

多项式特征可以捕获特征之间的非线性关系：

```python
from sklearn.preprocessing import PolynomialFeatures
import numpy as np

# 创建示例数据
X = np.array([[2, 3], [3, 4], [4, 5]])

# 创建多项式特征转换器（2次多项式）
poly = PolynomialFeatures(degree=2, include_bias=False)

# 生成多项式特征
X_poly = poly.fit_transform(X)

print("原始特征:")
print(X)
print("\n多项式特征:")
print(X_poly)
print("\n特征名称:")
print(poly.get_feature_names_out(['x1', 'x2']))
```

**交互特征**

交互特征可以捕获特征之间的相互作用：

```python
from sklearn.preprocessing import PolynomialFeatures
import numpy as np

# 创建示例数据
X = np.array([[2, 3], [3, 4], [4, 5]])

# 创建交互特征转换器（只包含交互项）
interaction = PolynomialFeatures(degree=2, include_bias=False, interaction_only=True)

# 生成交互特征
X_interaction = interaction.fit_transform(X)

print("原始特征:")
print(X)
print("\n交互特征:")
print(X_interaction)
print("\n特征名称:")
print(interaction.get_feature_names_out(['x1', 'x2']))
```

### 3.2 高级特征选择

特征选择是从原始特征中选择最相关的子集，可以提高模型性能、减少过拟合并加速训练。

**基于模型的递归特征消除**

递归特征消除（RFE）通过递归地移除特征并在剩余特征上训练模型来选择最佳特征子集：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.feature_selection import RFE
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 创建模拟数据集
X, y = make_classification(n_samples=1000, n_features=20, n_informative=5, 
                           n_redundant=10, n_classes=2, random_state=42)

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 创建RFE对象
estimator = RandomForestClassifier(n_estimators=100, random_state=42)
rfe = RFE(estimator=estimator, n_features_to_select=5, step=1)

# 训练RFE
rfe.fit(X_train, y_train)

# 评估模型
accuracy = rfe.score(X_test, y_test)
print(f"RFE选择的5个特征的模型准确率: {accuracy:.4f}")

# 获取特征排名
feature_ranking = rfe.ranking_
feature_support = rfe.support_

print("\n特征排名 (1表示被选中的特征):")
for i, (rank, support) in enumerate(zip(feature_ranking, feature_support)):
    status = "被选中" if support else "未被选中"
    print(f"特征 {i+1}: 排名={rank}, {status}")

# 可视化特征排名
plt.figure(figsize=(12, 6))
plt.bar(range(len(feature_ranking)), feature_ranking)
plt.xlabel('特征索引')
plt.ylabel('排名 (值越小越重要)')
plt.title('RFE特征排名')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()
```

**SelectFromModel**

SelectFromModel基于模型的特征重要性自动选择特征：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.feature_selection import SelectFromModel
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 创建模拟数据集
X, y = make_classification(n_samples=1000, n_features=20, n_informative=5, 
                           n_redundant=10, n_classes=2, random_state=42)

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 创建SelectFromModel对象
selector = SelectFromModel(
    RandomForestClassifier(n_estimators=100, random_state=42),
    threshold="median"  # 选择特征重要性大于中位数的特征
)

# 训练选择器并转换特征
X_train_selected = selector.fit_transform(X_train, y_train)
X_test_selected = selector.transform(X_test)

print(f"原始特征数量: {X_train.shape[1]}")
print(f"选择后的特征数量: {X_train_selected.shape[1]}")

# 在选择的特征上训练模型
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_selected, y_train)

# 评估模型
accuracy = model.score(X_test_selected, y_test)
print(f"选择特征后的模型准确率: {accuracy:.4f}")

# 获取被选中的特征
feature_indices = selector.get_support(indices=True)
print("\n被选中的特征索引:")
print(feature_indices)

# 获取特征重要性
feature_importance = selector.estimator_.feature_importances_

# 可视化特征重要性
plt.figure(figsize=(12, 6))
plt.bar(range(len(feature_importance)), feature_importance)
plt.axhline(y=selector.threshold_, color='r', linestyle='--', label=f'阈值 ({selector.threshold_:.4f})')
plt.xlabel('特征索引')
plt.ylabel('特征重要性')
plt.title('SelectFromModel特征重要性')
plt.legend()
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()
```

### 3.3 特征提取

特征提取是将原始数据转换为更有意义的特征表示的过程。

**主成分分析（PCA）**

PCA是一种常用的降维技术，可以将高维数据投影到低维空间：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载手写数字数据集
digits = load_digits()
X, y = digits.data, digits.target

print(f"原始数据维度: {X.shape}")

# 数据标准化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 使用PCA降维
pca = PCA(n_components=0.95)  # 保留95%的方差
X_pca = pca.fit_transform(X_scaled)

print(f"PCA降维后的数据维度: {X_pca.shape}")
print(f"保留的主成分数量: {pca.n_components_}")
print(f"解释的方差比例: {np.sum(pca.explained_variance_ratio_):.4f}")

# 可视化解释方差比例
plt.figure(figsize=(12, 6))
plt.plot(np.cumsum(pca.explained_variance_ratio_), 'o-')
plt.xlabel('主成分数量')
plt.ylabel('累积解释方差比例')
plt.title('PCA累积解释方差比例')
plt.grid(True)
plt.tight_layout()
plt.show()

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X_pca, y, test_size=0.2, random_state=42)

# 训练模型
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 评估模型
accuracy = model.score(X_test, y_test)
print(f"PCA降维后的模型准确率: {accuracy:.4f}")

# 可视化前两个主成分
plt.figure(figsize=(10, 8))
scatter = plt.scatter(X_pca[:, 0], X_pca[:, 1], c=y, cmap='tab10', alpha=0.7)
plt.colorbar(scatter, ticks=range(10), label='数字标签')
plt.xlabel('第一主成分')
plt.ylabel('第二主成分')
plt.title('PCA降维后的手写数字数据')
plt.grid(True)
plt.tight_layout()
plt.show()
```

**t-SNE**

t-SNE是一种非线性降维技术，特别适合可视化高维数据：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.manifold import TSNE
from sklearn.preprocessing import StandardScaler

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载手写数字数据集
digits = load_digits()
X, y = digits.data, digits.target

print(f"原始数据维度: {X.shape}")

# 数据标准化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 使用t-SNE降维
tsne = TSNE(n_components=2, perplexity=30, random_state=42)
X_tsne = tsne.fit_transform(X_scaled)

print(f"t-SNE降维后的数据维度: {X_tsne.shape}")

# 可视化t-SNE结果
plt.figure(figsize=(10, 8))
scatter = plt.scatter(X_tsne[:, 0], X_tsne[:, 1], c=y, cmap='tab10', alpha=0.7)
plt.colorbar(scatter, ticks=range(10), label='数字标签')
plt.xlabel('t-SNE维度1')
plt.ylabel('t-SNE维度2')
plt.title('t-SNE可视化手写数字数据')
plt.grid(True)
plt.tight_layout()
plt.show()

# 尝试不同的perplexity值
perplexities = [5, 15, 30, 50]
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

for i, perplexity in enumerate(perplexities):
    tsne = TSNE(n_components=2, perplexity=perplexity, random_state=42)
    X_tsne = tsne.fit_transform(X_scaled)
    
    ax = axes[i // 2, i % 2]
    scatter = ax.scatter(X_tsne[:, 0], X_tsne[:, 1], c=y, cmap='tab10', alpha=0.7)
    ax.set_title(f't-SNE可视化 (perplexity={perplexity})')
    ax.set_xlabel('t-SNE维度1')
    ax.set_ylabel('t-SNE维度2')
    ax.grid(True)

plt.tight_layout()
plt.colorbar(scatter, ax=axes, orientation='horizontal', fraction=0.05, pad=0.05, label='数字标签')
plt.show()
```

## 四、集成学习进阶

集成学习是通过组合多个模型来提高预测性能的技术。

### 4.1 梯度提升树进阶

梯度提升树（Gradient Boosting）是一种强大的集成学习算法，在各种机器学习任务中表现出色。

**XGBoost与Scikit-learn集成**

虽然XGBoost不是Scikit-learn的一部分，但它提供了与Scikit-learn兼容的API：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_boston
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import xgboost as xgb

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载数据集（使用加州房价数据集代替波士顿房价数据集）
from sklearn.datasets import fetch_california_housing
data = fetch_california_housing()
X, y = data.data, data.target

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 创建XGBoost回归器
xgb_reg = xgb.XGBRegressor(objective='reg:squarederror', random_state=42)

# 创建Pipeline
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('xgb', xgb_reg)
])

# 训练模型
pipeline.fit(X_train, y_train)

# 预测
y_pred = pipeline.predict(X_test)

# 评估模型
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("XGBoost回归模型评估结果:")
print(f"均方误差(MSE): {mse:.4f}")
print(f"均方根误差(RMSE): {rmse:.4f}")
print(f"决定系数(R²): {r2:.4f}")

# 交叉验证
cv_scores = cross_val_score(pipeline, X, y, cv=5, scoring='neg_mean_squared_error')
cv_rmse = np.sqrt(-cv_scores)

print("\n5折交叉验证结果:")
print(f"平均RMSE: {cv_rmse.mean():.4f} ± {cv_rmse.std():.4f}")

# 特征重要性
feature_importance = pipeline.named_steps['xgb'].feature_importances_
feature_names = data.feature_names

# 排序特征重要性
indices = np.argsort(feature_importance)[::-1]

# 可视化特征重要性
plt.figure(figsize=(12, 8))
plt.bar(range(len(feature_importance)), feature_importance[indices])
plt.xticks(range(len(feature_importance)), [feature_names[i] for i in indices], rotation=45)
plt.xlabel('特征')
plt.ylabel('重要性')
plt.title('XGBoost特征重要性')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()

# 可视化预测值与真实值的关系
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred, alpha=0.7)
plt.plot([min(y_test), max(y_test)], [min(y_test), max(y_test)], 'r--', linewidth=2)
plt.xlabel('真实值')
plt.ylabel('预测值')
plt.title('XGBoost预测值 vs 真实值')
plt.grid(True)
plt.tight_layout()
plt.show()
```

**LightGBM与Scikit-learn集成**

LightGBM是另一个高效的梯度提升框架：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import lightgbm as lgb

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载数据集
data = fetch_california_housing()
X, y = data.data, data.target

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 创建LightGBM回归器
lgb_reg = lgb.LGBMRegressor(random_state=42)

# 创建Pipeline
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('lgb', lgb_reg)
])

# 训练模型
pipeline.fit(X_train, y_train)

# 预测
y_pred = pipeline.predict(X_test)

# 评估模型
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("LightGBM回归模型评估结果:")
print(f"均方误差(MSE): {mse:.4f}")
print(f"均方根误差(RMSE): {rmse:.4f}")
print(f"决定系数(R²): {r2:.4f}")

# 交叉验证
cv_scores = cross_val_score(pipeline, X, y, cv=5, scoring='neg_mean_squared_error')
cv_rmse = np.sqrt(-cv_scores)

print("\n5折交叉验证结果:")
print(f"平均RMSE: {cv_rmse.mean():.4f} ± {cv_rmse.std():.4f}")

# 特征重要性
feature_importance = pipeline.named_steps['lgb'].feature_importances_
feature_names = data.feature_names

# 排序特征重要性
indices = np.argsort(feature_importance)[::-1]

# 可视化特征重要性
plt.figure(figsize=(12, 8))
plt.bar(range(len(feature_importance)), feature_importance[indices])
plt.xticks(range(len(feature_importance)), [feature_names[i] for i in indices], rotation=45)
plt.xlabel('特征')
plt.ylabel('重要性')
plt.title('LightGBM特征重要性')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()

# 可视化预测值与真实值的关系
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred, alpha=0.7)
plt.plot([min(y_test), max(y_test)], [min(y_test), max(y_test)], 'r--', linewidth=2)
plt.xlabel('真实值')
plt.ylabel('预测值')
plt.title('LightGBM预测值 vs 真实值')
plt.grid(True)
plt.tight_layout()
plt.show()
```

### 4.2 Stacking集成学习

Stacking是一种高级集成技术，它使用元模型来组合多个基础模型的预测结果：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import seaborn as sns

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 创建模拟数据集
X, y = make_classification(n_samples=1000, n_features=20, n_informative=10, 
                           n_redundant=5, n_classes=2, random_state=42)

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 定义基础模型
base_learners = [
    ('rf', RandomForestClassifier(n_estimators=100, random_state=42)),
    ('gb', GradientBoostingClassifier(n_estimators=100, random_state=42)),
    ('svc', SVC(probability=True, random_state=42))
]

# 定义元模型
meta_learner = LogisticRegression(random_state=42)

# 创建Stacking集成模型
stacking_clf = StackingClassifier(
    estimators=base_learners,
    final_estimator=meta_learner,
    cv=5
)

# 训练Stacking模型
stacking_clf.fit(X_train, y_train)

# 评估基础模型和Stacking模型
print("各模型在测试集上的准确率:")

for name, clf in base_learners:
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"{name}: {accuracy:.4f}")

# 评估Stacking模型
y_pred_stack = stacking_clf.predict(X_test)
accuracy_stack = accuracy_score(y_test, y_pred_stack)
print(f"Stacking: {accuracy_stack:.4f}")

# 详细评估Stacking模型
print("\nStacking模型分类报告:")
print(classification_report(y_test, y_pred_stack))

# 混淆矩阵
cm = confusion_matrix(y_test, y_pred_stack)

# 可视化混淆矩阵
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=['类别0', '类别1'], 
            yticklabels=['类别0', '类别1'])
plt.title('Stacking模型混淆矩阵')
plt.xlabel('预测类别')
plt.ylabel('真实类别')
plt.tight_layout()
plt.show()

# 交叉验证比较
cv_results = {}

# 对每个模型进行5折交叉验证
for name, clf in base_learners + [('stacking', stacking_clf)]:
    scores = cross_val_score(clf, X, y, cv=5, scoring='accuracy', n_jobs=-1)
    cv_results[name] = scores
    print(f"\n{name}交叉验证结果:")
    print(f"准确率: {scores}")
    print(f"平均准确率: {scores.mean():.4f} ± {scores.std():.4f}")

# 可视化交叉验证结果
plt.figure(figsize=(12, 8))

# 创建箱线图
plt.boxplot(cv_results.values(), labels=cv_results.keys())
plt.title('不同模型的5折交叉验证结果')
plt.xlabel('模型')
plt.ylabel('准确率')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()
```

## 五、超参数优化进阶

超参数优化是提高模型性能的重要步骤。除了基础的网格搜索外，还有更高效的优化方法。

### 5.1 随机搜索

随机搜索在超参数空间中随机采样，通常比网格搜索更高效：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from scipy.stats import randint, uniform

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载数据集
data = fetch_california_housing()
X, y = data.data, data.target

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 定义随机森林回归器
rf = RandomForestRegressor(random_state=42)

# 定义超参数分布
param_dist = {
    'n_estimators': randint(50, 300),
    'max_depth': [None, 10, 20, 30, 40, 50],
    'min_samples_split': randint(2, 20),
    'min_samples_leaf': randint(1, 10),
    'max_features': ['auto', 'sqrt', 'log2'],
    'bootstrap': [True, False]
}

# 创建随机搜索对象
random_search = RandomizedSearchCV(
    estimator=rf,
    param_distributions=param_dist,
    n_iter=50,  # 随机采样50组参数
    cv=5,
    scoring='neg_mean_squared_error',
    n_jobs=-1,
    random_state=42,
    verbose=1
)

# 执行随机搜索
random_search.fit(X_train, y_train)

# 输出最佳参数和最佳交叉验证得分
print(f"最佳参数: {random_search.best_params_}")
print(f"最佳交叉验证负MSE得分: {random_search.best_score_:.4f}")
print(f"最佳交叉验证RMSE: {np.sqrt(-random_search.best_score_):.4f}")

# 获取最佳模型
best_rf = random_search.best_estimator_

# 在测试集上评估最佳模型
y_pred = best_rf.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"\n测试集评估结果:")
print(f"均方误差(MSE): {mse:.4f}")
print(f"均方根误差(RMSE): {rmse:.4f}")
print(f"决定系数(R²): {r2:.4f}")

# 可视化交叉验证结果（前10个最佳参数组合）
results = pd.DataFrame(random_search.cv_results_)
results = results.sort_values('rank_test_score').head(10)

# 提取相关列
params_cols = [col for col in results.columns if col.startswith('param_')]

# 可视化最佳参数组合的性能
plt.figure(figsize=(12, 8))
plt.barh(range(len(results)), -results['mean_test_score'], xerr=results['std_test_score'])
plt.yticks(range(len(results)), [f"模型 {i+1}" for i in range(len(results))])
plt.xlabel('负MSE得分')
plt.title('随机搜索前10个最佳模型的性能')
plt.grid(True, axis='x')
plt.tight_layout()
plt.show()
```

### 5.2 贝叶斯优化

贝叶斯优化是一种基于概率模型的超参数优化方法，可以利用过去的评估结果来指导未来的搜索方向：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import pandas as pd
from bayes_opt import BayesianOptimization

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载数据集
data = fetch_california_housing()
X, y = data.data, data.target

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 定义目标函数
def rf_cv(n_estimators, max_depth, min_samples_split, min_samples_leaf):
    # 将连续参数转换为整数
    n_estimators = int(n_estimators)
    max_depth = int(max_depth) if max_depth > 0 else None
    min_samples_split = int(min_samples_split)
    min_samples_leaf = int(min_samples_leaf)
    
    # 创建随机森林回归器
    model = RandomForestRegressor(
        n_estimators=n_estimators,
        max_depth=max_depth,
        min_samples_split=min_samples_split,
        min_samples_leaf=min_samples_leaf,
        random_state=42
    )
    
    # 5折交叉验证
    cv_scores = cross_val_score(
        model, X_train, y_train, cv=5, scoring='neg_mean_squared_error', n_jobs=-1
    )
    
    # 返回平均负MSE得分
    return cv_scores.mean()

# 定义超参数搜索空间
hpbounds = {
    'n_estimators': (50, 300),
    'max_depth': (0, 50),  # 0表示None
    'min_samples_split': (2, 20),
    'min_samples_leaf': (1, 10)
}

# 创建贝叶斯优化器
optimizer = BayesianOptimization(
    f=rf_cv,
    pbounds=hpbounds,
    random_state=42,
    verbose=2
)

# 执行优化
optimizer.maximize(init_points=5, n_iter=25)

# 输出最佳参数和最佳得分
print(f"\n最佳参数: {optimizer.max['params']}")
print(f"最佳负MSE得分: {optimizer.max['target']:.4f}")
print(f"最佳RMSE: {np.sqrt(-optimizer.max['target']):.4f}")

# 将最佳参数转换为整数
best_params = optimizer.max['params']
best_params['n_estimators'] = int(best_params['n_estimators'])
best_params['max_depth'] = int(best_params['max_depth']) if best_params['max_depth'] > 0 else None
best_params['min_samples_split'] = int(best_params['min_samples_split'])
best_params['min_samples_leaf'] = int(best_params['min_samples_leaf'])

print(f"\n转换后的最佳参数: {best_params}")

# 使用最佳参数训练模型
best_rf = RandomForestRegressor(**best_params, random_state=42)
best_rf.fit(X_train, y_train)

# 在测试集上评估模型
y_pred = best_rf.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)

print(f"\n测试集评估结果:")
print(f"均方误差(MSE): {mse:.4f}")
print(f"均方根误差(RMSE): {rmse:.4f}")

# 可视化优化过程
plt.figure(figsize=(12, 6))
plt.plot(-np.array([res['target'] for res in optimizer.res]), 'o-')
plt.xlabel('迭代次数')
plt.ylabel('MSE')
plt.title('贝叶斯优化过程中的MSE变化')
plt.grid(True)
plt.tight_layout()
plt.show()
```

## 六、模型解释性

模型解释性对于理解模型决策过程、获取用户信任以及满足监管要求非常重要。

### 6.1 SHAP值解释

SHAP（SHapley Additive exPlanations）是一种基于博弈论的模型解释方法：

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import shap

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载数据集
data = fetch_california_housing()
X, y = data.data, data.target
feature_names = data.feature_names

# 创建DataFrame便于分析
df = pd.DataFrame(X, columns=feature_names)

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 训练随机森林回归器
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 创建SHAP解释器
# 使用样本数据来加速计算
X_sample = shap.sample(X_train, 100, random_state=42)
explainer = shap.TreeExplainer(model, X_sample)

# 计算SHAP值
shap_values = explainer.shap_values(X_test)

# 1. 特征重要性摘要图
plt.figure(figsize=(12, 8))
shap.summary_plot(shap_values, X_test, feature_names=feature_names)
plt.title('SHAP特征重要性摘要图')
plt.tight_layout()
plt.show()

# 2. 特征重要性条形图
plt.figure(figsize=(12, 8))
shap.summary_plot(shap_values, X_test, feature_names=feature_names, plot_type="bar")
plt.title('SHAP特征重要性条形图')
plt.tight_layout()
plt.show()

# 3. 单个特征的SHAP依赖图
# 选择最重要的特征（根据SHAP值）
feature_idx = 0  # 假设第一个特征最重要
feature_name = feature_names[feature_idx]

plt.figure(figsize=(10, 6))
shap.dependence_plot(feature_idx, shap_values, X_test, feature_names=feature_names)
plt.title(f'{feature_name}的SHAP依赖图')
plt.tight_layout()
plt.show()

# 4. 单个样本的SHAP力图
# 选择第一个测试样本
sample_idx = 0
sample_data = X_test[sample_idx:sample_idx+1]

plt.figure(figsize=(12, 8))
shap.force_plot(
    explainer.expected_value,
    shap_values[sample_idx],
    sample_data,
    feature_names=feature_names,
    matplotlib=True
)
plt.title(f'样本{sample_idx+1}的SHAP力图')
plt.tight_layout()
plt.show()

# 5. 多个样本的SHAP力图
# 选择前100个测试样本
plt.figure(figsize=(12, 20))
shap.force_plot(
    explainer.expected_value,
    shap_values[:100],
    X_test[:100],
    feature_names=feature_names,
    matplotlib=True
)
plt.title('前100个样本的SHAP力图')
plt.tight_layout()
plt.show()
```

### 6.2 LIME解释

LIME（Local Interpretable Model-agnostic Explanations）是一种模型无关的局部解释方法：

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
from lime import lime_tabular

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载数据集
data = fetch_california_housing()
X, y = data.data, data.target
feature_names = data.feature_names

# 创建DataFrame便于分析
df = pd.DataFrame(X, columns=feature_names)

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 训练随机森林回归器
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 评估模型
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
print(f"模型RMSE: {rmse:.4f}")

# 创建LIME解释器
# 注意：LIME需要知道特征是连续的还是分类的
# 在这个例子中，所有特征都是连续的
categorical_features = []

explainer = lime_tabular.LimeTabularExplainer(
    training_data=X_train,
    feature_names=feature_names,
    categorical_features=categorical_features,
    mode='regression'
)

# 解释单个样本的预测
# 选择第一个测试样本
sample_idx = 0
sample_data = X_test[sample_idx]
sample_true_value = y_test[sample_idx]
sample_pred_value = model.predict(sample_data.reshape(1, -1))[0]

# 生成解释
explanation = explainer.explain_instance(
    data_row=sample_data,
    predict_fn=model.predict,
    num_features=5  # 显示最重要的5个特征
)

# 打印解释
print(f"\n样本{sample_idx+1}的解释:")
print(f"真实值: {sample_true_value:.4f}")
print(f"预测值: {sample_pred_value:.4f}")
print("\n特征贡献:")
for feature, weight in explanation.as_list():
    print(f"{feature}: {weight:.4f}")

# 可视化解释
fig = explanation.as_pyplot_figure()
plt.title(f'样本{sample_idx+1}的LIME解释')
plt.tight_layout()
plt.show()

# 解释多个样本并计算解释质量
n_samples = 5
fig, axes = plt.subplots(n_samples, 1, figsize=(10, 5 * n_samples))

for i in range(n_samples):
    sample_data = X_test[i]
    sample_true_value = y_test[i]
    sample_pred_value = model.predict(sample_data.reshape(1, -1))[0]
    
    # 生成解释
explanation = explainer.explain_instance(
        data_row=sample_data,
        predict_fn=model.predict,
        num_features=5
    )
    
    # 可视化解释
plt.sca(axes[i])
explanation.as_pyplot_figure(label=f'样本{i+1}: 真实值={sample_true_value:.4f}, 预测值={sample_pred_value:.4f}')
axes[i].set_title(f'样本{i+1}的LIME解释')

plt.tight_layout()
plt.show()
```

## 七、处理不平衡数据

在现实世界的数据中，类别不平衡是一个常见问题，需要特殊处理。

### 7.1 数据重采样技术

**过采样少数类**

SMOTE（Synthetic Minority Over-sampling Technique）是一种常用的过采样技术：

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
from imblearn.over_sampling import SMOTE
from collections import Counter

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 创建不平衡数据集
X, y = make_classification(
    n_samples=1000, 
    n_features=20, 
    n_informative=10, 
    n_redundant=5, 
    n_classes=2, 
    weights=[0.9, 0.1],  # 90%的样本属于类别0，10%属于类别1
    random_state=42
)

# 查看类别分布
print(f"原始数据类别分布: {Counter(y)}")

# 可视化类别分布
plt.figure(figsize=(8, 6))
sns.countplot(x=y)
plt.title('原始数据类别分布')
plt.xlabel('类别')
plt.ylabel('样本数量')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print(f"训练集类别分布: {Counter(y_train)}")
print(f"测试集类别分布: {Counter(y_test)}")

# 不使用重采样，直接训练模型
model_original = RandomForestClassifier(random_state=42)
model_original.fit(X_train, y_train)

# 在测试集上评估模型
y_pred_original = model_original.predict(X_test)
y_pred_proba_original = model_original.predict_proba(X_test)[:, 1]

print("\n不使用重采样的模型评估:")
print("分类报告:")
print(classification_report(y_test, y_pred_original))

print(f"ROC AUC得分: {roc_auc_score(y_test, y_pred_proba_original):.4f}")

# 使用SMOTE进行过采样
smote = SMOTE(random_state=42)
X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)

print(f"\nSMOTE过采样后的训练集类别分布: {Counter(y_train_smote)}")

# 可视化过采样后的类别分布
plt.figure(figsize=(8, 6))
sns.countplot(x=y_train_smote)
plt.title('SMOTE过采样后的训练集类别分布')
plt.xlabel('类别')
plt.ylabel('样本数量')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()

# 使用过采样后的数据训练模型
model_smote = RandomForestClassifier(random_state=42)
model_smote.fit(X_train_smote, y_train_smote)

# 在测试集上评估模型
y_pred_smote = model_smote.predict(X_test)
y_pred_proba_smote = model_smote.predict_proba(X_test)[:, 1]

print("\n使用SMOTE过采样的模型评估:")
print("分类报告:")
print(classification_report(y_test, y_pred_smote))

print(f"ROC AUC得分: {roc_auc_score(y_test, y_pred_proba_smote):.4f}")

# 比较ROC曲线
fpr_original, tpr_original, _ = roc_curve(y_test, y_pred_proba_original)
fpr_smote, tpr_smote, _ = roc_curve(y_test, y_pred_proba_smote)

plt.figure(figsize=(10, 6))
plt.plot(fpr_original, tpr_original, 'b-', label=f'原始数据 (AUC = {roc_auc_score(y_test, y_pred_proba_original):.4f})')
plt.plot(fpr_smote, tpr_smote, 'r-', label=f'SMOTE过采样 (AUC = {roc_auc_score(y_test, y_pred_proba_smote):.4f})')
plt.plot([0, 1], [0, 1], 'k--', label='随机猜测')
plt.xlabel('假阳性率 (FPR)')
plt.ylabel('真阳性率 (TPR)')
plt.title('ROC曲线比较')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
```

**欠采样多数类**

RandomUnderSampler是一种简单的欠采样技术：

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
from imblearn.under_sampling import RandomUnderSampler
from collections import Counter

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 创建不平衡数据集
X, y = make_classification(
    n_samples=1000, 
    n_features=20, 
    n_informative=10, 
    n_redundant=5, 
    n_classes=2, 
    weights=[0.9, 0.1],  # 90%的样本属于类别0，10%属于类别1
    random_state=42
)

# 查看类别分布
print(f"原始数据类别分布: {Counter(y)}")

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print(f"训练集类别分布: {Counter(y_train)}")
print(f"测试集类别分布: {Counter(y_test)}")

# 使用RandomUnderSampler进行欠采样
rus = RandomUnderSampler(random_state=42)
X_train_rus, y_train_rus = rus.fit_resample(X_train, y_train)

print(f"\nRandomUnderSampler欠采样后的训练集类别分布: {Counter(y_train_rus)}")

# 可视化欠采样后的类别分布
plt.figure(figsize=(8, 6))
sns.countplot(x=y_train_rus)
plt.title('RandomUnderSampler欠采样后的训练集类别分布')
plt.xlabel('类别')
plt.ylabel('样本数量')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()

# 使用欠采样后的数据训练模型
model_rus = RandomForestClassifier(random_state=42)
model_rus.fit(X_train_rus, y_train_rus)

# 在测试集上评估模型
y_pred_rus = model_rus.predict(X_test)
y_pred_proba_rus = model_rus.predict_proba(X_test)[:, 1]

print("\n使用RandomUnderSampler欠采样的模型评估:")
print("分类报告:")
print(classification_report(y_test, y_pred_rus))

print(f"ROC AUC得分: {roc_auc_score(y_test, y_pred_proba_rus):.4f}")

# 比较ROC曲线
fpr_rus, tpr_rus, _ = roc_curve(y_test, y_pred_proba_rus)

plt.figure(figsize=(10, 6))
plt.plot(fpr_rus, tpr_rus, 'g-', label=f'RandomUnderSampler欠采样 (AUC = {roc_auc_score(y_test, y_pred_proba_rus):.4f})')
plt.plot([0, 1], [0, 1], 'k--', label='随机猜测')
plt.xlabel('假阳性率 (FPR)')
plt.ylabel('真阳性率 (TPR)')
plt.title('ROC曲线')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
```

### 7.2 类别权重调整

除了重采样，还可以通过调整类别权重来处理不平衡数据：

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
from collections import Counter

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 创建不平衡数据集
X, y = make_classification(
    n_samples=1000, 
    n_features=20, 
    n_informative=10, 
    n_redundant=5, 
    n_classes=2, 
    weights=[0.9, 0.1],  # 90%的样本属于类别0，10%属于类别1
    random_state=42
)

# 查看类别分布
print(f"原始数据类别分布: {Counter(y)}")

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 不使用类别权重调整，直接训练模型
model_default = RandomForestClassifier(random_state=42)
model_default.fit(X_train, y_train)

# 在测试集上评估模型
y_pred_default = model_default.predict(X_test)
y_pred_proba_default = model_default.predict_proba(X_test)[:, 1]

print("\n不使用类别权重调整的模型评估:")
print("分类报告:")
print(classification_report(y_test, y_pred_default))

print(f"ROC AUC得分: {roc_auc_score(y_test, y_pred_proba_default):.4f}")

# 使用'balanced'类别权重
model_balanced = RandomForestClassifier(class_weight='balanced', random_state=42)
model_balanced.fit(X_train, y_train)

# 在测试集上评估模型
y_pred_balanced = model_balanced.predict(X_test)
y_pred_proba_balanced = model_balanced.predict_proba(X_test)[:, 1]

print("\n使用'balanced'类别权重的模型评估:")
print("分类报告:")
print(classification_report(y_test, y_pred_balanced))

print(f"ROC AUC得分: {roc_auc_score(y_test, y_pred_proba_balanced):.4f}")

# 自定义类别权重
class_weight = {0: 1.0, 1: 10.0}  # 增加类别1的权重
model_custom = RandomForestClassifier(class_weight=class_weight, random_state=42)
model_custom.fit(X_train, y_train)

# 在测试集上评估模型
y_pred_custom = model_custom.predict(X_test)
y_pred_proba_custom = model_custom.predict_proba(X_test)[:, 1]

print("\n使用自定义类别权重的模型评估:")
print("分类报告:")
print(classification_report(y_test, y_pred_custom))

print(f"ROC AUC得分: {roc_auc_score(y_test, y_pred_proba_custom):.4f}")

# 比较ROC曲线
fpr_default, tpr_default, _ = roc_curve(y_test, y_pred_proba_default)
fpr_balanced, tpr_balanced, _ = roc_curve(y_test, y_pred_proba_balanced)
fpr_custom, tpr_custom, _ = roc_curve(y_test, y_pred_proba_custom)

plt.figure(figsize=(10, 6))
plt.plot(fpr_default, tpr_default, 'b-', label=f'默认权重 (AUC = {roc_auc_score(y_test, y_pred_proba_default):.4f})')
plt.plot(fpr_balanced, tpr_balanced, 'r-', label=f'balanced权重 (AUC = {roc_auc_score(y_test, y_pred_proba_balanced):.4f})')
plt.plot(fpr_custom, tpr_custom, 'g-', label=f'自定义权重 (AUC = {roc_auc_score(y_test, y_pred_proba_custom):.4f})')
plt.plot([0, 1], [0, 1], 'k--', label='随机猜测')
plt.xlabel('假阳性率 (FPR)')
plt.ylabel('真阳性率 (TPR)')
plt.title('不同类别权重策略的ROC曲线比较')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
```

## 八、Scikit-learn在各领域的应用

### 8.1 时间序列预测

虽然Scikit-learn不是专门用于时间序列分析的库，但我们可以将时间序列问题转换为监督学习问题：

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成模拟时间序列数据
def generate_time_series(n_points, trend=0.01, seasonality=10, noise=0.1, random_state=42):
    np.random.seed(random_state)
    t = np.arange(n_points)
    # 趋势成分
    trend_component = trend * t ** 2
    # 季节性成分
    seasonal_component = 10 * np.sin(2 * np.pi * t / seasonality)
    # 噪声成分
    noise_component = noise * np.random.randn(n_points)
    # 组合所有成分
    y = trend_component + seasonal_component + noise_component
    return y

# 生成时间序列数据
y = generate_time_series(n_points=500, random_state=42)

t = np.arange(len(y))

# 可视化时间序列数据
plt.figure(figsize=(12, 6))
plt.plot(t, y)
plt.title('模拟时间序列数据')
plt.xlabel('时间')
plt.ylabel('值')
plt.grid(True)
plt.tight_layout()
plt.show()

# 将时间序列转换为监督学习问题
def series_to_supervised(data, n_in=1, n_out=1, dropnan=True):
    """将时间序列转换为监督学习数据集"""
    n_vars = 1 if type(data) is list else data.shape[1]
    df = pd.DataFrame(data)
    cols, names = list(), list()
    # 输入序列 (t-n, ... t-1)
    for i in range(n_in, 0, -1):
        cols.append(df.shift(i))
        names += [('var%d(t-%d)' % (j+1, i)) for j in range(n_vars)]
    # 预测序列 (t, t+1, ... t+n)
    for i in range(0, n_out):
        cols.append(df.shift(-i))
        if i == 0:
            names += [('var%d(t)' % (j+1)) for j in range(n_vars)]
        else:
            names += [('var%d(t+%d)' % (j+1, i)) for j in range(n_vars)]
    # 拼接所有列
    agg = pd.concat(cols, axis=1)
    agg.columns = names
    # 删除包含NaN的行
    if dropnan:
        agg.dropna(inplace=True)
    return agg

# 转换为监督学习问题
n_lag = 10  # 使用前10个时间步作为特征
n_forecast = 1  # 预测1个时间步

# 重塑数据形状以适应series_to_supervised函数
data = y.reshape(len(y), 1)

supervised_data = series_to_supervised(data, n_lag, n_forecast)

print(f"转换后的监督学习数据集形状: {supervised_data.shape}")
print("\n数据集前5行:")
print(supervised_data.head())

# 划分特征和标签
X = supervised_data.iloc[:, :n_lag]
y_supervised = supervised_data.iloc[:, n_lag:]

# 划分训练集和测试集
# 注意：对于时间序列数据，通常不使用随机划分，而是使用前一部分作为训练集，后一部分作为测试集
train_size = int(len(X) * 0.8)
X_train, X_test = X[:train_size], X[train_size:]
y_train, y_test = y_supervised[:train_size], y_supervised[train_size:]

print(f"\n训练集大小: {X_train.shape[0]}")
print(f"测试集大小: {X_test.shape[0]}")

# 创建并训练模型
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('model', RandomForestRegressor(n_estimators=100, random_state=42))
])

pipeline.fit(X_train, y_train)

# 预测
y_pred = pipeline.predict(X_test)

# 评估模型
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("\n模型评估结果:")
print(f"均方误差(MSE): {mse:.4f}")
print(f"均方根误差(RMSE): {rmse:.4f}")
print(f"决定系数(R²): {r2:.4f}")

# 可视化预测结果
# 计算测试集对应的原始时间索引
test_indices = t[-(len(y_test) + n_lag):-n_lag]

plt.figure(figsize=(12, 6))
plt.plot(test_indices, y_test.values.flatten(), 'b-', label='真实值')
plt.plot(test_indices, y_pred, 'r--', label='预测值')
plt.title('时间序列预测结果')
plt.xlabel('时间')
plt.ylabel('值')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# 特征重要性分析
feature_importance = pipeline.named_steps['model'].feature_importances_
feature_names = [f'滞后{i+1}' for i in range(n_lag)]

# 排序特征重要性
indices = np.argsort(feature_importance)[::-1]

# 可视化特征重要性
plt.figure(figsize=(12, 6))
plt.bar(range(len(feature_importance)), feature_importance[indices])
plt.xticks(range(len(feature_importance)), [feature_names[i] for i in indices], rotation=45)
plt.xlabel('滞后特征')
plt.ylabel('重要性')
plt.title('时间序列预测模型的特征重要性')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()
```

### 8.2 文本分类

Scikit-learn提供了文本特征提取和分类的功能：

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_20newsgroups
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载20个新闻组数据集
# 选择4个类别进行演示
categories = ['alt.atheism', 'soc.religion.christian', 'comp.graphics', 'sci.med']

# 加载训练集和测试集
train_data = fetch_20newsgroups(subset='train', categories=categories, shuffle=True, random_state=42)
test_data = fetch_20newsgroups(subset='test', categories=categories, shuffle=True, random_state=42)

print(f"训练集样本数: {len(train_data.data)}")
print(f"测试集样本数: {len(test_data.data)}")
print(f"类别: {train_data.target_names}")

# 查看示例文本
print("\n示例文本:")
print(train_data.data[0])
print(f"\n类别: {train_data.target_names[train_data.target[0]]}")

# 可视化类别分布
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# 训练集类别分布
train_counts = np.bincount(train_data.target)
ax1.bar(range(len(categories)), train_counts)
ax1.set_xticks(range(len(categories)))
ax1.set_xticklabels(categories, rotation=45, ha='right')
ax1.set_title('训练集类别分布')
ax1.set_xlabel('类别')
ax1.set_ylabel('样本数量')
ax1.grid(True, axis='y')

# 测试集类别分布
test_counts = np.bincount(test_data.target)
ax2.bar(range(len(categories)), test_counts)
ax2.set_xticks(range(len(categories)))
ax2.set_xticklabels(categories, rotation=45, ha='right')
ax2.set_title('测试集类别分布')
ax2.set_xlabel('类别')
ax2.set_ylabel('样本数量')
ax2.grid(True, axis='y')

plt.tight_layout()
plt.show()

# 创建文本分类Pipeline
pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(stop_words='english')),
    ('classifier', LinearSVC(random_state=42))
])

# 训练模型
pipeline.fit(train_data.data, train_data.target)

# 预测
y_pred = pipeline.predict(test_data.data)

# 评估模型
print("\n模型评估结果:")
print(classification_report(test_data.target, y_pred, target_names=test_data.target_names))

# 混淆矩阵
cm = confusion_matrix(test_data.target, y_pred)

# 可视化混淆矩阵
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=test_data.target_names, 
            yticklabels=test_data.target_names)
plt.title('文本分类混淆矩阵')
plt.xlabel('预测类别')
plt.ylabel('真实类别')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# 参数调优
param_grid = {
    'tfidf__max_df': [0.8, 0.9, 1.0],
    'tfidf__min_df': [1, 2, 5],
    'tfidf__ngram_range': [(1, 1), (1, 2)],
    'classifier__C': [0.1, 1.0, 10.0]
}

grid_search = GridSearchCV(pipeline, param_grid, cv=5, scoring='accuracy', n_jobs=-1, verbose=1)

grid_search.fit(train_data.data[:500], train_data.target[:500])  # 使用部分数据进行调优以节省时间

print(f"\n最佳参数: {grid_search.best_params_}")
print(f"最佳交叉验证得分: {grid_search.best_score_:.4f}")

# 使用最佳参数的模型
best_pipeline = grid_search.best_estimator_
best_pipeline.fit(train_data.data, train_data.target)

best_y_pred = best_pipeline.predict(test_data.data)

print("\n调优后的模型评估结果:")
print(classification_report(test_data.target, best_y_pred, target_names=test_data.target_names))

# 特征重要性分析（如果模型支持）
if hasattr(best_pipeline.named_steps['classifier'], 'coef_'):
    # 获取特征重要性
    feature_importance = best_pipeline.named_steps['classifier'].coef_[0]
    
    # 获取特征名称
    feature_names = best_pipeline.named_steps['tfidf'].get_feature_names_out()
    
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

### 8.3 图像分类

Scikit-learn可以用于简单的图像分类任务：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载MNIST数据集（注意：这可能需要一些时间和磁盘空间）
print("正在加载MNIST数据集...")
X, y = fetch_openml('mnist_784', version=1, return_X_y=True, as_frame=False, parser='auto')

# 数据预处理
# 将像素值缩放到[0, 1]范围
X = X / 255.0

# 将标签转换为整数
y = y.astype(int)

print(f"数据集形状: X={X.shape}, y={y.shape}")
print(f"唯一标签: {np.unique(y)}")

# 划分训练集和测试集
# 为了演示目的，我们只使用一小部分数据
n_samples = 5000  # 使用5000个样本进行演示
X_small, _, y_small, _ = train_test_split(X, y, train_size=n_samples, random_state=42, stratify=y)

X_train, X_test, y_train, y_test = train_test_split(X_small, y_small, test_size=0.2, random_state=42, stratify=y_small)

print(f"训练集大小: {X_train.shape[0]}")
print(f"测试集大小: {X_test.shape[0]}")

# 可视化一些样本
plt.figure(figsize=(12, 6))
for i in range(10):
    plt.subplot(2, 5, i+1)
    plt.imshow(X_train[i].reshape(28, 28), cmap='gray')
    plt.title(f'标签: {y_train[i]}')
    plt.axis('off')
plt.tight_layout()
plt.show()

# 创建并训练随机森林分类器
# 注意：对于大型图像数据集，随机森林可能不是最佳选择，但它简单易用
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)

print("正在训练模型...")
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 评估模型
print("\n模型评估结果:")
print(classification_report(y_test, y_pred))

# 混淆矩阵
cm = confusion_matrix(y_test, y_pred)

# 可视化混淆矩阵
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=np.unique(y), 
            yticklabels=np.unique(y))
plt.title('MNIST数字分类混淆矩阵')
plt.xlabel('预测标签')
plt.ylabel('真实标签')
plt.tight_layout()
plt.show()

# 可视化错误分类的样本
# 找到错误分类的索引
incorrect_indices = np.where(y_pred != y_test)[0]

if len(incorrect_indices) > 0:
    # 可视化前10个错误分类的样本
    n_errors = min(10, len(incorrect_indices))
    plt.figure(figsize=(12, 6))
    
    for i, idx in enumerate(incorrect_indices[:n_errors]):
        plt.subplot(2, 5, i+1)
        plt.imshow(X_test[idx].reshape(28, 28), cmap='gray')
        plt.title(f'真实: {y_test[idx]}, 预测: {y_pred[idx]}')
        plt.axis('off')
    
    plt.tight_layout()
    plt.show()

# 特征重要性分析
# 获取特征重要性
feature_importance = model.feature_importances_

# 重塑为28x28图像
importance_image = feature_importance.reshape(28, 28)

# 可视化特征重要性
plt.figure(figsize=(10, 8))
plt.imshow(importance_image, cmap='hot')
plt.colorbar(label='重要性')
plt.title('MNIST数字分类的像素重要性热力图')
plt.axis('off')
plt.tight_layout()
plt.show()
```

### 8.4 推荐系统

Scikit-learn可以用于构建简单的协同过滤推荐系统：

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成模拟推荐系统数据
def generate_recommendation_data(n_users=100, n_items=50, n_ratings=1000, random_state=42):
    """生成用户-物品评分数据"""
    np.random.seed(random_state)
    
    # 随机生成用户ID、物品ID和评分
    user_ids = np.random.randint(0, n_users, size=n_ratings)
    item_ids = np.random.randint(0, n_items, size=n_ratings)
    ratings = np.random.randint(1, 6, size=n_ratings)  # 1-5分
    
    # 创建DataFrame
    data = pd.DataFrame({
        'user_id': user_ids,
        'item_id': item_ids,
        'rating': ratings
    })
    
    # 移除重复的用户-物品对（保留最后一个评分）
    data = data.drop_duplicates(subset=['user_id', 'item_id'], keep='last')
    
    return data

# 生成数据
data = generate_recommendation_data(random_state=42)

print(f"生成的数据形状: {data.shape}")
print("\n数据示例:")
print(data.head())

# 创建用户-物品评分矩阵
user_item_matrix = data.pivot_table(index='user_id', columns='item_id', values='rating').fillna(0)

print(f"\n用户-物品矩阵形状: {user_item_matrix.shape}")

# 可视化用户-物品评分矩阵的密度
plt.figure(figsize=(10, 8))
plt.spy(user_item_matrix, markersize=1)
plt.title('用户-物品评分矩阵（非零评分）')
plt.xlabel('物品ID')
plt.ylabel('用户ID')
plt.tight_layout()
plt.show()

# 计算用户相似度（基于余弦相似度）
user_similarity = cosine_similarity(user_item_matrix)
user_similarity_df = pd.DataFrame(user_similarity, index=user_item_matrix.index, columns=user_item_matrix.index)

print(f"\n用户相似度矩阵形状: {user_similarity_df.shape}")

# 可视化用户相似度矩阵（前20个用户）
plt.figure(figsize=(10, 8))
sns.heatmap(user_similarity_df.iloc[:20, :20], cmap='coolwarm', vmin=-1, vmax=1)
plt.title('用户相似度矩阵（前20个用户）')
plt.xlabel('用户ID')
plt.ylabel('用户ID')
plt.tight_layout()
plt.show()

# 基于用户的协同过滤推荐
def user_based_recommendation(user_id, user_item_matrix, user_similarity_df, n_items=5):
    """基于用户的协同过滤推荐"""
    # 获取用户评分
    user_ratings = user_item_matrix.loc[user_id]
    
    # 获取用户未评分的物品
    unrated_items = user_ratings[user_ratings == 0].index
    
    # 如果用户已经评分了所有物品，则返回空
    if len(unrated_items) == 0:
        return pd.Series(dtype=float)
    
    # 获取相似用户
    similar_users = user_similarity_df[user_id].sort_values(ascending=False).iloc[1:]  # 排除自己
    
    # 对每个未评分物品计算预测评分
    predictions = {}
    
    for item_id in unrated_items:
        # 获取对该物品有评分的用户
        users_who_rated = user_item_matrix[user_item_matrix[item_id] > 0].index
        
        # 计算加权平均评分
        numerator = 0
        denominator = 0
        
        for sim_user_id in users_who_rated:
            if sim_user_id in similar_users.index:
                similarity = similar_users[sim_user_id]
                rating = user_item_matrix.loc[sim_user_id, item_id]
                numerator += similarity * rating
                denominator += abs(similarity)
        
        # 计算预测评分（如果有足够的相似用户评分）
        if denominator > 0:
            predictions[item_id] = numerator / denominator
    
    # 转换为Series并排序
    predictions_series = pd.Series(predictions).sort_values(ascending=False)
    
    # 返回前n_items个推荐
    return predictions_series.head(n_items)

# 为用户0生成推荐
user_id = 0
recommendations = user_based_recommendation(user_id, user_item_matrix, user_similarity_df, n_items=10)

print(f"\n为用户{user_id}推荐的物品:")
print(recommendations)

# 矩阵分解（使用SVD）
# 中心化评分矩阵（减去用户平均评分）
user_means = user_item_matrix.mean(axis=1)
user_item_centered = user_item_matrix.sub(user_means, axis=0).fillna(0)

# 使用SVD进行矩阵分解
n_components = 10  # 潜在因子数量
svd = TruncatedSVD(n_components=n_components, random_state=42)
user_factors = svd.fit_transform(user_item_centered)
item_factors = svd.components_.T

print(f"\n用户因子矩阵形状: {user_factors.shape}")
print(f"物品因子矩阵形状: {item_factors.shape}")

# 计算重建误差
reconstructed_matrix = np.dot(user_factors, item_factors.T) + user_means.values.reshape(-1, 1)
rmse = np.sqrt(np.mean((user_item_matrix - reconstructed_matrix) ** 2))
print(f"SVD重建RMSE: {rmse:.4f}")

# 基于SVD的推荐
def svd_based_recommendation(user_id, user_means, user_factors, item_factors, user_item_matrix, n_items=5):
    """基于SVD的推荐"""
    # 获取用户评分
    user_ratings = user_item_matrix.loc[user_id]
    
    # 获取用户未评分的物品
    unrated_items = user_ratings[user_ratings == 0].index
    
    # 如果用户已经评分了所有物品，则返回空
    if len(unrated_items) == 0:
        return pd.Series(dtype=float)
    
    # 获取用户索引
    user_idx = user_item_matrix.index.get_loc(user_id)
    
    # 获取用户因子
    user_factor = user_factors[user_idx]
    
    # 对每个未评分物品计算预测评分
    predictions = {}
    
    for item_id in unrated_items:
        # 获取物品索引
        item_idx = user_item_matrix.columns.get_loc(item_id)
        
        # 获取物品因子
        item_factor = item_factors[item_idx]
        
        # 计算预测评分（用户平均评分 + 用户因子和物品因子的点积）
        predicted_rating = user_means[user_id] + np.dot(user_factor, item_factor)
        
        predictions[item_id] = predicted_rating
    
    # 转换为Series并排序
    predictions_series = pd.Series(predictions).sort_values(ascending=False)
    
    # 返回前n_items个推荐
    return predictions_series.head(n_items)

# 为用户0生成基于SVD的推荐
svd_recommendations = svd_based_recommendation(
    user_id, user_means, user_factors, item_factors, user_item_matrix, n_items=10
)

print(f"\n为用户{user_id}基于SVD推荐的物品:")
print(svd_recommendations)
```

## 九、模型部署

训练好的模型需要部署到生产环境才能为业务创造价值。

### 9.1 模型保存与加载

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import os

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载数据集
data = fetch_california_housing()
X, y = data.data, data.target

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

# 创建模型保存目录
model_dir = "saved_models"
if not os.path.exists(model_dir):
    os.makedirs(model_dir)

# 保存模型（使用joblib）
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

# 保存完整的Pipeline（包含预处理和模型）
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

# 创建Pipeline
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('model', RandomForestRegressor(n_estimators=100, random_state=42))
])

# 训练Pipeline
pipeline.fit(X_train, y_train)

# 评估Pipeline
pipeline_y_pred = pipeline.predict(X_test)
pipeline_mse = mean_squared_error(y_test, pipeline_y_pred)
pipeline_rmse = np.sqrt(pipeline_mse)
pipeline_r2 = r2_score(y_test, pipeline_y_pred)

print("\nPipeline评估结果:")
print(f"均方误差(MSE): {pipeline_mse:.4f}")
print(f"均方根误差(RMSE): {pipeline_rmse:.4f}")
print(f"决定系数(R²): {pipeline_r2:.4f}")

# 保存Pipeline
pipeline_path = os.path.join(model_dir, "pipeline_housing_model.joblib")
joblib.dump(pipeline, pipeline_path)

print(f"\nPipeline已保存至: {pipeline_path}")

# 加载Pipeline
loaded_pipeline = joblib.load(pipeline_path)

# 使用加载的Pipeline进行预测
loaded_pipeline_y_pred = loaded_pipeline.predict(X_test)

# 验证加载的Pipeline性能
loaded_pipeline_mse = mean_squared_error(y_test, loaded_pipeline_y_pred)
loaded_pipeline_rmse = np.sqrt(loaded_pipeline_mse)
loaded_pipeline_r2 = r2_score(y_test, loaded_pipeline_y_pred)

print("\n加载的Pipeline评估结果:")
print(f"均方误差(MSE): {loaded_pipeline_mse:.4f}")
print(f"均方根误差(RMSE): {loaded_pipeline_rmse:.4f}")
print(f"决定系数(R²): {loaded_pipeline_r2:.4f}")
```

### 9.2 使用Flask部署模型

```python
# 以下代码需要保存为一个单独的Python文件，例如app.py

import numpy as np
import pandas as pd
import joblib
from flask import Flask, request, jsonify, render_template
import os

# 创建Flask应用
app = Flask(__name__)

# 加载模型
model_dir = "saved_models"
model_path = os.path.join(model_dir, "pipeline_housing_model.joblib")
model = joblib.load(model_path)

# 定义特征名称（根据California Housing数据集）
feature_names = [
    "MedInc", "HouseAge", "AveRooms", "AveBedrms",
    "Population", "AveOccup", "Latitude", "Longitude"
]

# 定义主页路由
@app.route('/')
def home():
    return render_template('index.html')

# 定义预测路由
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # 获取JSON数据
        data = request.get_json()
        
        # 验证数据
        if not data or 'features' not in data:
            return jsonify({'error': '无效的输入数据'}), 400
        
        # 提取特征
        features = data['features']
        
        # 验证特征数量
        if len(features) != len(feature_names):
            return jsonify({'error': f'需要{len(feature_names)}个特征，但提供了{len(features)}个'}), 400
        
        # 转换为NumPy数组
        features_array = np.array(features).reshape(1, -1)
        
        # 进行预测
        prediction = model.predict(features_array)
        
        # 返回预测结果
        return jsonify({
            'prediction': float(prediction[0]),
            'features': features,
            'feature_names': feature_names
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# 定义批量预测路由
@app.route('/batch_predict', methods=['POST'])
def batch_predict():
    try:
        # 获取JSON数据
        data = request.get_json()
        
        # 验证数据
        if not data or 'data' not in data:
            return jsonify({'error': '无效的输入数据'}), 400
        
        # 提取批量特征
        batch_features = data['data']
        
        # 转换为NumPy数组
        features_array = np.array(batch_features)
        
        # 进行批量预测
        predictions = model.predict(features_array)
        
        # 返回预测结果
        return jsonify({
            'predictions': predictions.tolist(),
            'num_samples': len(batch_features)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# 定义模型信息路由
@app.route('/model_info', methods=['GET'])
def model_info():
    return jsonify({
        'model_type': str(type(model).__name__),
        'feature_names': feature_names,
        'num_features': len(feature_names)
    })

# 启动应用
if __name__ == '__main__':
    # 在生产环境中，应该使用合适的WSGI服务器，如Gunicorn或uWSGI
    # 这里使用Flask内置的开发服务器，仅用于测试
    app.run(debug=True, host='0.0.0.0', port=5000)
```

为了让上面的Flask应用正常工作，你还需要创建一个简单的HTML模板文件。在与app.py相同的目录下创建一个templates文件夹，然后在其中创建index.html文件：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>房价预测模型</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; }
        input { width: 100%; padding: 8px; box-sizing: border-box; }
        button { padding: 10px 15px; background-color: #4CAF50; color: white; border: none; cursor: pointer; }
        button:hover { background-color: #45a049; }
        .result { margin-top: 20px; padding: 15px; background-color: #f0f0f0; }
    </style>
</head>
<body>
    <h1>房价预测模型</h1>
    <form id="predictionForm">
        <div class="form-group">
            <label for="MedInc">人均收入中位数:</label>
            <input type="number" id="MedInc" step="0.01" required>
        </div>
        <div class="form-group">
            <label for="HouseAge">房屋年龄中位数:</label>
            <input type="number" id="HouseAge" step="1" required>
        </div>
        <div class="form-group">
            <label for="AveRooms">平均房间数:</label>
            <input type="number" id="AveRooms" step="0.01" required>
        </div>
        <div class="form-group">
            <label for="AveBedrms">平均卧室数:</label>
            <input type="number" id="AveBedrms" step="0.01" required>
        </div>
        <div class="form-group">
            <label for="Population">人口数量:</label>
            <input type="number" id="Population" step="1" required>
        </div>
        <div class="form-group">
            <label for="AveOccup">平均占用:</label>
            <input type="number" id="AveOccup" step="0.01" required>
        </div>
        <div class="form-group">
            <label for="Latitude">纬度:</label>
            <input type="number" id="Latitude" step="0.0001" required>
        </div>
        <div class="form-group">
            <label for="Longitude">经度:</label>
            <input type="number" id="Longitude" step="0.0001" required>
        </div>
        <button type="submit">预测房价</button>
    </form>
    
    <div class="result" id="result">
        <h2>预测结果将显示在这里</h2>
    </div>
    
    <script>
        document.getElementById('predictionForm').addEventListener('submit', function(e) {
            e.preventDefault();
            
            // 收集表单数据
            const features = [
                parseFloat(document.getElementById('MedInc').value),
                parseInt(document.getElementById('HouseAge').value),
                parseFloat(document.getElementById('AveRooms').value),
                parseFloat(document.getElementById('AveBedrms').value),
                parseInt(document.getElementById('Population').value),
                parseFloat(document.getElementById('AveOccup').value),
                parseFloat(document.getElementById('Latitude').value),
                parseFloat(document.getElementById('Longitude').value)
            ];
            
            // 发送请求到API
            fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ features: features })
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    document.getElementById('result').innerHTML = `<h2>错误</h2><p>${data.error}</p>`;
                } else {
                    document.getElementById('result').innerHTML = `<h2>预测结果</h2><p>预测房价: $${(data.prediction * 100000).toFixed(2)}</p>`;
                }
            })
            .catch(error => {
                document.getElementById('result').innerHTML = `<h2>错误</h2><p>请求失败: ${error}</p>`;
            });
        });
    </script>
</body>
</html>
```

## 十、总结与下一步学习建议

### 10.1 本节课总结

在本节课中，我们深入学习了Scikit-learn的高级功能和应用，包括：

1. **高级特征工程**：学习了多项式特征、交互特征、递归特征消除、SelectFromModel、PCA和t-SNE等技术
2. **集成学习进阶**：探索了XGBoost、LightGBM和Stacking等高级集成方法
3. **超参数优化进阶**：掌握了随机搜索和贝叶斯优化等高效的超参数调优技术
4. **模型解释性**：学习了SHAP和LIME等模型解释工具
5. **处理不平衡数据**：了解了SMOTE过采样、RandomUnderSampler欠采样和类别权重调整等方法
6. **多领域应用**：探索了Scikit-learn在时间序列预测、文本分类、图像分类和推荐系统中的应用
7. **模型部署**：学习了如何保存、加载和部署模型

### 10.2 下一步学习建议

1. **深入学习深度学习**：Scikit-learn主要关注传统机器学习算法，对于复杂的图像、文本和语音处理任务，深度学习可能更合适。可以学习TensorFlow和PyTorch等深度学习框架。

2. **学习大型数据集处理技术**：Scikit-learn在处理大型数据集时可能会遇到性能瓶颈。可以学习Dask、Vaex等库来处理超出内存的数据集。

3. **探索自动机器学习(AutoML)**：AutoML可以自动完成特征工程、模型选择和超参数优化等任务，显著提高工作效率。可以学习TPOT、H2O.ai等AutoML工具。

4. **学习分布式机器学习**：对于超大规模数据集，可以学习使用Spark MLlib等分布式机器学习框架。

5. **实践更多真实项目**：通过实际项目巩固所学知识，尝试解决Kaggle等平台上的竞赛问题。

6. **了解前沿研究**：关注机器学习领域的最新研究进展，了解新技术和方法。

通过不断学习和实践，你将能够更加熟练地应用Scikit-learn解决各种复杂的机器学习问题，为你的项目和职业发展增添竞争力。