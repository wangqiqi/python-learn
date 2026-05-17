# 深度学习基础代码示例

import numpy as np
import matplotlib.pyplot as plt

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False  # 解决负号显示问题

# ------------------------
# 1. 激活函数实现
# ------------------------

# ReLU激活函数
def relu(x):
    return np.maximum(0, x)

# Sigmoid激活函数
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Tanh激活函数
def tanh(x):
    return np.tanh(x)

# Leaky ReLU激活函数
def leaky_relu(x, alpha=0.01):
    return np.where(x > 0, x, alpha * x)

# 绘制激活函数曲线
def plot_activation_functions():
    x = np.linspace(-5, 5, 100)
    
    plt.figure(figsize=(12, 8))
    
    plt.subplot(2, 2, 1)
    plt.plot(x, relu(x), 'r-', linewidth=2)
    plt.title('ReLU激活函数')
    plt.grid(True)
    
    plt.subplot(2, 2, 2)
    plt.plot(x, sigmoid(x), 'g-', linewidth=2)
    plt.title('Sigmoid激活函数')
    plt.grid(True)
    
    plt.subplot(2, 2, 3)
    plt.plot(x, tanh(x), 'b-', linewidth=2)
    plt.title('Tanh激活函数')
    plt.grid(True)
    
    plt.subplot(2, 2, 4)
    plt.plot(x, leaky_relu(x), 'm-', linewidth=2)
    plt.title('Leaky ReLU激活函数')
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('activation_functions.png')
    print("激活函数图像已保存为 activation_functions.png")

# ------------------------
# 2. 简单神经网络实现
# ------------------------

class SimpleNeuralNetwork:
    def __init__(self, input_size, hidden_size, output_size, learning_rate=0.1):
        # 初始化权重和偏置
        self.weights1 = np.random.randn(input_size, hidden_size) * 0.01
        self.bias1 = np.zeros((1, hidden_size))
        self.weights2 = np.random.randn(hidden_size, output_size) * 0.01
        self.bias2 = np.zeros((1, output_size))
        self.learning_rate = learning_rate
    
    def forward(self, X):
        # 前向传播
        self.z1 = np.dot(X, self.weights1) + self.bias1
        self.a1 = sigmoid(self.z1)
        self.z2 = np.dot(self.a1, self.weights2) + self.bias2
        self.a2 = sigmoid(self.z2)
        return self.a2
    
    def compute_loss(self, y_true):
        # 计算损失 (均方误差)
        m = y_true.shape[0]
        loss = (1/(2*m)) * np.sum((self.a2 - y_true) ** 2)
        return loss
    
    def backward(self, X, y_true):
        # 反向传播计算梯度
        m = y_true.shape[0]
        
        # 输出层的梯度
        dz2 = self.a2 - y_true
        dw2 = (1/m) * np.dot(self.a1.T, dz2)
        db2 = (1/m) * np.sum(dz2, axis=0, keepdims=True)
        
        # 隐藏层的梯度
        dz1 = np.dot(dz2, self.weights2.T) * self.a1 * (1 - self.a1)  # sigmoid导数
        dw1 = (1/m) * np.dot(X.T, dz1)
        db1 = (1/m) * np.sum(dz1, axis=0, keepdims=True)
        
        # 更新权重和偏置
        self.weights1 -= self.learning_rate * dw1
        self.bias1 -= self.learning_rate * db1
        self.weights2 -= self.learning_rate * dw2
        self.bias2 -= self.learning_rate * db2
    
    def train(self, X, y, epochs, print_every=1000):
        # 训练模型
        losses = []
        for i in range(epochs):
            # 前向传播
            predictions = self.forward(X)
            
            # 计算损失
            loss = self.compute_loss(y)
            losses.append(loss)
            
            # 反向传播
            self.backward(X, y)
            
            # 打印损失
            if i % print_every == 0:
                print(f"Epoch {i}, Loss: {loss:.4f}")
        
        return losses

# ------------------------
# 3. 数据预处理示例
# ------------------------

def data_preprocessing_example():
    # 创建一个示例数据集
    np.random.seed(42)
    data = np.random.randn(100, 3)  # 100个样本，3个特征
    
    # 1. 处理缺失值
    # 随机设置一些缺失值
    mask = np.random.random(data.shape) < 0.1
    data_with_nan = data.copy()
    data_with_nan[mask] = np.nan
    
    # 使用均值填充缺失值
    for i in range(data_with_nan.shape[1]):
        col_mean = np.nanmean(data_with_nan[:, i])
        data_with_nan[np.isnan(data_with_nan[:, i]), i] = col_mean
    
    print("数据预处理示例:")
    print(f"原始数据形状: {data.shape}")
    print(f"含有缺失值的数据中非NaN值比例: {np.mean(~np.isnan(data_with_nan)):.2f}")
    
    # 2. 数据标准化
    def standardize(data):
        mean = np.mean(data, axis=0)
        std = np.std(data, axis=0)
        return (data - mean) / std
    
    # 3. 数据归一化
    def normalize(data):
        min_val = np.min(data, axis=0)
        max_val = np.max(data, axis=0)
        return (data - min_val) / (max_val - min_val)
    
    # 应用标准化和归一化
    standardized_data = standardize(data)
    normalized_data = normalize(data)
    
    print(f"标准化后的数据均值: {np.mean(standardized_data, axis=0).round(4)}")
    print(f"标准化后的数据标准差: {np.std(standardized_data, axis=0).round(4)}")
    print(f"归一化后的数据范围: [{np.min(normalized_data):.4f}, {np.max(normalized_data):.4f}]")

# ------------------------
# 4. 完整示例：训练神经网络解决异或问题
# ------------------------

def xor_problem_example():
    # 创建异或问题数据集
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y = np.array([[0], [1], [1], [0]])
    
    # 创建和训练模型
    model = SimpleNeuralNetwork(input_size=2, hidden_size=4, output_size=1, learning_rate=0.1)
    losses = model.train(X, y, epochs=10000, print_every=1000)
    
    # 测试模型
    predictions = model.forward(X)
    print("\n异或问题预测结果:")
    for i in range(len(X)):
        print(f"输入: {X[i]}, 预测: {predictions[i][0]:.4f}, 真实值: {y[i][0]}")
    
    # 绘制损失曲线
    plt.figure(figsize=(10, 6))
    plt.plot(losses)
    plt.title('训练过程中的损失变化')
    plt.xlabel('Epochs')
    plt.ylabel('Loss')
    plt.grid(True)
    plt.savefig('xor_loss_curve.png')
    print("\n损失曲线已保存为 xor_loss_curve.png")

# ------------------------
# 主函数：运行所有示例
# ------------------------

def main():
    print("=== 深度学习基础代码示例 ===")
    
    # 1. 绘制激活函数
    print("\n1. 绘制激活函数...")
    plot_activation_functions()
    
    # 2. 数据预处理示例
    print("\n2. 数据预处理示例...")
    data_preprocessing_example()
    
    # 3. 解决异或问题
    print("\n3. 训练神经网络解决异或问题...")
    xor_problem_example()
    
    print("\n=== 所有示例已完成 ===")

if __name__ == "__main__":
    main()