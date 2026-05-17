# StatsModels模块基础代码示例

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats import weightstats as stests
from statsmodels.stats import chi2_contingency
from statsmodels.stats import proportions_ztest
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multicomp import MultiComparison
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error
from sklearn.preprocessing import StandardScaler

# 设置中文字体，确保图表中的中文能正常显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False  # 解决负号显示问题

# 设置随机种子，保证结果可重现
np.random.seed(42)


# ------------------------------
# 1. 线性回归模型示例
# ------------------------------
def linear_regression_examples():
    print("\n===== 线性回归模型示例 =====")
    
    # 1.1 简单线性回归
    print("\n1.1 简单线性回归:")
    
    # 创建示例数据
exog = np.random.rand(100)  # 自变量
error = np.random.randn(100) * 0.1  # 随机误差
endog = 2 * exog + 1 + error  # 因变量：y = 2x + 1 + 误差
    
    # 添加常数项
exog = sm.add_constant(exog)
    
    # 拟合线性回归模型
model = sm.OLS(endog, exog)
results = model.fit()
    
    # 查看回归结果摘要
print("回归结果摘要:")
print(results.summary())
    
    # 提取回归系数
print("\n回归系数:")
print(f"截距: {results.params[0]:.4f}")
print(f"斜率: {results.params[1]:.4f}")
    
    # 预测值
predictions = results.predict(exog)
    
    # 可视化结果
plt.figure(figsize=(10, 6))
plt.scatter(exog[:, 1], endog, label='实际数据')
plt.plot(exog[:, 1], predictions, color='red', linewidth=2, label='回归直线')
plt.xlabel('自变量X')
plt.ylabel('因变量Y')
plt.title('简单线性回归')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('simple_linear_regression.png')
plt.close()

    # 1.2 多元线性回归
print("\n1.2 多元线性回归:")
    
    # 创建示例数据
X = np.random.rand(100, 3)  # 自变量矩阵 (100行，3列)
X = sm.add_constant(X)  # 添加常数项
    
    # 创建系数向量
beta = np.array([1, 2, -1, 0.5])
    
    # 生成因变量：y = X*beta + 误差
y = np.dot(X, beta) + np.random.randn(100) * 0.1
    
    # 拟合多元线性回归模型
model = sm.OLS(y, X)
results = model.fit()
    
    # 查看回归结果摘要
print("回归结果摘要:")
print(results.summary())
    
    # 提取关键统计量
print("\n关键统计量:")
print(f"R²值: {results.rsquared:.4f}")
print(f"调整R²值: {results.rsquared_adj:.4f}")
print(f"F统计量: {results.fvalue:.4f}")
print(f"F统计量的p值: {results.f_pvalue:.4f}")
    
    # 提取系数和p值
print("\n系数和p值:")
for i, (name, param) in enumerate(zip(['截距', 'X1', 'X2', 'X3'], results.params)):
    print(f"{name}: {param:.4f} (p值: {results.pvalues[i]:.4f})")
    
    # 1.3 使用公式接口
print("\n1.3 使用公式接口:")
    
    # 创建示例数据
data = {
        'income': np.random.normal(5000, 1000, 100),  # 收入
        'age': np.random.randint(20, 60, 100),        # 年龄
        'education': np.random.randint(12, 20, 100),  # 教育年限
        'expenses': 0.6 * np.random.normal(5000, 1000, 100) + \
                    0.3 * np.random.randint(20, 60, 100) * 100 + 1000  # 支出
    }
    
df = pd.DataFrame(data)
    
    # 使用公式接口拟合线性回归模型
model = smf.ols(formula='expenses ~ income + age + education', data=df)
results = model.fit()
    
    # 查看回归结果摘要
print("回归结果摘要:")
print(results.summary())
    
    # 预测值
new_data = pd.DataFrame({
        'income': [6000, 4500],
        'age': [35, 42],
        'education': [16, 14]
    })
    
predictions = results.predict(new_data)
print("\n预测结果:")
for i, pred in enumerate(predictions):
    print(f"样本 {i+1}: 预测支出 = {pred:.2f}")


# ------------------------------
# 2. 统计检验示例
# ------------------------------
def statistical_tests_examples():
    print("\n===== 统计检验示例 =====")
    
    # 2.1 t检验
    print("\n2.1 t检验:")
    
    # 创建两个样本数据
sample1 = np.random.normal(10, 2, 100)
sample2 = np.random.normal(12, 2, 100)
    
    # 单样本t检验：检验样本均值是否等于某个值
ttest_single = stests.ttest_ind(sample1, [10])
print("单样本t检验:")
print(f"t统计量: {ttest_single[0]:.4f}")
print(f"p值: {ttest_single[1]:.4f}")
print(f"自由度: {ttest_single[2]:.4f}")
    
    # 独立样本t检验：检验两个独立样本的均值是否有显著差异
    # 假设方差相等
ttest_ind = stests.ttest_ind(sample1, sample2, usevar='pooled')
print("\n独立样本t检验 (假设方差相等):")
print(f"t统计量: {ttest_ind[0]:.4f}")
print(f"p值: {ttest_ind[1]:.4f}")
print(f"自由度: {ttest_ind[2]:.4f}")
    
    # 2.2 卡方检验
print("\n2.2 卡方检验:")
    
    # 创建列联表数据
    # 假设我们调查了100人，询问他们的性别和对某产品的偏好
contingency_table = np.array([
        [30, 20],  # 男性: 30人喜欢，20人不喜欢
        [25, 25]   # 女性: 25人喜欢，25人不喜欢
    ])
    
    # 执行卡方检验
chi2, p_value, dof, expected = chi2_contingency(contingency_table)
    
print("卡方检验结果:")
print(f"卡方统计量: {chi2:.4f}")
print(f"p值: {p_value:.4f}")
print(f"自由度: {dof}")
print("期望频数:")
print(expected)
    
    # 2.3 方差分析 (ANOVA)
print("\n2.3 方差分析 (ANOVA):")
    
    # 创建示例数据
group1 = np.random.normal(10, 2, 30)
group2 = np.random.normal(12, 2, 30)
group3 = np.random.normal(14, 2, 30)
    
data = {
        'value': np.concatenate([group1, group2, group3]),
        'group': ['A'] * 30 + ['B'] * 30 + ['C'] * 30
    }
    
df = pd.DataFrame(data)
    
    # 使用公式接口拟合ANOVA模型
model = ols('value ~ C(group)', data=df).fit()
    
    # 执行ANOVA分析
anova_table = anova_lm(model, typ=2)
print(anova_table)
    
    # 多重比较 (Tukey HSD检验)
mc = MultiComparison(df['value'], df['group'])
result = mc.tukeyhsd()
    
print("\nTukey HSD多重比较结果:")
print(result)


# ------------------------------
# 3. 时间序列分析示例
# ------------------------------
def time_series_examples():
    print("\n===== 时间序列分析示例 =====")
    
    # 3.1 时间序列的基本概念
    print("\n3.1 时间序列的基本概念:")
    
    # 创建示例时间序列数据
dates = pd.date_range('2020-01-01', periods=100)
data = {
        'value': np.cumsum(np.random.randn(100)) + 100  # 随机游走过程
    }
    
df = pd.DataFrame(data, index=dates)
    
    # 可视化时间序列
plt.figure(figsize=(12, 6))
plt.plot(df.index, df['value'])
plt.title('时间序列示例')
plt.xlabel('日期')
plt.ylabel('值')
plt.grid(True)
plt.tight_layout()
plt.savefig('time_series_example.png')
plt.close()
    
    # 3.2 ARIMA模型
print("\n3.2 ARIMA模型:")
    
    # 创建示例时间序列数据
np.random.seed(42)
n = 100
dates = pd.date_range('2020-01-01', periods=n)
    
trend = np.linspace(0, 5, n)  # 线性趋势
noise = np.random.randn(n)
    
    # 创建一个AR(1)过程：y_t = 0.8 * y_{t-1} + ε_t
ar_process = np.zeros(n)
ar_process[0] = noise[0]
for i in range(1, n):
    ar_process[i] = 0.8 * ar_process[i-1] + noise[i]
    
    # 组合时间序列
value = trend + ar_process
    
    # 创建DataFrame
df_ts = pd.DataFrame({'value': value}, index=dates)
    
    # 拟合ARIMA模型
    # 注意：对于有趋势的时间序列，我们可能需要先进行差分
    # 这里我们直接拟合ARIMA(1,1,0)模型，其中d=1表示进行一阶差分
model = ARIMA(df_ts['value'], order=(1, 1, 0))
results = model.fit()
    
    # 查看模型结果
print("ARIMA模型结果摘要:")
print(results.summary())
    
    # 预测未来值
forecast_steps = 10
forecast = results.forecast(steps=forecast_steps)
    
    # 可视化预测结果
plt.figure(figsize=(12, 6))
plt.plot(df_ts.index, df_ts['value'], label='历史数据')
    
    # 创建预测值的索引
forecast_index = pd.date_range(start=df_ts.index[-1] + pd.Timedelta(days=1), periods=forecast_steps)
plt.plot(forecast_index, forecast, 'r--', label='预测值')
    
plt.title('ARIMA模型预测')
plt.xlabel('日期')
plt.ylabel('值')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('arima_forecast.png')
plt.close()
    
    # 3.3 SARIMA模型
print("\n3.3 SARIMA模型:")
    
    # 创建示例季节性时间序列数据
np.random.seed(42)
n = 200
dates = pd.date_range('2020-01-01', periods=n)
    
trend = np.linspace(0, 10, n)  # 线性趋势
seasonality = 5 * np.sin(np.linspace(0, 8 * np.pi, n))  # 季节性
noise = np.random.randn(n)  # 随机噪声
    
    # 组合时间序列
value = trend + seasonality + noise
    
    # 创建DataFrame
df_ts = pd.DataFrame({'value': value}, index=dates)
    
    # 拟合SARIMA模型
    # order=(p,d,q)表示非季节性部分的参数
    # seasonal_order=(P,D,Q,s)表示季节性部分的参数，其中s是季节性周期长度
model = SARIMAX(df_ts['value'], order=(1, 1, 1), seasonal_order=(1, 1, 1, 25))
results = model.fit(disp=False)
    
    # 查看模型结果
print("SARIMA模型结果摘要:")
print(results.summary())
    
    # 预测未来值
forecast_steps = 30
forecast = results.forecast(steps=forecast_steps)
    
    # 可视化预测结果
plt.figure(figsize=(12, 6))
plt.plot(df_ts.index, df_ts['value'], label='历史数据')
    
    # 创建预测值的索引
forecast_index = pd.date_range(start=df_ts.index[-1] + pd.Timedelta(days=1), periods=forecast_steps)
plt.plot(forecast_index, forecast, 'r--', label='预测值')
    
plt.title('SARIMA模型预测')
plt.xlabel('日期')
plt.ylabel('值')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('sarima_forecast.png')
plt.close()


# ------------------------------
# 4. 广义线性模型示例
# ------------------------------
def generalized_linear_models_examples():
    print("\n===== 广义线性模型示例 =====")
    
    # 创建二分类因变量的示例数据
np.random.seed(42)
n = 200
    
    # 生成自变量
age = np.random.randint(18, 70, n)
income = np.random.normal(5000, 1500, n)
education = np.random.randint(12, 20, n)
    
    # 生成潜在的线性预测器
eta = -5 + 0.03 * age + 0.001 * income + 0.2 * education
    
    # 使用逻辑函数转换为概率
prob = 1 / (1 + np.exp(-eta))
    
    # 生成二分类因变量 (0或1)
y = np.random.binomial(1, prob)
    
    # 创建DataFrame
data = {
        'y': y,
        'age': age,
        'income': income,
        'education': education
    }
    
df = pd.DataFrame(data)
    
    # 拟合逻辑回归模型 (广义线性模型的一种)
model = smf.glm('y ~ age + income + education', data=df, family=sm.families.Binomial())
results = model.fit()
    
    # 查看模型结果
print("逻辑回归模型结果摘要:")
print(results.summary())
    
    # 提取系数
print("\n系数:")
print(results.params)
    
    # 计算优势比 (odds ratio)
print("\n优势比:")
print(np.exp(results.params))
    
    # 预测概率
new_data = pd.DataFrame({
        'age': [30, 45],
        'income': [4000, 6000],
        'education': [16, 18]
    })
    
predicted_prob = results.predict(new_data)
print("\n预测概率:")
for i, prob in enumerate(predicted_prob):
    print(f"样本 {i+1}: {prob:.4f}")


# ------------------------------
# 5. 实战练习：房价预测模型
# ------------------------------
def housing_price_prediction():
    print("\n===== 实战练习：房价预测模型 =====")
    
    # 设置随机种子
np.random.seed(42)
    
    # 创建模拟的房价数据
n = 500
    
house_data = {
        'area': np.random.normal(150, 50, n).clip(50, 400),  # 房屋面积（平方米）
        'bedrooms': np.random.randint(1, 6, n),  # 卧室数量
        'bathrooms': np.random.randint(1, 4, n),  # 浴室数量
        'age': np.random.normal(20, 15, n).clip(0, 100),  # 房龄（年）
        'distance': np.random.normal(5, 3, n).clip(0.1, 20),  # 距离市中心的距离（公里）
        'price':  # 房价（万元）
            100 +  # 基准价格
            1.2 * np.random.normal(150, 50, n).clip(50, 400) +  # 面积影响
            20 * np.random.randint(1, 6, n) +  # 卧室数量影响
            15 * np.random.randint(1, 4, n) +  # 浴室数量影响
            -2 * np.random.normal(20, 15, n).clip(0, 100) +  # 房龄影响（负相关）
            -10 * np.random.normal(5, 3, n).clip(0.1, 20) +  # 距离影响（负相关）
            np.random.normal(0, 50, n)  # 随机误差
    }
    
df = pd.DataFrame(house_data)
    
    # 数据预处理
    # 将房价限制为非负值
df['price'] = df['price'].clip(lower=50)
    
    # 查看数据基本信息
print("数据基本信息:")
print(df.info())
    
print("\n数据统计摘要:")
print(df.describe())
    
    # 数据可视化：相关性热图
plt.figure(figsize=(10, 8))
corr_matrix = df.corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', linewidths=0.5)
plt.title('变量相关性热图')
plt.tight_layout()
plt.savefig('correlation_heatmap.png')
plt.close()
    
    # 分割训练集和测试集
train_data, test_data = train_test_split(df, test_size=0.2, random_state=42)
    
    # 构建线性回归模型
model = smf.ols('price ~ area + bedrooms + bathrooms + age + distance', data=train_data)
results = model.fit()
    
    # 查看模型结果
print("\n线性回归模型结果摘要:")
print(results.summary())
    
    # 模型评估：计算R²、RMSE等指标
    # 在测试集上进行预测
y_pred = results.predict(test_data)
y_true = test_data['price']
    
    # 计算评估指标
test_r2 = r2_score(y_true, y_pred)
test_rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    
print(f"\n测试集R²: {test_r2:.4f}")
print(f"测试集RMSE: {test_rmse:.4f}")
    
    # 可视化预测结果vs实际值
plt.figure(figsize=(10, 6))
plt.scatter(y_true, y_pred)
plt.plot([y_true.min(), y_true.max()], [y_true.min(), y_true.max()], 'r--', linewidth=2)
plt.xlabel('实际房价 (万元)')
plt.ylabel('预测房价 (万元)')
plt.title('预测房价vs实际房价')
plt.grid(True)
plt.tight_layout()
plt.savefig('predicted_vs_actual.png')
plt.close()
    
    # 残差分析
residuals = y_true - y_pred
    
plt.figure(figsize=(12, 6))
    
    # 残差分布直方图
plt.subplot(1, 2, 1)
plt.hist(residuals, bins=30)
plt.xlabel('残差')
plt.ylabel('频率')
plt.title('残差分布')
    
    # 残差vs预测值散点图
plt.subplot(1, 2, 2)
plt.scatter(y_pred, residuals)
plt.axhline(y=0, color='r', linestyle='--')
plt.xlabel('预测房价 (万元)')
plt.ylabel('残差')
plt.title('残差vs预测值')
    
plt.tight_layout()
plt.savefig('residual_analysis.png')
plt.close()
    
    # 模型解释：变量重要性分析
    # 计算标准化系数以比较变量的相对重要性
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(train_data[['area', 'bedrooms', 'bathrooms', 'age', 'distance']])
X_train_scaled = sm.add_constant(X_train_scaled)  # 添加常数项
    
    # 拟合标准化后的模型
model_scaled = sm.OLS(train_data['price'], X_train_scaled)
results_scaled = model_scaled.fit()
    
    # 提取标准化系数
standardized_coefficients = pd.DataFrame({
        'variable': ['const', 'area', 'bedrooms', 'bathrooms', 'age', 'distance'],
        'standardized_coef': results_scaled.params
    })
    
    # 移除常数项
standardized_coefficients = standardized_coefficients[standardized_coefficients['variable'] != 'const']
    
    # 可视化标准化系数
plt.figure(figsize=(10, 6))
sns.barplot(x='standardized_coef', y='variable', data=standardized_coefficients.sort_values('standardized_coef'))
plt.xlabel('标准化系数')
plt.ylabel('变量')
plt.title('变量重要性分析（基于标准化系数）')
plt.grid(True, axis='x')
plt.tight_layout()
plt.savefig('variable_importance.png')
plt.close()


# ------------------------------
# 主函数：运行所有示例
# ------------------------------
def main():
    print("StatsModels模块基础代码示例")
    print("=" * 50)
    
    # 运行线性回归模型示例
linear_regression_examples()
    
    # 运行统计检验示例
statistical_tests_examples()
    
    # 运行时间序列分析示例
time_series_examples()
    
    # 运行广义线性模型示例
generalized_linear_models_examples()
    
    # 运行房价预测模型实战练习
housing_price_prediction()
    
print("\n所有示例运行完毕！")
print("图表已保存为PNG文件。")


if __name__ == "__main__":
    main()