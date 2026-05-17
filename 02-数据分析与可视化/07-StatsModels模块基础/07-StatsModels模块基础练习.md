# StatsModels模块基础练习

> 通过实践练习，巩固StatsModels的核心概念和操作技巧，提升统计分析和建模能力。

## 一、学习目标

通过完成以下练习，你将能够：

1. 熟练掌握StatsModels的基本使用方法
2. 能够独立构建和评估线性回归模型
3. 掌握常用的统计检验方法及其应用场景
4. 理解并应用时间序列分析模型
5. 了解广义线性模型的基本概念和应用
6. 能够结合实际数据集进行统计分析和建模

## 二、基础练习

### 2.1 线性回归模型

**练习1：简单线性回归模型构建**

1. 生成一组模拟数据，其中自变量`X`服从均匀分布`U(0, 1)`，因变量`y`与`X`的关系为`y = 3X + 2 + ε`，其中`ε`是服从正态分布`N(0, 0.2)`的随机误差。

2. 使用StatsModels构建简单线性回归模型，估计回归系数。

3. 输出回归结果摘要，包括系数估计值、标准误、t统计量和p值。

4. 计算决定系数（R²），评估模型拟合效果。

5. 可视化实际数据点和回归直线。

**参考答案：**

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成模拟数据
np.random.seed(42)
X = np.random.rand(100)  # 自变量X，服从U(0, 1)
epsilon = np.random.normal(0, 0.2, 100)  # 随机误差，服从N(0, 0.2)
y = 3 * X + 2 + epsilon  # 因变量y

# 添加常数项
X_with_constant = sm.add_constant(X)

# 构建简单线性回归模型
model = sm.OLS(y, X_with_constant)
results = model.fit()

# 输出回归结果摘要
print(results.summary())

# 提取R²值
r_squared = results.rsquared
print(f"决定系数（R²）: {r_squared:.4f}")

# 可视化实际数据点和回归直线
plt.figure(figsize=(10, 6))
plt.scatter(X, y, label='实际数据')
plt.plot(X, results.predict(X_with_constant), color='red', linewidth=2, label='回归直线')
plt.xlabel('自变量X')
plt.ylabel('因变量y')
plt.title('简单线性回归模型')
plt.legend()
plt.grid(True)
plt.show()
```

**练习2：多元线性回归模型构建**

1. 生成一组包含3个自变量的模拟数据，其中：
   - `X1`服从正态分布`N(0, 1)`
   - `X2`服从均匀分布`U(-1, 1)`
   - `X3`服从指数分布`Exp(1)`
   - 因变量`y`与自变量的关系为`y = 1 + 2X1 - X2 + 0.5X3 + ε`，其中`ε`是服从正态分布`N(0, 0.3)`的随机误差

2. 使用StatsModels构建多元线性回归模型，估计回归系数。

3. 分析每个自变量的显著性（使用p值）。

4. 计算模型的F统计量和相应的p值，评估模型的整体显著性。

5. 对模型进行残差分析，检查残差是否符合正态分布。

**参考答案：**

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成模拟数据
np.random.seed(42)
n = 100
X1 = np.random.normal(0, 1, n)
X2 = np.random.uniform(-1, 1, n)
X3 = np.random.exponential(1, n)
epsilon = np.random.normal(0, 0.3, n)
y = 1 + 2 * X1 - X2 + 0.5 * X3 + epsilon

# 创建DataFrame
X = np.column_stack((X1, X2, X3))
X_with_constant = sm.add_constant(X)

# 构建多元线性回归模型
model = sm.OLS(y, X_with_constant)
results = model.fit()

# 输出回归结果摘要
print(results.summary())

# 分析每个自变量的显著性
print("\n自变量显著性分析:")
for i, (param, pvalue) in enumerate(zip(results.params[1:], results.pvalues[1:])):
    significance = "显著" if pvalue < 0.05 else "不显著"
    print(f"X{i+1}: 系数 = {param:.4f}, p值 = {pvalue:.4f}, {significance}")

# 分析模型的整体显著性
f_statistic = results.fvalue
f_pvalue = results.f_pvalue
print(f"\n模型整体显著性: F统计量 = {f_statistic:.4f}, p值 = {f_pvalue:.4f}")

# 残差分析
residuals = results.resid

# 检查残差是否符合正态分布
plt.figure(figsize=(12, 6))

# 残差分布直方图
plt.subplot(1, 2, 1)
sns.histplot(residuals, kde=True)
plt.xlabel('残差')
plt.ylabel('频率')
plt.title('残差分布直方图')

# Q-Q图，用于检验正态性
plt.subplot(1, 2, 2)
sm.qqplot(residuals, line='45')
plt.title('残差的Q-Q图')

plt.tight_layout()
plt.show()
```

### 2.2 统计检验

**练习3：t检验**

1. 生成两组独立样本数据：
   - 样本1：服从正态分布`N(10, 2)`，样本量为50
   - 样本2：服从正态分布`N(12, 2)`，样本量为50

2. 对样本1进行单样本t检验，检验其均值是否等于10。

3. 对样本1和样本2进行独立样本t检验，检验它们的均值是否有显著差异。

4. 解释检验结果，包括t统计量、p值和结论。

**参考答案：**

```python
import numpy as np
import statsmodels.api as sm
from statsmodels.stats import weightstats as stests

# 设置随机种子
np.random.seed(42)

# 生成两组独立样本数据
sample1 = np.random.normal(10, 2, 50)
sample2 = np.random.normal(12, 2, 50)

# 单样本t检验：检验样本1的均值是否等于10
t_stat_single, p_value_single, df_single = stests.ttest_ind(sample1, [10])

print("单样本t检验结果:")
print(f"t统计量: {t_stat_single:.4f}")
print(f"p值: {p_value_single:.4f}")
print(f"自由度: {df_single}")

# 解释单样本t检验结果
alpha = 0.05
if p_value_single < alpha:
    print(f"在显著性水平{alpha}下，拒绝原假设，认为样本1的均值不等于10。")
else:
    print(f"在显著性水平{alpha}下，不拒绝原假设，认为样本1的均值等于10。")

print("\n" + "-"*50 + "\n")

# 独立样本t检验：检验样本1和样本2的均值是否有显著差异
t_stat_ind, p_value_ind, df_ind = stests.ttest_ind(sample1, sample2, usevar='pooled')

print("独立样本t检验结果:")
print(f"t统计量: {t_stat_ind:.4f}")
print(f"p值: {p_value_ind:.4f}")
print(f"自由度: {df_ind}")

# 解释独立样本t检验结果
alpha = 0.05
if p_value_ind < alpha:
    print(f"在显著性水平{alpha}下，拒绝原假设，认为样本1和样本2的均值有显著差异。")
else:
    print(f"在显著性水平{alpha}下，不拒绝原假设，认为样本1和样本2的均值没有显著差异。")
```

**练习4：卡方检验**

1. 创建一个列联表，模拟1000名学生的性别（男/女）和专业（文科/理科/工科）分布情况。

2. 对列联表进行卡方检验，检验性别和专业选择是否独立。

3. 解释检验结果，包括卡方统计量、p值、自由度和结论。

**参考答案：**

```python
import numpy as np
from statsmodels.stats import chi2_contingency

# 创建列联表：性别（行）× 专业（列）
# 数据表示 (性别, 专业): (男, 文科), (男, 理科), (男, 工科), (女, 文科), (女, 理科), (女, 工科)
contingency_table = np.array([
    [120, 200, 180],  # 男性
    [180, 150, 170]   # 女性
])

print("列联表:")
print(contingency_table)

# 执行卡方检验
chi2, p_value, dof, expected = chi2_contingency(contingency_table)

print("\n卡方检验结果:")
print(f"卡方统计量: {chi2:.4f}")
print(f"p值: {p_value:.4f}")
print(f"自由度: {dof}")
print("期望频数:")
print(expected)

# 解释卡方检验结果
alpha = 0.05
if p_value < alpha:
    print(f"\n在显著性水平{alpha}下，拒绝原假设，认为性别和专业选择之间不独立，存在显著关联。")
else:
    print(f"\n在显著性水平{alpha}下，不拒绝原假设，认为性别和专业选择之间独立，不存在显著关联。")
```

## 三、进阶练习

### 3.1 时间序列分析

**练习5：时间序列的基本分析**

1. 生成一个包含趋势和季节性的时间序列数据：
   - 时间范围：2020年1月1日至2022年12月31日
   - 趋势：线性增长趋势
   - 季节性：年度季节性（12个月周期）
   - 随机误差：服从正态分布的随机波动

2. 可视化时间序列数据。

3. 对时间序列进行分解，提取趋势、季节性和残差。

4. 分析分解后的各部分特征。

**参考答案：**

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成时间序列数据
np.random.seed(42)
start_date = '2020-01-01'
end_date = '2022-12-31'
dates = pd.date_range(start=start_date, end=end_date, freq='M')
n = len(dates)

# 生成趋势、季节性和随机误差
trend = np.linspace(0, 20, n)  # 线性增长趋势
seasonality = 10 * np.sin(np.linspace(0, 6 * np.pi, n))  # 年度季节性（12个月周期）
noise = np.random.normal(0, 2, n)  # 随机误差

# 组合时间序列
value = 50 + trend + seasonality + noise  # 50是基础值

# 创建DataFrame
df = pd.DataFrame({'value': value}, index=dates)

# 可视化时间序列数据
plt.figure(figsize=(12, 6))
plt.plot(df.index, df['value'])
plt.title('带趋势和季节性的时间序列')
plt.xlabel('日期')
plt.ylabel('值')
plt.grid(True)
plt.tight_layout()
plt.show()

# 对时间序列进行分解
decomposition = sm.tsa.seasonal_decompose(df['value'], period=12)  # 12个月周期

# 可视化分解结果
fig = decomposition.plot()
fig.set_size_inches(12, 8)
plt.tight_layout()
plt.show()

# 分析分解后的各部分特征
trend_component = decomposition.trend
seasonal_component = decomposition.seasonal
residual_component = decomposition.resid

print("趋势成分的统计描述:")
print(trend_component.describe())

print("\n季节性成分的统计描述:")
print(seasonal_component.describe())

print("\n残差成分的统计描述:")
print(residual_component.describe())
```

**练习6：ARIMA模型拟合与预测**

1. 生成一个自回归过程（AR(1)）的时间序列数据：
   - 时间范围：2020年1月1日至2022年12月31日
   - AR(1)过程：`y_t = 0.7 * y_{t-1} + ε_t`，其中`ε_t`是服从正态分布`N(0, 1)`的白噪声

2. 计算时间序列的自相关函数（ACF）和偏自相关函数（PACF），确定ARIMA模型的阶数。

3. 拟合ARIMA模型，并输出模型结果摘要。

4. 使用拟合好的模型预测未来6个月的时间序列值。

5. 可视化历史数据和预测结果。

**参考答案：**

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 生成AR(1)时间序列数据
np.random.seed(42)
start_date = '2020-01-01'
end_date = '2022-12-31'
dates = pd.date_range(start=start_date, end=end_date, freq='M')
n = len(dates)

# 初始化时间序列
y = np.zeros(n)
y[0] = np.random.normal(0, 1)  # 初始值

# 生成AR(1)过程：y_t = 0.7 * y_{t-1} + ε_t
alpha = 0.7  # AR(1)系数
for i in range(1, n):
    epsilon = np.random.normal(0, 1)
    y[i] = alpha * y[i-1] + epsilon

# 创建DataFrame
df = pd.DataFrame({'value': y}, index=dates)

# 可视化时间序列数据
plt.figure(figsize=(12, 6))
plt.plot(df.index, df['value'])
plt.title('AR(1)时间序列')
plt.xlabel('日期')
plt.ylabel('值')
plt.grid(True)
plt.tight_layout()
plt.show()

# 计算ACF和PACF，确定ARIMA模型阶数
fig, axes = plt.subplots(2, 1, figsize=(12, 8))
plot_acf(df['value'], ax=axes[0], lags=20)
plot_pacf(df['value'], ax=axes[1], lags=20)
plt.tight_layout()
plt.show()

# 拟合ARIMA模型（根据ACF和PACF图，我们选择ARIMA(1,0,0)模型）
model = ARIMA(df['value'], order=(1, 0, 0))
results = model.fit()

# 输出模型结果摘要
print(results.summary())

# 使用模型预测未来6个月
forecast_steps = 6
forecast = results.forecast(steps=forecast_steps)

# 创建预测值的索引
forecast_index = pd.date_range(start=df.index[-1] + pd.Timedelta(days=1), periods=forecast_steps, freq='M')

# 可视化历史数据和预测结果
plt.figure(figsize=(12, 6))
plt.plot(df.index, df['value'], label='历史数据')
plt.plot(forecast_index, forecast, 'r--', label='预测值')
plt.title('ARIMA模型预测')
plt.xlabel('日期')
plt.ylabel('值')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
```

### 3.2 广义线性模型

**练习7：逻辑回归模型**

1. 生成一组二分类因变量的模拟数据，其中：
   - 自变量`X1`和`X2`分别服从正态分布
   - 因变量`y`是二分类变量（0或1），与自变量的关系由逻辑函数决定

2. 使用StatsModels的公式接口构建逻辑回归模型。

3. 输出模型结果摘要，包括系数估计值、标准误、z统计量和p值。

4. 计算模型的准确率，评估模型性能。

5. 解释模型系数的意义（包括优势比）。

**参考答案：**

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from sklearn.metrics import accuracy_score

# 设置随机种子
np.random.seed(42)

# 生成模拟数据
n = 200
X1 = np.random.normal(0, 1, n)
X2 = np.random.normal(0, 1, n)

# 生成线性预测器
eta = -1 + 2 * X1 - 1.5 * X2

# 使用逻辑函数转换为概率
prob = 1 / (1 + np.exp(-eta))

# 生成二分类因变量
y = np.random.binomial(1, prob, n)

# 创建DataFrame
df = pd.DataFrame({'y': y, 'X1': X1, 'X2': X2})

# 使用公式接口构建逻辑回归模型
model = smf.glm('y ~ X1 + X2', data=df, family=sm.families.Binomial())
results = model.fit()

# 输出模型结果摘要
print(results.summary())

# 计算模型的预测概率和预测类别
y_pred_prob = results.predict(df)
y_pred = (y_pred_prob > 0.5).astype(int)

# 计算模型准确率
accuracy = accuracy_score(y, y_pred)
print(f"\n模型准确率: {accuracy:.4f}")

# 解释模型系数的意义
print("\n模型系数解释:")
for var, coef in results.params.items():
    print(f"{var}: 系数 = {coef:.4f}")

# 计算优势比
odds_ratios = np.exp(results.params)
print("\n优势比:")
for var, odds_ratio in odds_ratios.items():
    print(f"{var}: 优势比 = {odds_ratio:.4f}")
    if var != 'Intercept':
        if odds_ratio > 1:
            print(f"  解释: {var}每增加1单位，事件发生的优势增加{odds_ratio:.2f}倍")
        else:
            print(f"  解释: {var}每增加1单位，事件发生的优势减少到原来的{odds_ratio:.2f}倍")
```

## 四、实战挑战

### 4.1 电商销售数据分析

**练习8：销售预测模型构建**

1. 生成一组模拟的电商销售数据，包含以下字段：
   - `date`：日期（2023年1月1日至2023年12月31日）
   - `sales`：每日销售额
   - `visitors`：每日访客数
   - `promotion`：是否有促销活动（0或1）
   - `temperature`：当地每日平均气温

2. 使用StatsModels构建一个多元线性回归模型，预测每日销售额。

3. 分析各个自变量对销售额的影响（包括方向和显著性）。

4. 评估模型的拟合效果，计算R²和RMSE等指标。

5. 提出提高销售额的建议，基于模型的系数分析。

**参考答案：**

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 设置随机种子
np.random.seed(42)

# 生成模拟数据
dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
n = len(dates)

# 生成自变量
visitors = np.random.normal(1000, 200, n).astype(int)  # 每日访客数
promotion = np.random.binomial(1, 0.3, n)  # 是否有促销活动（30%的概率有促销）
temperature = np.random.normal(20, 10, n)  # 当地每日平均气温

# 生成季节性因素（考虑周末和节假日效应）
weekend_effect = np.zeros(n)
for i, date in enumerate(dates):
    if date.weekday() >= 5:  # 周末（周六和周日）
        weekend_effect[i] = 150

# 生成销售额
sales_base = 500  # 基础销售额
sales = sales_base + \
        0.8 * visitors + \
        300 * promotion + \
        -5 * np.abs(temperature - 25) + \
        weekend_effect + \
        np.random.normal(0, 100, n)  # 随机误差

# 确保销售额为正数
sales = np.maximum(100, sales)

# 创建DataFrame
df = pd.DataFrame({
    'date': dates,
    'sales': sales,
    'visitors': visitors,
    'promotion': promotion,
    'temperature': temperature
})

# 添加月份和星期几等时间特征
df['month'] = df['date'].dt.month
df['day_of_week'] = df['date'].dt.dayofweek

# 分割训练集和测试集
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42, shuffle=False)

# 使用公式接口构建多元线性回归模型
formula = 'sales ~ visitors + promotion + temperature + month + day_of_week'
model = smf.ols(formula=formula, data=train_df)
results = model.fit()

# 输出模型结果摘要
print(results.summary())

# 在测试集上进行预测
y_pred = results.predict(test_df)
y_true = test_df['sales']

# 计算评估指标
test_r2 = results.rsquared
# 注意：这里的R²是训练集上的，测试集的R²需要单独计算
from sklearn.metrics import r2_score
test_r2 = r2_score(y_true, y_pred)
test_rmse = np.sqrt(mean_squared_error(y_true, y_pred))

print(f"\n测试集评估指标:")
print(f"R²: {test_r2:.4f}")
print(f"RMSE: {test_rmse:.4f}")

# 分析各个自变量对销售额的影响
print("\n自变量对销售额的影响分析:")
for var, coef in results.params.items():
    if var != 'Intercept':
        significance = "显著" if results.pvalues[var] < 0.05 else "不显著"
        direction = "正" if coef > 0 else "负"
        print(f"{var}: 系数 = {coef:.4f}, {direction}影响, {significance}")

# 可视化预测结果vs实际值
plt.figure(figsize=(12, 6))
plt.plot(test_df['date'], y_true, label='实际销售额')
plt.plot(test_df['date'], y_pred, 'r--', label='预测销售额')
plt.title('销售额预测结果')
plt.xlabel('日期')
plt.ylabel('销售额')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# 提出提高销售额的建议
print("\n基于模型的业务建议:")
print("1. 增加访客数量是提高销售额的最有效方法，每增加100名访客，预计销售额将增加约80元。")
print("2. 促销活动对销售额有显著的正向影响，有促销活动的日子比没有促销活动的日子销售额平均高约300元。")
print("3. 气温对销售额有显著的负向影响，尤其是当气温偏离25度时。可以考虑在极端天气时调整库存和营销策略。")
print("4. 月份和星期几对销售额也有影响，建议根据时间特征制定差异化的营销计划。")
```

### 4.2 用户行为分析

**练习9：用户留存分析**

1. 生成一组模拟的用户留存数据，包含以下字段：
   - `user_id`：用户ID
   - `signup_date`：注册日期
   - `age`：用户年龄
   - `gender`：用户性别
   - `channel`：注册渠道
   - `is_retained`：是否在注册后30天内留存（0或1）

2. 使用逻辑回归模型分析影响用户留存的因素。

3. 计算并解释各个因素的优势比。

4. 评估模型性能，计算准确率、精确率、召回率和F1分数。

5. 基于分析结果，提出提高用户留存率的建议。

**参考答案：**

```python
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split

# 设置随机种子
np.random.seed(42)

# 生成模拟数据
n = 1000

# 生成用户ID
user_id = np.arange(1, n+1)

# 生成注册日期（过去3个月内的随机日期）
start_date = pd.Timestamp('2023-01-01')
end_date = pd.Timestamp('2023-03-31')
signup_dates = [start_date + pd.Timedelta(days=np.random.randint(0, (end_date - start_date).days)) for _ in range(n)]

# 生成用户特征
age = np.random.randint(18, 65, n)
gender = np.random.choice(['male', 'female'], n, p=[0.5, 0.5])
channel = np.random.choice(['organic', 'social', 'ads', 'referral'], n, p=[0.3, 0.2, 0.3, 0.2])

# 创建DataFrame
df = pd.DataFrame({
    'user_id': user_id,
    'signup_date': signup_dates,
    'age': age,
    'gender': gender,
    'channel': channel
})

# 生成留存标签（基于用户特征的逻辑回归模型）
# 注意：这里我们使用真实的参数来生成因变量，以便后续的模型能够捕捉到这些关系
np.random.seed(42)  # 确保结果可重现

base_prob = 0.3  # 基础留存概率

# 根据用户特征调整留存概率
age_effect = -0.01 * (df['age'] - 30)  # 30岁左右的用户留存率最高
gender_effect = np.where(df['gender'] == 'female', 0.2, 0)  # 女性用户留存率更高

# 渠道效应
channel_effect = np.zeros(n)
channel_effect[df['channel'] == 'organic'] = 0.3
channel_effect[df['channel'] == 'social'] = 0.1
channel_effect[df['channel'] == 'ads'] = -0.1
channel_effect[df['channel'] == 'referral'] = 0.2

# 计算留存概率
logit = np.log(base_prob / (1 - base_prob)) + age_effect + gender_effect + channel_effect
prob_retained = 1 / (1 + np.exp(-logit))

# 生成留存标签
df['is_retained'] = np.random.binomial(1, prob_retained)

# 查看数据基本信息
print("数据基本信息:")
print(df.info())
print("\n数据统计摘要:")
print(df.describe())

# 分割训练集和测试集
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)

# 使用公式接口构建逻辑回归模型
formula = 'is_retained ~ age + C(gender) + C(channel)'
model = smf.glm(formula=formula, data=train_df, family=sm.families.Binomial())
results = model.fit()

# 输出模型结果摘要
print(results.summary())

# 计算优势比
odds_ratios = np.exp(results.params)
print("\n优势比:")
for var, odds_ratio in odds_ratios.items():
    print(f"{var}: {odds_ratio:.4f}")

# 在测试集上进行预测
y_pred_prob = results.predict(test_df)
y_pred = (y_pred_prob > 0.5).astype(int)
y_true = test_df['is_retained']

# 计算模型性能指标
accuracy = accuracy_score(y_true, y_pred)
precision = precision_score(y_true, y_pred)
recall = recall_score(y_true, y_pred)
f1 = f1_score(y_true, y_pred)

print("\n模型性能指标:")
print(f"准确率: {accuracy:.4f}")
print(f"精确率: {precision:.4f}")
print(f"召回率: {recall:.4f}")
print(f"F1分数: {f1:.4f}")

# 基于分析结果，提出提高用户留存率的建议
print("\n基于模型的业务建议:")
print("1. 年龄对用户留存有显著影响，30岁左右的用户留存率最高。建议针对这个年龄段的用户制定更精准的营销策略。")
print("2. 性别对用户留存有显著影响，女性用户的留存率高于男性用户。建议加强对女性用户的运营和服务。")
print("3. 注册渠道对用户留存有显著影响，有机流量和推荐渠道的用户留存率最高，而广告渠道的用户留存率较低。")
print("   - 建议优化广告投放策略，提高广告质量和精准度。")
print("   - 加强推荐计划，鼓励现有用户推荐新用户。")
print("   - 继续优化产品体验，提高有机流量的转化率和留存率。")
print("4. 可以考虑针对不同特征的用户群体制定差异化的留存策略，提高整体留存率。")
```

## 五、学习建议

1. **理论与实践结合**：在完成练习的同时，回顾StatsModels的理论知识，加深对统计模型原理的理解。

2. **查看官方文档**：StatsModels的官方文档提供了丰富的示例和详细的参数说明，遇到问题时及时查阅。

3. **使用真实数据集**：尝试使用真实的数据集进行分析和建模，如UCI机器学习仓库中的数据集。

4. **代码优化**：完成基本练习后，尝试优化代码结构，添加更多的可视化和结果解释。

5. **对比不同模型**：对于同一个问题，尝试使用不同的统计模型进行分析，并比较它们的性能差异。

6. **扩展学习**：学习StatsModels的高级功能，如面板数据分析、生存分析等。

7. **与其他库结合使用**：将StatsModels与Pandas、NumPy、Matplotlib、Seaborn等库结合使用，提高数据分析的效率和可视化效果。

通过不断的实践和学习，你将能够熟练掌握StatsModels的使用方法，并将其应用到实际的数据分析和建模任务中。