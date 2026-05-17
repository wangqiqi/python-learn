# Scikit-learn模块基础练习

> 通过实践练习，巩固Scikit-learn的核心概念和操作技巧，提升机器学习建模能力。

## 一、学习目标

通过完成以下练习，你将能够：

1. 熟练掌握Scikit-learn的基本数据预处理和特征工程方法
2. 能够独立构建和评估常见的机器学习模型
3. 掌握分类、回归和聚类算法的应用场景和使用方法
4. 了解模型评估和选择的标准流程
5. 能够使用Pipeline流水线简化机器学习工作流
6. 能够将Scikit-learn应用到实际的数据分析和建模项目中

## 二、基础练习

### 2.1 数据预处理

**练习1：缺失值处理**

1. 导入`numpy`和`sklearn.impute`模块。
2. 创建一个包含缺失值的二维数组`X`。
3. 使用`SimpleImputer`类分别用均值、中位数和众数填充缺失值。
4. 比较不同填充策略的结果差异。

**参考答案：**

```python
import numpy as np
from sklearn.impute import SimpleImputer

# 创建包含缺失值的二维数组
X = np.array([
    [1.0, 2.0, np.nan],
    [3.0, np.nan, 4.0],
    [5.0, 6.0, 7.0],
    [np.nan, 8.0, 9.0]
])

print("原始数据:")
print(X)

# 使用均值填充缺失值
imputer_mean = SimpleImputer(strategy='mean')
X_mean_imputed = imputer_mean.fit_transform(X)
print("\n使用均值填充缺失值:")
print(X_mean_imputed)

# 使用中位数填充缺失值
imputer_median = SimpleImputer(strategy='median')
X_median_imputed = imputer_median.fit_transform(X)
print("\n使用中位数填充缺失值:")
print(X_median_imputed)

# 使用众数填充缺失值
imputer_mode = SimpleImputer(strategy='most_frequent')
X_mode_imputed = imputer_mode.fit_transform(X)
print("\n使用众数填充缺失值:")
print(X_mode_imputed)
```

**练习2：特征缩放**

1. 导入`sklearn.preprocessing`模块。
2. 使用`StandardScaler`将数据标准化。
3. 使用`MinMaxScaler`将数据归一化到[0, 1]区间。
4. 比较标准化和归一化的结果差异。

**参考答案：**

```python
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler

# 创建示例数据
X = np.array([
    [10.0, 2.0],
    [5.0, 8.0],
    [3.0, 4.0],
    [7.0, 6.0]
])

print("原始数据:")
print(X)
print(f"均值: {X.mean(axis=0)}")
print(f"标准差: {X.std(axis=0)}")

# 数据标准化
scaler_std = StandardScaler()
X_std = scaler_std.fit_transform(X)
print("\n标准化后的数据:")
print(X_std)
print(f"均值: {X_std.mean(axis=0).round(4)}")  # 应该接近0
print(f"标准差: {X_std.std(axis=0).round(4)}")  # 应该接近1

# 数据归一化
scaler_minmax = MinMaxScaler()
X_minmax = scaler_minmax.fit_transform(X)
print("\n归一化后的数据:")
print(X_minmax)
print(f"最小值: {X_minmax.min(axis=0)}")  # 应该是0
print(f"最大值: {X_minmax.max(axis=0)}")  # 应该是1
```

### 2.2 分类算法基础

**练习3：逻辑回归分类**

1. 加载鸢尾花数据集。
2. 划分训练集和测试集（测试集比例为20%）。
3. 训练逻辑回归模型。
4. 在测试集上评估模型性能，计算准确率、精确率、召回率和F1分数。
5. 可视化混淆矩阵。

**参考答案：**

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载鸢尾花数据集
data = load_iris()
X, y = data.data, data.target

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 数据标准化
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 训练逻辑回归模型
model = LogisticRegression(random_state=42)
model.fit(X_train_scaled, y_train)

# 预测
y_pred = model.predict(X_test_scaled)

# 评估模型性能
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='macro')
recall = recall_score(y_test, y_pred, average='macro')
f1 = f1_score(y_test, y_pred, average='macro')

print("逻辑回归模型评估结果:")
print(f"准确率: {accuracy:.4f}")
print(f"精确率: {precision:.4f}")
print(f"召回率: {recall:.4f}")
print(f"F1分数: {f1:.4f}")

# 混淆矩阵
cm = confusion_matrix(y_test, y_pred)

# 可视化混淆矩阵
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=data.target_names, 
            yticklabels=data.target_names)
plt.title('逻辑回归模型混淆矩阵')
plt.xlabel('预测类别')
plt.ylabel('真实类别')
plt.tight_layout()
plt.show()
```

**练习4：决策树分类**

1. 加载鸢尾花数据集。
2. 训练决策树分类模型，设置最大深度为3。
3. 在测试集上评估模型性能。
4. 可视化决策树结构。
5. 分析特征重要性。

**参考答案：**

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载鸢尾花数据集
data = load_iris()
X, y = data.data, data.target
feature_names = data.feature_names
class_names = data.target_names

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 训练决策树模型
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 评估模型性能
accuracy = accuracy_score(y_test, y_pred)
print(f"决策树模型准确率: {accuracy:.4f}")

# 可视化决策树结构
plt.figure(figsize=(15, 10))
plot_tree(model, feature_names=feature_names, class_names=class_names, 
          filled=True, rounded=True, fontsize=12)
plt.title('决策树结构可视化')
plt.tight_layout()
plt.show()

# 分析特征重要性
feature_importance = model.feature_importances_

print("\n特征重要性:")
for i, (feature, importance) in enumerate(zip(feature_names, feature_importance)):
    print(f"{i+1}. {feature}: {importance:.4f}")

# 可视化特征重要性
plt.figure(figsize=(10, 6))
plt.barh(feature_names, feature_importance)
plt.xlabel('重要性')
plt.ylabel('特征')
plt.title('决策树特征重要性')
plt.grid(True, axis='x')
plt.tight_layout()
plt.show()
```

### 2.3 回归算法基础

**练习5：线性回归**

1. 生成一组模拟回归数据（使用`sklearn.datasets.make_regression`）。
2. 划分训练集和测试集。
3. 训练线性回归模型。
4. 在测试集上评估模型性能，计算MSE、RMSE和R²。
5. 可视化预测值与真实值的关系。

**参考答案：**

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成模拟回归数据
X, y = make_regression(n_samples=200, n_features=1, noise=20, random_state=42)

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 训练线性回归模型
model = LinearRegression()
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 评估模型性能
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("线性回归模型评估结果:")
print(f"均方误差(MSE): {mse:.4f}")
print(f"均方根误差(RMSE): {rmse:.4f}")
print(f"决定系数(R²): {r2:.4f}")

# 可视化预测值与真实值的关系
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred, alpha=0.7)
plt.plot([min(y_test), max(y_test)], [min(y_test), max(y_test)], 'r--', linewidth=2)
plt.xlabel('真实值')
plt.ylabel('预测值')
plt.title('线性回归预测值 vs 真实值')
plt.grid(True)
plt.tight_layout()
plt.show()

# 可视化回归线
plt.figure(figsize=(10, 6))
plt.scatter(X_test, y_test, color='blue', alpha=0.7, label='测试数据')
plt.scatter(X_test, y_pred, color='red', alpha=0.7, label='预测值')
plt.plot(X_test, y_pred, color='red', linewidth=2, label='回归线')
plt.xlabel('特征值')
plt.ylabel('目标值')
plt.title('线性回归模型预测结果')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
```

## 三、进阶练习

### 3.1 模型评估与选择

**练习6：交叉验证**

1. 加载乳腺癌数据集。
2. 使用`cross_val_score`函数对随机森林分类器进行5折交叉验证。
3. 计算交叉验证的平均准确率和标准差。
4. 比较不同分类器的交叉验证结果。

**参考答案：**

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载乳腺癌数据集
data = load_breast_cancer()
X, y = data.data, data.target

# 定义分类器列表
classifiers = {
    '逻辑回归': LogisticRegression(random_state=42, max_iter=10000),
    '决策树': DecisionTreeClassifier(random_state=42),
    '随机森林': RandomForestClassifier(n_estimators=100, random_state=42),
    '支持向量机': SVC(random_state=42)
}

# 存储交叉验证结果
results = {}

# 对每个分类器进行5折交叉验证
for name, clf in classifiers.items():
    scores = cross_val_score(clf, X, y, cv=5, scoring='accuracy')
    results[name] = scores
    print(f"\n{name}交叉验证结果:")
    print(f"准确率: {scores}")
    print(f"平均准确率: {scores.mean():.4f} ± {scores.std():.4f}")

# 可视化交叉验证结果
plt.figure(figsize=(12, 8))

# 创建箱线图
plt.boxplot(results.values(), labels=results.keys())
plt.title('不同分类器的5折交叉验证结果')
plt.xlabel('分类器')
plt.ylabel('准确率')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()

# 创建条形图（显示平均准确率和标准差）
plt.figure(figsize=(12, 8))

means = [scores.mean() for scores in results.values()]
stderrs = [scores.std() for scores in results.values()]

plt.bar(results.keys(), means, yerr=stderrs, capsize=5)
plt.title('不同分类器的平均准确率（带标准差）')
plt.xlabel('分类器')
plt.ylabel('平均准确率')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()
```

**练习7：网格搜索调优**

1. 加载乳腺癌数据集。
2. 定义随机森林分类器的参数网格，包括`n_estimators`、`max_depth`和`min_samples_split`。
3. 使用`GridSearchCV`进行网格搜索，找到最佳参数组合。
4. 输出最佳参数和最佳交叉验证得分。
5. 使用最佳模型在测试集上进行预测和评估。

**参考答案：**

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载乳腺癌数据集
data = load_breast_cancer()
X, y = data.data, data.target

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 定义参数网格
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [None, 5, 10, 15],
    'min_samples_split': [2, 5, 10]
}

# 创建随机森林分类器
rf = RandomForestClassifier(random_state=42)

# 创建网格搜索对象
grid_search = GridSearchCV(estimator=rf, param_grid=param_grid,
                           cv=5, scoring='accuracy', n_jobs=-1, verbose=1)

# 执行网格搜索
grid_search.fit(X_train, y_train)

# 输出最佳参数和最佳交叉验证得分
print(f"\n最佳参数: {grid_search.best_params_}")
print(f"最佳交叉验证得分: {grid_search.best_score_:.4f}")

# 获取最佳模型
best_rf = grid_search.best_estimator_

# 在测试集上评估最佳模型
y_pred = best_rf.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"\n测试集准确率: {accuracy:.4f}")

# 打印详细分类报告
print("\n分类报告:")
print(classification_report(y_test, y_pred, target_names=['恶性', '良性']))

# 可视化特征重要性
feature_importance = best_rf.feature_importances_
feature_names = data.feature_names

# 排序特征重要性
indices = np.argsort(feature_importance)[::-1]

# 可视化前10个重要特征
plt.figure(figsize=(12, 8))
plt.title('特征重要性（前10个）')
plt.bar(range(10), feature_importance[indices][:10])
plt.xticks(range(10), feature_names[indices][:10], rotation=45)
plt.xlabel('特征')
plt.ylabel('重要性')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()
```

### 3.2 聚类算法

**练习8：K-means聚类**

1. 生成一组包含4个簇的模拟数据。
2. 使用K-means算法进行聚类，尝试不同的k值（2、3、4、5、6）。
3. 使用肘部法则确定最佳的k值。
4. 可视化聚类结果。

**参考答案：**

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成模拟数据
X, y_true = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=42)

# 可视化原始数据
plt.figure(figsize=(10, 6))
plt.scatter(X[:, 0], X[:, 1], c=y_true, s=50, cmap='viridis')
plt.title('原始数据（4个簇）')
plt.xlabel('特征1')
plt.ylabel('特征2')
plt.grid(True)
plt.tight_layout()
plt.show()

# 使用肘部法则确定最佳k值
inertias = []
silhouette_scores = []
k_values = range(2, 7)  # 尝试k=2到k=6

for k in k_values:
    # 训练K-means模型
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(X)
    
    # 计算惯性（inertia）
    inertias.append(kmeans.inertia_)
    
    # 计算轮廓系数（silhouette score）
    score = silhouette_score(X, kmeans.labels_)
    silhouette_scores.append(score)
    
    print(f"k={k}: inertia={kmeans.inertia_:.4f}, silhouette score={score:.4f}")

# 可视化肘部法则结果
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# 肘部法则图（inertia）
ax1.plot(k_values, inertias, 'o-')
ax1.set_title('肘部法则确定最佳k值')
ax1.set_xlabel('k值')
ax1.set_ylabel('Inertia')
ax1.grid(True)

# 轮廓系数图
ax2.plot(k_values, silhouette_scores, 'o-')
ax2.set_title('轮廓系数确定最佳k值')
ax2.set_xlabel('k值')
ax2.set_ylabel('Silhouette Score')
ax2.grid(True)

plt.tight_layout()
plt.show()

# 使用最佳k值（根据肘部法则和轮廓系数，这里应该是k=4）
best_k = 4
kmeans_best = KMeans(n_clusters=best_k, random_state=42)
y_kmeans = kmeans_best.fit_predict(X)

# 可视化聚类结果
plt.figure(figsize=(10, 6))
plt.scatter(X[:, 0], X[:, 1], c=y_kmeans, s=50, cmap='viridis')

# 绘制聚类中心
centers = kmeans_best.cluster_centers_
plt.scatter(centers[:, 0], centers[:, 1], c='red', s=200, alpha=0.7, marker='X')

plt.title(f'K-means聚类结果（k={best_k}）')
plt.xlabel('特征1')
plt.ylabel('特征2')
plt.grid(True)
plt.tight_layout()
plt.show()
```

## 四、Pipeline流水线练习

**练习9：构建完整的机器学习流水线**

1. 加载示例数据集（如乳腺癌数据集）。
2. 为数据集添加一些缺失值。
3. 创建一个包含以下步骤的Pipeline：
   - 使用`SimpleImputer`处理缺失值
   - 使用`StandardScaler`进行数据标准化
   - 使用`SelectFromModel`进行特征选择
   - 使用`RandomForestClassifier`作为分类器
4. 训练Pipeline模型。
5. 在测试集上评估模型性能。
6. 使用`GridSearchCV`对Pipeline进行参数调优。

**参考答案：**

```python
import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.feature_selection import SelectFromModel
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

# 设置随机种子
np.random.seed(42)

# 加载乳腺癌数据集
data = load_breast_cancer()
X, y = data.data, data.target

# 为数据集添加缺失值
X_with_nan = X.copy()
# 随机在10%的数据中设置缺失值
mask = np.random.rand(*X_with_nan.shape) < 0.1
X_with_nan[mask] = np.nan

# 划分训练集和测试集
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

# 打印分类报告
print("\n分类报告:")
print(classification_report(y_test, y_pred, target_names=['恶性', '良性']))

# 使用GridSearchCV优化Pipeline
param_grid = {
    'imputer__strategy': ['mean', 'median'],
    'feature_selector__threshold': ['median', 'mean'],
    'classifier__n_estimators': [50, 100, 200],
    'classifier__max_depth': [None, 5, 10]
}

print("\n开始网格搜索调优...")
grid_search = GridSearchCV(
    pipeline, param_grid, cv=5, scoring='accuracy', n_jobs=-1, verbose=1
)

grid_search.fit(X_train, y_train)

print(f"\n最佳参数: {grid_search.best_params_}")
print(f"最佳交叉验证得分: {grid_search.best_score_:.4f}")

# 在测试集上评估优化后的Pipeline
best_pipeline = grid_search.best_estimator_
y_pred_best = best_pipeline.predict(X_test)
accuracy_best = accuracy_score(y_test, y_pred_best)
print(f"优化后的Pipeline测试集准确率: {accuracy_best:.4f}")

# 打印优化后模型的分类报告
print("\n优化后的模型分类报告:")
print(classification_report(y_test, y_pred_best, target_names=['恶性', '良性']))
```

## 五、实战挑战

### 5.1 房价预测模型

**练习10：波士顿房价预测**

1. 加载波士顿房价数据集（或使用`sklearn.datasets.make_regression`生成类似数据）。
2. 探索数据集，了解特征含义和数据分布。
3. 数据预处理和特征工程：处理缺失值、特征缩放、特征选择等。
4. 训练和评估多种回归模型（线性回归、决策树回归、随机森林回归等）。
5. 使用网格搜索对最佳模型进行参数调优。
6. 分析特征重要性，找出影响房价的关键因素。
7. 可视化预测结果与真实值的关系。

**参考答案：**

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing  # 使用加州房价数据集代替波士顿房价数据集
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.pipeline import Pipeline

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载数据集
# 注意：波士顿房价数据集在较新版本的sklearn中已被移除，使用加州房价数据集代替
data = fetch_california_housing()
X, y = data.data, data.target
feature_names = data.feature_names

# 创建DataFrame便于数据探索
df = pd.DataFrame(X, columns=feature_names)
df['MedHouseVal'] = y  # 添加目标变量

# 1. 数据探索
print("数据基本信息:")
print(df.info())

print("\n数据统计摘要:")
print(df.describe())

print("\n特征名称:")
print(feature_names)
print("\n特征解释:")
print(data.DESCR)

# 可视化特征与目标变量的相关性
plt.figure(figsize=(12, 10))
corr = df.corr()
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', square=True)
plt.title('特征与目标变量的相关性热力图')
plt.tight_layout()
plt.show()

# 2. 数据预处理和特征工程

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. 训练和评估多种回归模型

# 定义回归器列表
regressors = {
    '线性回归': LinearRegression(),
    '决策树回归': DecisionTreeRegressor(random_state=42),
    '随机森林回归': RandomForestRegressor(n_estimators=100, random_state=42)
}

# 创建Pipeline
pipelines = {}
for name, reg in regressors.items():
    if name == '线性回归':
        # 线性回归对特征缩放敏感，添加StandardScaler
        pipelines[name] = Pipeline([
            ('scaler', StandardScaler()),
            ('regressor', reg)
        ])
    else:
        # 树模型对特征缩放不敏感，无需StandardScaler
        pipelines[name] = Pipeline([
            ('regressor', reg)
        ])

# 训练和评估每个模型
results = {}

for name, pipeline in pipelines.items():
    # 训练模型
    pipeline.fit(X_train, y_train)
    
    # 预测
    y_pred = pipeline.predict(X_test)
    
    # 评估模型
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)
    
    # 存储结果
    results[name] = {
        'MSE': mse,
        'RMSE': rmse,
        'R²': r2
    }
    
    print(f"\n{name}评估结果:")
    print(f"均方误差(MSE): {mse:.4f}")
    print(f"均方根误差(RMSE): {rmse:.4f}")
    print(f"决定系数(R²): {r2:.4f}")

# 4. 可视化不同模型的性能比较
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# MSE和RMSE比较
metrics_to_plot = ['MSE', 'RMSE']
for i, metric in enumerate(metrics_to_plot):
    values = [results[reg][metric] for reg in regressors.keys()]
    ax1.bar(regressors.keys(), values)
    ax1.set_title(f'{metric}比较')
    ax1.set_xlabel('回归器')
    ax1.set_ylabel(metric)
    ax1.tick_params(axis='x', rotation=45)
    ax1.grid(True, axis='y')

# R²比较
values = [results[reg]['R²'] for reg in regressors.keys()]
ax2.bar(regressors.keys(), values)
ax2.set_title('R²比较')
ax2.set_xlabel('回归器')
ax2.set_ylabel('R²')
ax2.tick_params(axis='x', rotation=45)
ax2.grid(True, axis='y')

plt.tight_layout()
plt.show()

# 5. 使用网格搜索对最佳模型（随机森林回归）进行参数调优
# 注意：为了节省时间，这里只调优部分参数
param_grid = {
    'regressor__n_estimators': [100, 200, 300],
    'regressor__max_depth': [None, 10, 20],
    'regressor__min_samples_split': [2, 5, 10]
}

grid_search = GridSearchCV(
    pipelines['随机森林回归'], param_grid, cv=5, scoring='neg_mean_squared_error', n_jobs=-1, verbose=1
)

grid_search.fit(X_train, y_train)

print(f"\n随机森林回归最佳参数: {grid_search.best_params_}")
print(f"最佳交叉验证负MSE得分: {grid_search.best_score_:.4f}")
print(f"最佳交叉验证RMSE: {np.sqrt(-grid_search.best_score_):.4f}")

# 在测试集上评估优化后的模型
best_rf = grid_search.best_estimator_
y_pred_best = best_rf.predict(X_test)
best_mse = mean_squared_error(y_test, y_pred_best)
best_rmse = np.sqrt(best_mse)
best_r2 = r2_score(y_test, y_pred_best)

print(f"\n优化后的随机森林回归测试集结果:")
print(f"均方误差(MSE): {best_mse:.4f}")
print(f"均方根误差(RMSE): {best_rmse:.4f}")
print(f"决定系数(R²): {best_r2:.4f}")

# 6. 分析特征重要性
# 获取随机森林回归器
rf_regressor = best_rf.named_steps['regressor']

# 获取特征重要性
feature_importance = rf_regressor.feature_importances_

# 排序特征重要性
indices = np.argsort(feature_importance)[::-1]

# 可视化特征重要性
plt.figure(figsize=(12, 8))
plt.title('特征重要性')
plt.bar(range(len(feature_importance)), feature_importance[indices])
plt.xticks(range(len(feature_importance)), [feature_names[i] for i in indices], rotation=45)
plt.xlabel('特征')
plt.ylabel('重要性')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()

# 输出最重要的5个特征
print("\n最重要的5个特征:")
for i in range(5):
    print(f"{i+1}. {feature_names[indices[i]]}: {feature_importance[indices[i]]:.4f}")

# 7. 可视化预测结果与真实值的关系
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred_best, alpha=0.7)
plt.plot([min(y_test), max(y_test)], [min(y_test), max(y_test)], 'r--', linewidth=2)
plt.xlabel('真实房价')
plt.ylabel('预测房价')
plt.title('预测房价 vs 真实房价')
plt.grid(True)
plt.tight_layout()
plt.show()
```

### 5.2 客户流失预测

**练习11：客户流失预测模型**

1. 生成一组模拟的客户流失数据，包含客户基本信息、消费行为和流失标签。
2. 进行数据探索和可视化分析，了解客户流失的模式。
3. 构建机器学习模型预测客户流失。
4. 评估模型性能，特别关注召回率和F1分数。
5. 分析特征重要性，找出影响客户流失的关键因素。
6. 提出降低客户流失率的建议。

**参考答案：**

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 设置随机种子
np.random.seed(42)

# 1. 生成模拟的客户流失数据
n_samples = 1000

# 生成客户基本信息
age = np.random.randint(18, 70, n_samples)
gender = np.random.choice(['Male', 'Female'], n_samples, p=[0.5, 0.5])
contract_type = np.random.choice(['Month-to-month', 'One year', 'Two year'], n_samples, p=[0.4, 0.3, 0.3])
senior_citizen = np.random.binomial(1, 0.15, n_samples)  # 15%的客户是老年人

# 生成消费行为数据
monthly_charges = np.random.normal(70, 20, n_samples)
monthly_charges = np.clip(monthly_charges, 20, 150)  # 限制在20到150之间
tenure = np.random.randint(1, 73, n_samples)  # 在网时长（月）
total_charges = tenure * monthly_charges + np.random.normal(0, 50, n_samples)

# 生成服务使用数据
internet_service = np.random.choice(['No', 'DSL', 'Fiber optic'], n_samples, p=[0.2, 0.4, 0.4])
phone_service = np.random.choice(['No', 'Yes'], n_samples, p=[0.1, 0.9])
streaming_tv = np.random.choice(['No', 'Yes'], n_samples, p=[0.6, 0.4])
streaming_movies = np.random.choice(['No', 'Yes'], n_samples, p=[0.6, 0.4])

# 生成流失标签
# 基础流失概率
base_churn_prob = 0.2

# 根据特征调整流失概率
churn_prob = base_churn_prob * np.ones(n_samples)

# 合同类型：月付客户流失概率更高
churn_prob[contract_type == 'Month-to-month'] *= 3
churn_prob[contract_type == 'Two year'] *= 0.3

# 在网时长：时间越长，流失概率越低
churn_prob *= np.exp(-0.05 * tenure)

# 月费用：费用越高，流失概率越高
churn_prob *= 1 + 0.01 * (monthly_charges - 70)

# 互联网服务：光纤客户流失概率更高
churn_prob[internet_service == 'Fiber optic'] *= 1.5

# 老年人流失概率更高
churn_prob[senior_citizen == 1] *= 1.8

# 确保概率在0到1之间
churn_prob = np.clip(churn_prob, 0.01, 0.99)

# 生成流失标签
churn = np.random.binomial(1, churn_prob, n_samples)

# 创建DataFrame
df = pd.DataFrame({
    'age': age,
    'gender': gender,
    'senior_citizen': senior_citizen,
    'contract_type': contract_type,
    'tenure': tenure,
    'monthly_charges': monthly_charges,
    'total_charges': total_charges,
    'internet_service': internet_service,
    'phone_service': phone_service,
    'streaming_tv': streaming_tv,
    'streaming_movies': streaming_movies,
    'churn': churn
})

# 2. 数据探索和可视化分析

print("数据基本信息:")
print(df.info())

print("\n数据统计摘要:")
print(df.describe())

print("\n流失率:")
print(df['churn'].value_counts(normalize=True))

# 可视化不同特征与流失的关系
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# 年龄分布与流失
sns.histplot(data=df, x='age', hue='churn', multiple='stack', bins=20, ax=axes[0, 0])
axes[0, 0].set_title('年龄分布与流失')
axes[0, 0].set_xlabel('年龄')
axes[0, 0].set_ylabel('客户数量')

# 合同类型与流失
sns.countplot(data=df, x='contract_type', hue='churn', ax=axes[0, 1])
axes[0, 1].set_title('合同类型与流失')
axes[0, 1].set_xlabel('合同类型')
axes[0, 1].set_ylabel('客户数量')

# 在网时长与流失
sns.histplot(data=df, x='tenure', hue='churn', multiple='stack', bins=20, ax=axes[1, 0])
axes[1, 0].set_title('在网时长与流失')
axes[1, 0].set_xlabel('在网时长（月）')
axes[1, 0].set_ylabel('客户数量')

# 月费用与流失
sns.histplot(data=df, x='monthly_charges', hue='churn', multiple='stack', bins=20, ax=axes[1, 1])
axes[1, 1].set_title('月费用与流失')
axes[1, 1].set_xlabel('月费用（元）')
axes[1, 1].set_ylabel('客户数量')

plt.tight_layout()
plt.show()

# 3. 构建机器学习模型预测客户流失

# 特征选择
categorical_features = ['gender', 'contract_type', 'internet_service', 'phone_service', 'streaming_tv', 'streaming_movies']
numerical_features = ['age', 'senior_citizen', 'tenure', 'monthly_charges', 'total_charges']

# 划分特征和标签
X = df[categorical_features + numerical_features]
y = df['churn']

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 创建预处理器
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numerical_features),
        ('cat', OneHotEncoder(drop='first'), categorical_features)
    ]
)

# 创建Pipeline
pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced'))
])

# 训练模型
pipeline.fit(X_train, y_train)

# 预测
y_pred = pipeline.predict(X_test)
y_pred_proba = pipeline.predict_proba(X_test)[:, 1]

# 4. 评估模型性能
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
            xticklabels=['未流失', '流失'], 
            yticklabels=['未流失', '流失'])
plt.title('客户流失预测混淆矩阵')
plt.xlabel('预测类别')
plt.ylabel('真实类别')
plt.tight_layout()
plt.show()

# 打印分类报告
print("\n分类报告:")
print(classification_report(y_test, y_pred, target_names=['未流失', '流失']))

# 5. 分析特征重要性

# 获取Pipeline中的分类器
classifier = pipeline.named_steps['classifier']

# 获取OneHotEncoder处理后的特征名
encoder = pipeline.named_steps['preprocessor'].named_transformers_['cat']
categorical_feature_names = encoder.get_feature_names_out(categorical_features)

# 组合所有特征名
all_feature_names = numerical_features + list(categorical_feature_names)

# 获取特征重要性
feature_importance = classifier.feature_importances_

# 排序特征重要性
indices = np.argsort(feature_importance)[::-1]

# 可视化特征重要性
plt.figure(figsize=(12, 8))
plt.title('特征重要性')
plt.bar(range(min(10, len(all_feature_names))), feature_importance[indices][:10])
plt.xticks(range(min(10, len(all_feature_names))), [all_feature_names[i] for i in indices][:10], rotation=45)
plt.xlabel('特征')
plt.ylabel('重要性')
plt.grid(True, axis='y')
plt.tight_layout()
plt.show()

# 输出最重要的10个特征
print("\n最重要的10个特征:")
for i in range(min(10, len(all_feature_names))):
    print(f"{i+1}. {all_feature_names[indices[i]]}: {feature_importance[indices[i]]:.4f}")

# 6. 提出降低客户流失率的建议
print("\n降低客户流失率的建议:")
print("1. 关注短期合同客户（月付客户），提供优惠激励他们转为长期合同。")
print("2. 提高客户留存时间，新客户是流失的高风险群体，可以制定专门的新客户留存计划。")
print("3. 监控高月费用客户，确保他们获得相应的价值，考虑推出更灵活的定价方案。")
print("4. 关注老年客户的需求，提供更便捷的服务和专属优惠。")
print("5. 对于使用光纤网络的客户，确保服务质量稳定，减少因服务问题导致的流失。")
print("6. 建立客户流失预警机制，对高风险客户进行提前干预。")
```

## 六、学习建议

1. **循序渐进**：先掌握基础算法和流程，再深入学习高级功能和调优技巧。

2. **注重实践**：通过实际项目和练习巩固所学知识，尝试解决不同类型的问题。

3. **阅读官方文档**：Scikit-learn的官方文档非常详细，包含丰富的示例和最佳实践。

4. **理解算法原理**：不仅要会用模型，还要理解模型的工作原理和适用场景。

5. **关注模型评估**：学会使用多种评估指标，特别是在处理不平衡数据时。

6. **学习Pipeline**：掌握Pipeline的使用可以大大简化代码，提高工作效率。

7. **探索真实数据集**：尝试使用Kaggle等平台上的真实数据集进行练习和竞赛。

8. **了解模型调优**：学习如何使用网格搜索、随机搜索等方法优化模型参数。

9. **关注特征工程**：好的特征工程往往比选择复杂模型更重要，要重视数据预处理和特征提取。

10. **持续学习**：机器学习领域发展迅速，要保持学习的热情，关注最新的算法和技术。

通过不断的学习和实践，你将能够熟练运用Scikit-learn进行数据分析和机器学习建模，解决实际业务问题。