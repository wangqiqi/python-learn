# 03-PyTorch框架基础练习

## 🎯 练习目标

通过完成本练习，你将能够：
- 熟练掌握PyTorch张量的基本操作和运算
- 理解并应用PyTorch的自动微分系统
- 构建和训练简单的神经网络模型
- 使用PyTorch的数据加载和预处理工具
- 实现模型的保存、加载和部署

## 📚 理论巩固

### 一、概念理解

1. **张量 (Tensor)**
   - 张量是什么？它与NumPy数组有什么区别和联系？
   - 请列举至少5种在PyTorch中创建张量的方法。
   - 如何在PyTorch中查看张量的形状、数据类型和设备信息？

2. **自动微分 (Autograd)**
   - PyTorch的自动微分系统是如何工作的？
   - 什么是计算图？PyTorch的计算图有什么特点？
   - 在PyTorch中，如何禁用梯度计算？有哪些应用场景？

3. **神经网络模块 (nn.Module)**
   - 为什么在PyTorch中定义神经网络时通常要继承`nn.Module`类？
   - 请简述`__init__`和`forward`方法的作用。
   - PyTorch提供了哪些常用的神经网络层？请举例说明它们的应用场景。

4. **数据加载与处理**
   - `Dataset`和`DataLoader`的作用分别是什么？它们之间有什么关系？
   - `transforms.Compose`的作用是什么？请列举几个常用的数据变换操作。
   - 什么是批处理？为什么在深度学习中使用批处理？

5. **模型训练与评估**
   - 请简述深度学习模型的训练流程。
   - 什么是损失函数？常见的损失函数有哪些？它们分别适用于什么场景？
   - 优化器的作用是什么？常见的优化器有哪些？
   - 为什么在评估模型时需要使用`model.eval()`？它做了什么？

### 二、数学基础应用

1. 对于以下函数，手动计算梯度，然后使用PyTorch验证：
   - \( y = 3x^2 + 2x + 1 \)，求 \( \frac{dy}{dx} \) 在 \( x=2 \) 处的值
   - \( z = x^2y + y^3 \)，求 \( \frac{\partial z}{\partial x} \) 和 \( \frac{\partial z}{\partial y} \) 在 \( x=1, y=2 \) 处的值

2. 矩阵运算：
   - 假设有矩阵 \( A \) 形状为 (3, 4)，矩阵 \( B \) 形状为 (4, 5)，它们的乘积 \( C = A 	imes B \) 的形状是什么？
   - 实现一个函数，计算两个矩阵的Hadamard乘积（对应元素相乘）。

## 💻 编程实践

### 练习1：张量操作基础

**目标**：熟练掌握PyTorch张量的基本操作和运算。

**任务**：

1. 创建以下张量并输出其形状、数据类型和设备信息：
   - 一个形状为 (3, 4) 的全0张量
   - 一个形状为 (2, 3) 的全1张量
   - 一个形状为 (4, 4) 的单位矩阵
   - 一个形状为 (5,) 的随机整数张量，范围在 [1, 10]

2. 实现以下张量运算：
   - 创建两个形状为 (3, 3) 的随机张量 \( a \) 和 \( b \)，计算 \( a + b \)、\( a - b \)、\( a 	imes b \)（对应元素相乘）和 \( a \cdot b \)（矩阵乘法）
   - 将张量 \( a \) 重塑为形状 (1, 9) 的张量
   - 计算张量 \( a \) 的转置
   - 计算张量 \( a \) 的平均值、最大值、最小值和标准差

3. 实现CPU和GPU之间的数据移动：
   - 创建一个大张量（例如形状为 (1000, 1000)）
   - 测量在CPU上执行一些运算（如矩阵乘法）所需的时间
   - 如果有GPU可用，将张量移动到GPU上，再次测量相同运算所需的时间
   - 比较CPU和GPU的运算速度差异

**示例代码**：
```python
import torch
import time

# 检查是否有可用的GPU
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"使用设备: {device}")

# 1. 创建各种张量
tensor_zeros = torch.zeros((3, 4))
print(f"全0张量形状: {tensor_zeros.shape}")
print(f"数据类型: {tensor_zeros.dtype}")
print(f"设备: {tensor_zeros.device}")

# 2. 实现张量运算
# 创建两个随机张量
a = torch.randn((3, 3))
b = torch.randn((3, 3))

# 计算a + b
addition = a + b
print(f"a + b 的结果:\n{addition}")

# 请完成其余运算...

# 3. CPU和GPU之间的数据移动
large_tensor = torch.randn((1000, 1000))

# CPU运算计时
start_time = time.time()
result_cpu = torch.matmul(large_tensor, large_tensor)
cpu_time = time.time() - start_time
print(f"CPU矩阵乘法耗时: {cpu_time:.4f}秒")

# 如果有GPU可用
if torch.cuda.is_available():
    # 移动到GPU
    large_tensor_gpu = large_tensor.to(device)
    
    # GPU运算计时（第一次运行会包含一些额外开销）
    torch.matmul(large_tensor_gpu, large_tensor_gpu)  # 预热
    
    start_time = time.time()
    result_gpu = torch.matmul(large_tensor_gpu, large_tensor_gpu)
    gpu_time = time.time() - start_time
    print(f"GPU矩阵乘法耗时: {gpu_time:.4f}秒")
    print(f"GPU加速比: {cpu_time/gpu_time:.2f}x")
```

### 练习2：自动微分练习

**目标**：理解并应用PyTorch的自动微分系统。

**任务**：

1. 对于函数 \( y = 2x^3 + 3x^2 + 4x + 5 \)：
   - 使用PyTorch计算 \( y \) 在 \( x=1 \) 处的值
   - 计算 \( \frac{dy}{dx} \) 在 \( x=1 \) 处的值
   - 手动验证结果是否正确

2. 对于多元函数 \( z = x^2y + y^3 \)：
   - 使用PyTorch计算 \( z \) 在 \( x=1, y=2 \) 处的值
   - 计算偏导数 \( \frac{\partial z}{\partial x} \) 和 \( \frac{\partial z}{\partial y} \) 在 \( x=1, y=2 \) 处的值
   - 手动验证结果是否正确

3. 实现一个简单的计算图：
   - 创建张量 \( a, b, c \)，其中 \( a = 2.0 \)，\( b = 3.0 \)，\( c = 4.0 \)，并设置 `requires_grad=True`
   - 定义计算图：\( d = a + b \)，\( e = d * c \)，\( f = e.mean() \)
   - 执行反向传播，计算 \( a, b, c \) 的梯度
   - 分析梯度计算的正确性

**示例代码**：
```python
import torch

# 1. 一元函数的梯度计算
x = torch.tensor(1.0, requires_grad=True)
y = 2 * x**3 + 3 * x**2 + 4 * x + 5

# 计算梯度
y.backward()

# 输出结果
print(f"y在x=1处的值: {y.item()}")
print(f"dy/dx在x=1处的值: {x.grad.item()}")

# 手动验证：dy/dx = 6x² + 6x + 4，在x=1处的值为6+6+4=16

# 2. 多元函数的梯度计算
x = torch.tensor(1.0, requires_grad=True)
y = torch.tensor(2.0, requires_grad=True)
z = x**2 * y + y**3

# 计算梯度
z.backward()

# 输出结果
print(f"z在x=1,y=2处的值: {z.item()}")
print(f"dz/dx在x=1,y=2处的值: {x.grad.item()}")
print(f"dz/dy在x=1,y=2处的值: {y.grad.item()}")

# 请完成第三部分练习...
```

### 练习3：构建和训练神经网络

**目标**：构建和训练简单的神经网络模型。

**任务**：

1. 构建一个简单的全连接神经网络，用于分类任务：
   - 输入层：784个神经元（对应MNIST图像的28x28像素）
   - 隐藏层1：128个神经元，使用ReLU激活函数
   - Dropout层：丢弃概率为0.2
   - 隐藏层2：64个神经元，使用ReLU激活函数
   - 输出层：10个神经元（对应MNIST的10个类别）

2. 准备MNIST数据集：
   - 下载MNIST数据集
   - 应用适当的数据变换（如转换为张量、标准化）
   - 创建DataLoader，设置批量大小为64，打乱训练数据

3. 训练模型：
   - 定义交叉熵损失函数
   - 使用Adam优化器，学习率为0.001
   - 训练5个epoch
   - 在每个epoch结束后，在测试集上评估模型性能
   - 记录训练和测试的损失和准确率

4. 可视化训练过程：
   - 绘制训练和测试的损失曲线
   - 绘制训练和测试的准确率曲线

**示例代码**：
```python
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms
import matplotlib.pyplot as plt
import numpy as np

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 检查是否有可用的GPU
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"使用设备: {device}")

# 1. 构建神经网络
class SimpleNN(nn.Module):
    def __init__(self):
        super(SimpleNN, self).__init__()
        # 请完成模型定义
        pass
    
    def forward(self, x):
        # 请完成前向传播
        pass

# 创建模型实例并移动到设备
model = SimpleNN().to(device)
print(model)

# 2. 准备MNIST数据集
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.1307,), (0.3081,))
])

# 请完成数据集加载和DataLoader创建

# 3. 定义损失函数和优化器
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 4. 训练模型
epochs = 5
train_losses = []
test_losses = []
train_accs = []
test_accs = []

# 请完成训练循环

# 5. 可视化训练过程
# 请完成绘图代码
```

### 练习4：数据加载与预处理

**目标**：使用PyTorch的数据加载和预处理工具。

**任务**：

1. 创建自定义数据集：
   - 生成1000个随机样本，每个样本有10个特征
   - 为每个样本生成对应的标签（二分类问题）
   - 创建自定义Dataset类来加载这些数据
   - 使用DataLoader进行批量加载

2. 应用数据变换：
   - 创建一个变换链，包括标准化、随机翻转和随机裁剪等操作
   - 将这些变换应用到CIFAR-10数据集上
   - 可视化应用变换前后的图像

3. 实现数据增强：
   - 对于图像分类任务，实现几种常用的数据增强技术
   - 比较数据增强前后模型的性能差异

**示例代码**：
```python
import torch
from torch.utils.data import Dataset, DataLoader
import torchvision
import torchvision.transforms as transforms
import numpy as np
import matplotlib.pyplot as plt

# 1. 创建自定义数据集
class CustomDataset(Dataset):
    def __init__(self, num_samples=1000, num_features=10, transform=None):
        # 生成随机数据
        self.data = torch.randn(num_samples, num_features)
        # 生成二分类标签
        self.labels = torch.randint(0, 2, (num_samples,))
        self.transform = transform
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        sample = self.data[idx]
        label = self.labels[idx]
        
        if self.transform:
            sample = self.transform(sample)
        
        return sample, label

# 创建数据集和DataLoader
custom_dataset = CustomDataset(num_samples=1000, num_features=10)
custom_loader = DataLoader(custom_dataset, batch_size=32, shuffle=True)

# 查看数据
for batch_idx, (data, labels) in enumerate(custom_loader):
    print(f"批次 {batch_idx+1}, 数据形状: {data.shape}, 标签形状: {labels.shape}")
    print(f"标签示例: {labels[:10]}")
    break

# 2. 应用数据变换
# 定义变换链
transform = transforms.Compose([
    transforms.Resize((32, 32)),
    transforms.RandomHorizontalFlip(),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

# 加载CIFAR-10数据集
# 请完成数据集加载和可视化代码

# 3. 实现数据增强
# 请完成数据增强和性能比较代码
```

### 练习5：模型保存与加载

**目标**：实现模型的保存、加载和部署。

**任务**：

1. 保存和加载模型状态字典：
   - 训练一个简单的模型
   - 保存模型的状态字典
   - 创建一个新的模型实例，加载保存的状态字典
   - 验证加载后的模型性能

2. 保存和加载整个模型：
   - 保存整个模型（包括模型结构和参数）
   - 加载整个模型
   - 验证加载后的模型性能

3. 保存和加载检查点：
   - 在训练过程中保存检查点，包括模型状态字典、优化器状态、训练轮数等
   - 加载检查点并继续训练

4. 模型导出为TorchScript：
   - 将训练好的模型导出为TorchScript格式
   - 加载TorchScript模型并进行推理
   - 验证TorchScript模型的性能

**示例代码**：
```python
import torch
import torch.nn as nn
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms

# 1. 保存和加载模型状态字典
# 假设我们已经训练了一个模型
model = SimpleNN().to(device)

# 保存模型状态字典
torch.save(model.state_dict(), 'model_state_dict.pth')
print("模型状态字典已保存")

# 加载模型状态字典
new_model = SimpleNN().to(device)
new_model.load_state_dict(torch.load('model_state_dict.pth'))
new_model.eval()
print("模型状态字典已加载")

# 2. 保存和加载整个模型
# 请完成代码

# 3. 保存和加载检查点
# 请完成代码

# 4. 模型导出为TorchScript
# 请完成代码
```

## 🚀 挑战项目

### 项目：使用PyTorch构建图像分类器

**项目目标**：构建一个能够识别CIFAR-10数据集中图像的分类器。

**项目要求**：

1. **数据准备**：
   - 下载CIFAR-10数据集
   - 实现数据预处理和数据增强
   - 创建训练集、验证集和测试集的DataLoader

2. **模型设计**：
   - 设计一个卷积神经网络（CNN），可以参考经典的网络架构（如LeNet、AlexNet等）
   - 你可以尝试不同的网络结构和超参数，以获得更好的性能

3. **模型训练**：
   - 实现训练循环，包括前向传播、损失计算、反向传播和参数更新
   - 使用学习率调度器来动态调整学习率
   - 实现早停策略，防止过拟合
   - 记录训练过程中的损失和准确率，并绘制学习曲线

4. **模型评估**：
   - 在测试集上评估模型性能
   - 计算准确率、精确率、召回率和F1分数等指标
   - 可视化模型在测试集上的预测结果，包括正确和错误的预测

5. **模型优化**：
   - 尝试不同的优化器、损失函数和正则化技术
   - 实现模型的量化或剪枝，以减小模型大小和提高推理速度

6. **模型部署**：
   - 将训练好的模型导出为TorchScript格式
   - 编写一个简单的推理脚本，演示如何使用导出的模型进行预测

**评分标准**：
- 模型性能（准确率）：40分
- 代码质量和可读性：20分
- 模型设计和创新：20分
- 可视化和报告：20分

**提示**：
- 你可以使用PyTorch的预训练模型作为特征提取器，然后在其基础上添加自定义的分类层
- 尝试使用不同的数据增强技术，如随机翻转、旋转、裁剪等，以提高模型的泛化能力
- 可以使用学习率调度器和早停策略来提高训练效率
- 记得在评估模型时使用`model.eval()`和`torch.no_grad()`

## 📚 学习资源推荐

### 官方文档与教程
- [PyTorch官方文档](https://pytorch.org/docs/stable/index.html)
- [PyTorch官方教程](https://pytorch.org/tutorials/)
- [PyTorch GitHub仓库](https://github.com/pytorch/pytorch)

### 书籍
- 《深度学习框架PyTorch：入门与实践》- 陈云
- 《动手学深度学习》（PyTorch版）- 李沐等
- 《PyTorch深度学习实战》- 伊恩·波特

### 在线课程
- [Fast.ai - Practical Deep Learning for Coders](https://www.fast.ai/)
- [Coursera - Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning)（有PyTorch实现版本）
- [Udemy - PyTorch for Deep Learning with Python Bootcamp](https://www.udemy.com/course/pytorch-for-deep-learning-with-python-bootcamp/)

### 社区与论坛
- [PyTorch论坛](https://discuss.pytorch.org/)
- [Reddit - r/pytorch](https://www.reddit.com/r/pytorch/)
- [GitHub - PyTorch Examples](https://github.com/pytorch/examples)

### 实践项目
- [Kaggle竞赛](https://www.kaggle.com/) - 提供各种深度学习竞赛，是实践PyTorch的好地方
- [PyTorch Tutorials Examples](https://pytorch.org/tutorials/beginner/pytorch_with_examples.html) - 官方提供的各种示例代码
- [The Incredible PyTorch](https://github.com/ritchieng/the-incredible-pytorch) - 一个包含大量PyTorch教程和资源的GitHub仓库

## 💡 学习建议

1. **从基础开始**：先掌握张量操作、自动微分等基础知识，再逐步学习神经网络和模型训练
2. **多动手实践**：理论学习结合代码实践，通过实现各种小项目来巩固所学知识
3. **阅读源码**：阅读PyTorch的源码和官方示例，了解其实现原理和最佳实践
4. **参与社区**：加入PyTorch社区，提问、回答问题和分享经验
5. **跟进最新进展**：关注PyTorch的更新和深度学习领域的最新研究成果

通过本练习，相信你已经对PyTorch框架有了更深入的理解和掌握。继续加油，深入探索深度学习的精彩世界！🚀