# Scikit-learn模块进阶练习

你已经掌握了Scikit-learn的基础知识，现在是时候挑战一些进阶内容了！通过以下练习，你将深入学习高级特征工程、集成学习、超参数优化、模型解释性等实用技能。

## 🚀 基础练习

### 练习1：高级特征工程

**任务描述：** 使用多项式特征和交互特征提升模型性能

**数据准备：** 继续使用California Housing数据集

**步骤：**
1. 导入必要的库和数据集
2. 划分训练集和测试集
3. 创建多项式特征变换器，尝试不同的degree值（1, 2, 3）
4. 为每个degree值训练一个线性回归模型
5. 比较不同模型的MSE和R²评分

**思考问题：**
- 增加多项式特征后，模型性能有什么变化？
- 为什么degree=3时性能可能反而下降？
- 多项式特征有什么优缺点？

**参考答案：**
```python
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 加载数据集
dataset = fetch_california_housing()
X, y = dataset.data, dataset.target

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 尝试不同的degree值
for degree in [1, 2, 3]:
    # 创建多项式特征变换器
    poly = PolynomialFeatures(degree=degree, include_bias=False)
    
    # 转换特征
    X_train_poly = poly.fit_transform(X_train)
    X_test_poly = poly.transform(X_test)
    
    # 训练模型
    model = LinearRegression()
    model.fit(X_train_poly, y_train)
    
    # 预测并评估
    y_pred = model.predict(X_test_poly)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"Degree={degree}")
    print(f"特征数量: {X_train_poly.shape[1]}")
    print(f"MSE: {mse:.4f}")
    print(f"R²: {r2:.4f}")
    print("---")
```

### 练习2：特征选择

**任务描述：** 使用不同的特征选择方法减少特征维度

**数据准备：** 继续使用California Housing数据集

**步骤：**
1. 使用VarianceThreshold移除低方差特征
2. 使用SelectFromModel基于随机森林的特征重要性选择特征
3. 使用RFE进行递归特征消除
4. 比较使用不同特征选择方法后的模型性能

**思考问题：**
- 不同特征选择方法选择的特征有什么不同？
- 特征选择后，模型性能和训练时间有什么变化？
- 什么情况下应该优先使用哪种特征选择方法？

**参考答案：**
```python
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import VarianceThreshold, SelectFromModel, RFE
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import time

# 加载数据集
dataset = fetch_california_housing()
X, y = dataset.data, dataset.target
feature_names = dataset.feature_names

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 标准化特征
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 方法1：VarianceThreshold
print("\n方法1：VarianceThreshold")
selector_vt = VarianceThreshold(threshold=0.1)
X_train_vt = selector_vt.fit_transform(X_train_scaled)
X_test_vt = selector_vt.transform(X_test_scaled)

# 获取保留的特征名称
selected_features_vt = [feature_names[i] for i in np.where(selector_vt.get_support())[0]]
print(f"保留的特征: {selected_features_vt}")
print(f"特征数量: {X_train_vt.shape[1]}")

# 训练模型
start_time = time.time()
model_vt = LinearRegression()
model_vt.fit(X_train_vt, y_train)
train_time = time.time() - start_time

# 评估模型
y_pred_vt = model_vt.predict(X_test_vt)
mse_vt = mean_squared_error(y_test, y_pred_vt)
r2_vt = r2_score(y_test, y_pred_vt)

print(f"训练时间: {train_time:.4f}秒")
print(f"MSE: {mse_vt:.4f}")
print(f"R²: {r2_vt:.4f}")

# 方法2：SelectFromModel
print("\n方法2：SelectFromModel")
rf = RandomForestRegressor(n_estimators=100, random_state=42)
selector_sfm = SelectFromModel(rf, threshold='median')
X_train_sfm = selector_sfm.fit_transform(X_train_scaled, y_train)
X_test_sfm = selector_sfm.transform(X_test_scaled)

# 获取保留的特征名称
selected_features_sfm = [feature_names[i] for i in np.where(selector_sfm.get_support())[0]]
print(f"保留的特征: {selected_features_sfm}")
print(f"特征数量: {X_train_sfm.shape[1]}")

# 训练模型
start_time = time.time()
model_sfm = LinearRegression()
model_sfm.fit(X_train_sfm, y_train)
train_time = time.time() - start_time

# 评估模型
y_pred_sfm = model_sfm.predict(X_test_sfm)
mse_sfm = mean_squared_error(y_test, y_pred_sfm)
r2_sfm = r2_score(y_test, y_pred_sfm)

print(f"训练时间: {train_time:.4f}秒")
print(f"MSE: {mse_sfm:.4f}")
print(f"R²: {r2_sfm:.4f}")

# 方法3：RFE
print("\n方法3：RFE")
estimator = LinearRegression()
selector_rfe = RFE(estimator, n_features_to_select=5, step=1)
X_train_rfe = selector_rfe.fit_transform(X_train_scaled, y_train)
X_test_rfe = selector_rfe.transform(X_test_scaled)

# 获取保留的特征名称
selected_features_rfe = [feature_names[i] for i in np.where(selector_rfe.support_)[0]]
print(f"保留的特征: {selected_features_rfe}")
print(f"特征数量: {X_train_rfe.shape[1]}")

# 训练模型
start_time = time.time()
model_rfe = LinearRegression()
model_rfe.fit(X_train_rfe, y_train)
train_time = time.time() - start_time

# 评估模型
y_pred_rfe = model_rfe.predict(X_test_rfe)
mse_rfe = mean_squared_error(y_test, y_pred_rfe)
r2_rfe = r2_score(y_test, y_pred_rfe)

print(f"训练时间: {train_time:.4f}秒")
print(f"MSE: {mse_rfe:.4f}")
print(f"R²: {r2_rfe:.4f}")
```

## 🔬 进阶练习

### 练习3：集成学习进阶

**任务描述：** 实现并比较不同的集成学习方法

**数据准备：** 继续使用California Housing数据集

**步骤：**
1. 实现随机森林回归模型
2. 实现梯度提升回归模型
3. 手动实现一个简单的堆叠集成模型
4. 比较这些模型的性能

**思考问题：**
- 不同集成学习方法的优缺点是什么？
- 堆叠集成是否总是比单一模型表现更好？为什么？
- 在什么情况下你会选择使用集成学习？

**参考答案：**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载数据集
dataset = fetch_california_housing()
X, y = dataset.data, dataset.target

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 1. 随机森林回归器
rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)
mse_rf = mean_squared_error(y_test, y_pred_rf)
r2_rf = r2_score(y_test, y_pred_rf)

print("随机森林回归器:")
print(f"MSE: {mse_rf:.4f}")
print(f"R²: {r2_rf:.4f}")
print("---")

# 2. 梯度提升回归器
gb = GradientBoostingRegressor(n_estimators=100, learning_rate=0.1, max_depth=3, random_state=42)
gb.fit(X_train, y_train)
y_pred_gb = gb.predict(X_test)
mse_gb = mean_squared_error(y_test, y_pred_gb)
r2_gb = r2_score(y_test, y_pred_gb)

print("梯度提升回归器:")
print(f"MSE: {mse_gb:.4f}")
print(f"R²: {r2_gb:.4f}")
print("---")

# 3. 简单的堆叠集成
print("简单的堆叠集成:")

# 创建基础模型
model1 = RandomForestRegressor(n_estimators=100, random_state=42)
model2 = GradientBoostingRegressor(n_estimators=100, random_state=42)
model3 = LinearRegression()

# 训练基础模型
model1.fit(X_train, y_train)
model2.fit(X_train, y_train)
model3.fit(X_train, y_train)

# 生成元特征
meta_features = np.column_stack((
    model1.predict(X_test),
    model2.predict(X_test),
    model3.predict(X_test)
))

# 使用简单平均作为元模型
# 在实际应用中，你可以使用交叉验证来生成元特征并训练一个更复杂的元模型
y_pred_stack = np.mean(meta_features, axis=1)

mse_stack = mean_squared_error(y_test, y_pred_stack)
r2_stack = r2_score(y_test, y_pred_stack)

print(f"MSE: {mse_stack:.4f}")
print(f"R²: {r2_stack:.4f}")
print("---")

# 比较结果
results = {
    '随机森林': {'MSE': mse_rf, 'R²': r2_rf},
    '梯度提升': {'MSE': mse_gb, 'R²': r2_gb},
    '线性回归': {'MSE': mean_squared_error(y_test, model3.predict(X_test)), 'R²': r2_score(y_test, model3.predict(X_test))},
    '堆叠集成': {'MSE': mse_stack, 'R²': r2_stack}
}

# 可视化比较结果
models = list(results.keys())
mse_values = [results[model]['MSE'] for model in models]
r2_values = [results[model]['R²'] for model in models]

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

axes[0].bar(models, mse_values)
axes[0].set_title('不同模型的MSE比较')
axes[0].set_ylabel('MSE值')
axes[0].tick_params(axis='x', rotation=45)

axes[1].bar(models, r2_values)
axes[1].set_title('不同模型的R²比较')
axes[1].set_ylabel('R²值')
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()
```

### 练习4：超参数优化

**任务描述：** 使用网格搜索和随机搜索优化随机森林模型的超参数

**数据准备：** 继续使用California Housing数据集

**步骤：**
1. 创建一个Pipeline，包含标准化和随机森林回归器
2. 定义参数网格
3. 执行网格搜索和随机搜索
4. 比较两种搜索方法的结果和效率

**思考问题：**
- 网格搜索和随机搜索有什么区别？
- 在什么情况下应该选择随机搜索而不是网格搜索？
- 如何确定超参数的搜索范围？

**参考答案：**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split, GridSearchCV, RandomizedSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, r2_score
import time

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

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
    'regressor__n_estimators': [50, 100, 150],
    'regressor__max_depth': [None, 10, 20],
    'regressor__min_samples_split': [2, 5, 10]
}

# 记录开始时间
start_time = time.time()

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

# 计算耗时
grid_time = time.time() - start_time

# 打印最佳参数和最佳得分
print(f"耗时: {grid_time:.2f}秒")
print(f"最佳参数: {grid_search.best_params_}")
print(f"最佳交叉验证得分: {-grid_search.best_score_:.4f}")

# 使用最佳模型进行预测
best_model_grid = grid_search.best_estimator_
y_pred_grid = best_model_grid.predict(X_test)
mse_grid = mean_squared_error(y_test, y_pred_grid)
r2_grid = r2_score(y_test, y_pred_grid)

print(f"测试集MSE: {mse_grid:.4f}")
print(f"测试集R²: {r2_grid:.4f}")
print("---")

# 2. 随机搜索
print("\n2. 随机搜索:")

# 定义参数分布
param_dist = {
    'regressor__n_estimators': np.arange(50, 201, 50),
    'regressor__max_depth': [None, 10, 20, 30],
    'regressor__min_samples_split': np.arange(2, 11, 2),
    'regressor__min_samples_leaf': np.arange(1, 6),
    'regressor__max_features': ['auto', 'sqrt', 'log2']
}

# 记录开始时间
start_time = time.time()

# 创建随机搜索对象
random_search = RandomizedSearchCV(
    estimator=pipeline,
    param_distributions=param_dist,
    n_iter=15,
    cv=3,
    scoring='neg_mean_squared_error',
    n_jobs=-1,
    random_state=42,
    verbose=1
)

# 执行随机搜索
random_search.fit(X_train, y_train)

# 计算耗时
random_time = time.time() - start_time

# 打印最佳参数和最佳得分
print(f"耗时: {random_time:.2f}秒")
print(f"最佳参数: {random_search.best_params_}")
print(f"最佳交叉验证得分: {-random_search.best_score_:.4f}")

# 使用最佳模型进行预测
best_model_random = random_search.best_estimator_
y_pred_random = best_model_random.predict(X_test)
mse_random = mean_squared_error(y_test, y_pred_random)
r2_random = r2_score(y_test, y_pred_random)

print(f"测试集MSE: {mse_random:.4f}")
print(f"测试集R²: {r2_random:.4f}")
print("---")

# 比较结果
results = {
    '普通随机森林': {
        'MSE': mean_squared_error(y_test, RandomForestRegressor(random_state=42).fit(X_train, y_train).predict(X_test)),
        '耗时': 0  # 未计时
    },
    '网格搜索优化': {'MSE': mse_grid, '耗时': grid_time},
    '随机搜索优化': {'MSE': mse_random, '耗时': random_time}
}

# 可视化比较结果
models = list(results.keys())
mse_values = [results[model]['MSE'] for model in models]
time_values = [results[model]['耗时'] for model in models]

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

axes[0].bar(models, mse_values)
axes[0].set_title('不同优化方法的MSE比较')
axes[0].set_ylabel('MSE值')
axes[0].tick_params(axis='x', rotation=45)

axes[1].bar(models, time_values)
axes[1].set_title('不同优化方法的耗时比较')
axes[1].set_ylabel('耗时(秒)')
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()
```

## 🎯 实战挑战

### 挑战1：模型解释性分析

**任务描述：** 分析并解释随机森林模型的预测结果

**数据准备：** 使用California Housing数据集

**步骤：**
1. 训练一个随机森林回归模型
2. 计算并可视化特征重要性
3. 实现一个简单的部分依赖图生成函数
4. 选择一个样本，分析其特征对预测结果的贡献

**思考问题：**
- 如何判断一个特征对模型预测的影响是正向还是负向？
- 部分依赖图如何帮助我们理解特征与目标变量之间的关系？
- 为什么模型解释性在实际应用中很重要？

**参考答案：**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 加载数据集
dataset = fetch_california_housing()
X, y = dataset.data, dataset.target
feature_names = dataset.feature_names

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 训练模型
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 评估模型
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"模型性能 - MSE: {mse:.4f}, R²: {r2:.4f}")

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
# 计算每个特征对预测的贡献（基于特征重要性和特征值与均值的差异）
contributions = feature_importance * (sample[0] - np.mean(X_train, axis=0))
base_value = np.mean(y_train)  # 基准值

# 创建贡献DataFrame
contrib_df = pd.DataFrame({
    '特征': [feature_names[i] for i in range(len(feature_names))],
    '特征值': sample[0],
    '平均值': np.mean(X_train, axis=0),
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
```

### 挑战2：处理不平衡数据

**任务描述：** 应用不同的方法处理不平衡数据集

**数据准备：** 使用自定义的不平衡数据集或从sklearn加载合适的数据集

**步骤：**
1. 创建一个不平衡数据集（如果使用自定义数据集）
2. 尝试不处理不平衡，直接训练模型
3. 使用类别权重处理不平衡
4. 调整决策阈值来优化模型性能
5. 比较不同方法的性能差异

**思考问题：**
- 处理不平衡数据的常用方法有哪些？
- 如何选择合适的评估指标来衡量不平衡数据的模型性能？
- 调整决策阈值的原理是什么？

**参考答案：**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, precision_score, recall_score, f1_score
import seaborn as sns

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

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
```

## 📚 学习建议

1. **实践重于理论**：Scikit-learn的进阶功能需要通过实际项目来掌握。尝试将这些技术应用到自己感兴趣的数据集中。

2. **深入理解原理**：不仅要知道如何使用这些技术，还要理解它们背后的原理。例如，了解随机森林的bagging原理、梯度提升的boosting原理等。

3. **关注最新进展**：机器学习领域发展迅速，定期查看Scikit-learn的官方文档和更新日志，了解新功能和改进。

4. **学习相关库**：Scikit-learn与许多其他Python库配合使用效果更佳，如XGBoost、LightGBM、CatBoost等高级集成学习库，以及SHAP、LIME等模型解释性工具。

5. **参与社区活动**：加入Scikit-learn的社区，参与讨论，解决问题，分享经验。这是提升技能的好方法。

6. **阅读源码**：对于特别感兴趣的功能，可以查看Scikit-learn的源码，了解其实现细节，这有助于更深入地理解这些技术。

希望这些练习能帮助你掌握Scikit-learn的进阶功能！如果你有任何问题，请随时提问。继续努力，你会越来越熟练地运用这些强大的机器学习工具！🚀