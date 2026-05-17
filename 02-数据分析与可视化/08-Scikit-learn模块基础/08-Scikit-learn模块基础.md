# Scikit-learn模块基础

> 从零开始学习最流行的Python机器学习库，掌握数据挖掘和预测建模的核心技能

## 一、Scikit-learn简介

Scikit-learn（简称sklearn）是Python中最受欢迎的机器学习库之一，它提供了简单高效的数据挖掘和数据分析工具，适合各种机器学习任务。

### 1.1 Scikit-learn的优势

- **简单易用**：统一的API接口设计，使得不同算法的使用方式保持一致
- **功能全面**：包含分类、回归、聚类、降维、模型选择和预处理等多种功能
- **文档完善**：提供详细的使用文档和丰富的示例
- **性能优异**：底层使用NumPy、SciPy和Cython实现，保证计算效率
- **社区活跃**：拥有庞大的用户社区和活跃的开发者团队

### 1.2 适用场景

Scikit-learn适用于各种机器学习任务，包括但不限于：
- 分类问题（如垃圾邮件识别、图像分类）
- 回归问题（如房价预测、股票预测）
- 聚类分析（如用户分群、市场细分）
- 数据降维（如特征提取、可视化）
- 特征工程（如特征选择、特征缩放）
- 模型评估和选择

## 二、学习目标

通过本章节的学习，你将能够：

1. 了解Scikit-learn的基本架构和设计理念
2. 掌握Scikit-learn的安装和基本使用方法
3. 理解机器学习的基本流程和Scikit-learn中的实现方式
4. 学会使用Scikit-learn进行数据预处理和特征工程
5. 掌握常用的分类、回归、聚类算法及其应用
6. 了解模型评估和选择的方法
7. 能够将Scikit-learn应用到实际的数据挖掘和分析项目中

## 三、安装与导入

### 3.1 安装Scikit-learn

Scikit-learn依赖于NumPy和SciPy，建议使用pip或conda进行安装：

```bash
# 使用pip安装
pip install scikit-learn

# 使用conda安装
conda install scikit-learn
```

### 3.2 导入Scikit-learn模块

在Python代码中，我们通常这样导入Scikit-learn的各个模块：

```python
# 导入Scikit-learn的基本模块
import sklearn

# 导入常用的子模块
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.svm import SVC, SVR
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, mean_squared_error
```

## 四、机器学习基本流程

在Scikit-learn中，典型的机器学习流程包括以下几个步骤：

1. **数据加载与预处理**
2. **特征工程**
3. **模型选择与训练**
4. **模型评估**
5. **模型调优**
6. **预测与部署**

下面我们通过一个简单的例子来了解Scikit-learn的基本使用流程：

```python
# 1. 数据加载
from sklearn.datasets import load_iris
data = load_iris()
X, y = data.data, data.target

# 2. 数据分割
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. 模型选择与训练
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 4. 模型评估
from sklearn.metrics import accuracy_score
 y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"模型准确率: {accuracy:.4f}")

# 5. 模型调优（简单示例）
from sklearn.model_selection import GridSearchCV
param_grid = {'n_estimators': [50, 100, 200]}
grid_search = GridSearchCV(model, param_grid, cv=5)
grid_search.fit(X_train, y_train)
print(f"最佳参数: {grid_search.best_params_}")

# 6. 使用最优模型进行预测
best_model = grid_search.best_estimator_
y_pred_best = best_model.predict(X_test)
```

## 五、数据预处理与特征工程

数据预处理是机器学习流程中非常重要的一步，它直接影响模型的性能。Scikit-learn提供了丰富的数据预处理工具。

### 5.1 数据清洗

```python
# 处理缺失值
from sklearn.impute import SimpleImputer
imputer = SimpleImputer(strategy='mean')  # 也可以使用'median'、'most_frequent'等策略
X_imputed = imputer.fit_transform(X)

# 处理分类特征
from sklearn.preprocessing import OneHotEncoder
encoder = OneHotEncoder()
categorical_features = X[:, [0, 2]]  # 假设第0列和第2列是分类特征
X_encoded = encoder.fit_transform(categorical_features).toarray()
```

### 5.2 特征缩放

```python
# 标准化（使特征均值为0，方差为1）
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 归一化（将特征缩放到[0, 1]区间）
from sklearn.preprocessing import MinMaxScaler
min_max_scaler = MinMaxScaler()
X_normalized = min_max_scaler.fit_transform(X)
```

### 5.3 特征选择

```python
# 基于方差的特征选择
from sklearn.feature_selection import VarianceThreshold
selector = VarianceThreshold(threshold=0.1)  # 移除方差小于0.1的特征
X_selected = selector.fit_transform(X)

# 基于模型的特征选择
from sklearn.feature_selection import SelectFromModel
from sklearn.ensemble import RandomForestClassifier
selector = SelectFromModel(RandomForestClassifier(n_estimators=100))
X_selected = selector.fit_transform(X, y)
```

### 5.4 特征提取

```python
# 主成分分析（PCA）降维
from sklearn.decomposition import PCA
pca = PCA(n_components=2)  # 降维到2个主成分
X_pca = pca.fit_transform(X)

# 线性判别分析（LDA）降维
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
lda = LinearDiscriminantAnalysis(n_components=2)
X_lda = lda.fit_transform(X, y)
```

## 六、常用机器学习算法

Scikit-learn实现了各种机器学习算法，下面介绍一些最常用的算法及其应用场景。

### 6.1 分类算法

#### 逻辑回归
```python
from sklearn.linear_model import LogisticRegression

# 创建逻辑回归模型
model = LogisticRegression(random_state=42)

# 训练模型
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 概率预测
y_pred_proba = model.predict_proba(X_test)
```

#### 决策树
```python
from sklearn.tree import DecisionTreeClassifier

# 创建决策树模型
model = DecisionTreeClassifier(max_depth=5, random_state=42)

# 训练模型
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 特征重要性
feature_importance = model.feature_importances_
```

#### 随机森林
```python
from sklearn.ensemble import RandomForestClassifier

# 创建随机森林模型
model = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)

# 训练模型
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 特征重要性
feature_importance = model.feature_importances_
```

#### 支持向量机
```python
from sklearn.svm import SVC

# 创建支持向量机模型
model = SVC(kernel='rbf', C=1.0, gamma='scale', probability=True, random_state=42)

# 训练模型
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 概率预测（需要设置probability=True）
y_pred_proba = model.predict_proba(X_test)
```

### 6.2 回归算法

#### 线性回归
```python
from sklearn.linear_model import LinearRegression

# 创建线性回归模型
model = LinearRegression()

# 训练模型
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 模型系数
coefficients = model.coef_
intercept = model.intercept_
```

#### 决策树回归
```python
from sklearn.tree import DecisionTreeRegressor

# 创建决策树回归模型
model = DecisionTreeRegressor(max_depth=5, random_state=42)

# 训练模型
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 特征重要性
feature_importance = model.feature_importances_
```

#### 随机森林回归
```python
from sklearn.ensemble import RandomForestRegressor

# 创建随机森林回归模型
model = RandomForestRegressor(n_estimators=100, max_depth=5, random_state=42)

# 训练模型
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 特征重要性
feature_importance = model.feature_importances_
```

### 6.3 聚类算法

#### K-means聚类
```python
from sklearn.cluster import KMeans

# 创建K-means聚类模型
model = KMeans(n_clusters=3, random_state=42)

# 训练模型
model.fit(X)

# 预测聚类标签
cluster_labels = model.predict(X)

# 获取聚类中心
cluster_centers = model.cluster_centers_
```

#### DBSCAN聚类
```python
from sklearn.cluster import DBSCAN

# 创建DBSCAN聚类模型
model = DBSCAN(eps=0.5, min_samples=5)

# 预测聚类标签（DBSCAN不需要显式训练）
cluster_labels = model.fit_predict(X)
```

## 七、模型评估与选择

### 7.1 分类模型评估指标

```python
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

# 准确率
accuracy = accuracy_score(y_test, y_pred)

# 精确率
precision = precision_score(y_test, y_pred, average='macro')  # 多分类问题使用macro或weighted

# 召回率
recall = recall_score(y_test, y_pred, average='macro')

# F1分数
f1 = f1_score(y_test, y_pred, average='macro')

# 混淆矩阵
cm = confusion_matrix(y_test, y_pred)

# ROC曲线和AUC（二分类问题）
from sklearn.metrics import roc_curve, auc
fpr, tpr, thresholds = roc_curve(y_test, y_pred_proba[:, 1])
roc_auc = auc(fpr, tpr)
```

### 7.2 回归模型评估指标

```python
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# 均方误差（MSE）
mse = mean_squared_error(y_test, y_pred)

# 均方根误差（RMSE）
rmse = mean_squared_error(y_test, y_pred, squared=False)

# 平均绝对误差（MAE）
mae = mean_absolute_error(y_test, y_pred)

# 决定系数（R²）
r2 = r2_score(y_test, y_pred)
```

### 7.3 交叉验证

```python
from sklearn.model_selection import cross_val_score

# 5折交叉验证
scores = cross_val_score(model, X, y, cv=5, scoring='accuracy')
mean_accuracy = scores.mean()
```

### 7.4 网格搜索调优

```python
from sklearn.model_selection import GridSearchCV

# 定义参数网格
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [None, 5, 10],
    'min_samples_split': [2, 5, 10]
}

# 创建网格搜索对象
grid_search = GridSearchCV(RandomForestClassifier(random_state=42),
                           param_grid, cv=5, scoring='accuracy')

# 执行网格搜索
grid_search.fit(X_train, y_train)

# 获取最佳参数
best_params = grid_search.best_params_

# 获取最佳模型
best_model = grid_search.best_estimator_

# 使用最佳模型进行预测
y_pred_best = best_model.predict(X_test)
```

## 八、Pipeline流水线

Pipeline可以将多个数据预处理步骤和模型训练步骤组合成一个完整的工作流，简化代码并避免数据泄露。

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV

# 创建Pipeline
pipeline = Pipeline([
    ('scaler', StandardScaler()),  # 数据标准化
    ('classifier', RandomForestClassifier(random_state=42))  # 分类器
])

# 定义参数网格（注意参数名的写法）
param_grid = {
    'classifier__n_estimators': [50, 100, 200],
    'classifier__max_depth': [None, 5, 10]
}

# 创建网格搜索对象
grid_search = GridSearchCV(pipeline, param_grid, cv=5, scoring='accuracy')

# 执行网格搜索
grid_search.fit(X_train, y_train)

# 使用最佳模型进行预测
y_pred = grid_search.predict(X_test)
```

## 九、实战案例：信用卡欺诈检测

下面我们通过一个实际案例来展示Scikit-learn的综合应用。

### 9.1 案例背景

信用卡欺诈检测是一个典型的二分类问题，我们需要根据交易数据识别出欺诈交易。

### 9.2 数据加载与预处理

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 加载数据（假设数据已下载到本地）
df = pd.read_csv('creditcard.csv')

# 查看数据基本信息
print(df.info())
print(df.describe())

# 检查类别分布
print(df['Class'].value_counts())

# 分割特征和标签
X = df.drop('Class', axis=1)
y = df['Class']

# 数据分割
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 数据标准化
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

### 9.3 模型训练与评估

```python
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

# 定义多个模型
models = {
    'Logistic Regression': LogisticRegression(random_state=42, class_weight='balanced'),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced'),
    'SVM': SVC(kernel='rbf', C=1.0, gamma='scale', probability=True, random_state=42, class_weight='balanced')
}

# 训练并评估每个模型
for name, model in models.items():
    # 训练模型
    model.fit(X_train_scaled, y_train)
    
    # 预测
    y_pred = model.predict(X_test_scaled)
    y_pred_proba = model.predict_proba(X_test_scaled)[:, 1] if hasattr(model, 'predict_proba') else None
    
    # 评估模型
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)
    
    print(f"\n{name}模型评估结果:")
    print(f"准确率: {accuracy:.4f}")
    print(f"精确率: {precision:.4f}")
    print(f"召回率: {recall:.4f}")
    print(f"F1分数: {f1:.4f}")
    print("混淆矩阵:")
    print(cm)
```

### 9.4 模型调优

```python
from sklearn.model_selection import GridSearchCV

# 定义随机森林的参数网格
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [None, 10, 20],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4]
}

# 创建网格搜索对象
grid_search = GridSearchCV(RandomForestClassifier(random_state=42, class_weight='balanced'),
                           param_grid, cv=5, scoring='f1', n_jobs=-1)

# 执行网格搜索
grid_search.fit(X_train_scaled, y_train)

# 获取最佳参数和最佳模型
print(f"最佳参数: {grid_search.best_params_}")
best_rf_model = grid_search.best_estimator_

# 使用最佳模型进行预测和评估
y_pred_best = best_rf_model.predict(X_test_scaled)

# 评估模型性能
accuracy = accuracy_score(y_test, y_pred_best)
precision = precision_score(y_test, y_pred_best)
recall = recall_score(y_test, y_pred_best)
f1 = f1_score(y_test, y_pred_best)

print(f"\n调优后的随机森林模型评估结果:")
print(f"准确率: {accuracy:.4f}")
print(f"精确率: {precision:.4f}")
print(f"召回率: {recall:.4f}")
print(f"F1分数: {f1:.4f}")
```

### 9.5 特征重要性分析

```python
import matplotlib.pyplot as plt
import numpy as np

# 获取特征重要性
feature_importance = best_rf_model.feature_importances_
feature_names = X.columns

# 排序特征重要性
indices = np.argsort(feature_importance)[::-1]

# 可视化特征重要性
plt.figure(figsize=(12, 8))
plt.title('特征重要性')
plt.bar(range(X.shape[1]), feature_importance[indices])
plt.xticks(range(X.shape[1]), feature_names[indices], rotation=90)
plt.tight_layout()
plt.show()

# 输出最重要的10个特征
print("最重要的10个特征:")
for i in range(10):
    print(f"{i+1}. {feature_names[indices[i]]}: {feature_importance[indices[i]]:.4f}")
```

## 十、资源推荐

1. **官方文档**：Scikit-learn的官方文档是学习的首选资源，包含详细的教程和API参考。
   - <mcurl name=