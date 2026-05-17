#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PyTorch框架基础示例
该文件包含PyTorch的核心概念演示和实用示例代码
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms
import numpy as np
import matplotlib.pyplot as plt
from torch.utils.data import Dataset, DataLoader
import time

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 检查是否有可用的GPU
def check_device():
    if torch.cuda.is_available():
        device = torch.device("cuda")
        print(f"GPU可用: {torch.cuda.get_device_name(0)}")
        print(f"CUDA版本: {torch.version.cuda}")
    else:
        device = torch.device("cpu")
        print("使用CPU")
    return device

device = check_device()

# ------------------------------
# 1. 张量操作基础
# ------------------------------
def tensor_basics():
    """展示PyTorch张量的基本操作"""
    print("\n=== 1. 张量操作基础 ===")
    
    # 创建张量
    print("\n创建张量:")
    # 从Python列表创建
tensor1 = torch.tensor([1, 2, 3])
    print(f"从列表创建的张量: {tensor1}")
    
    # 从NumPy数组创建
    numpy_array = np.array([[1, 2], [3, 4]])
    tensor2 = torch.from_numpy(numpy_array)
    print(f"从NumPy数组创建的张量: {tensor2}")
    
    # 创建特殊张量
    zeros = torch.zeros((2, 3))  # 全0张量
    ones = torch.ones((2, 3))    # 全1张量
    randn = torch.randn((3, 3))  # 标准正态分布随机张量
    rand = torch.rand((3, 3))    # [0, 1)均匀分布随机张量
    arange = torch.arange(0, 10, 2)  # 等差数列张量
    
    print(f"全0张量:\n{zeros}")
    print(f"全1张量:\n{ones}")
    print(f"标准正态分布随机张量:\n{randn}")
    print(f"均匀分布随机张量:\n{rand}")
    print(f"等差数列张量: {arange}")
    
    # 张量运算
    print("\n张量运算:")
    a = torch.tensor([1, 2, 3])
    b = torch.tensor([4, 5, 6])
    
    # 算术运算
    add = a + b  # 加法
    sub = a - b  # 减法
    mul = a * b  # 乘法（对应元素相乘）
    div = a / b  # 除法
    
    print(f"加法结果: {add}")
    print(f"减法结果: {sub}")
    print(f"乘法结果: {mul}")
    print(f"除法结果: {div}")
    
    # 矩阵运算
    mat_a = torch.randn((3, 4))
    mat_b = torch.randn((4, 2))
    mat_product = torch.matmul(mat_a, mat_b)  # 矩阵乘法
    print(f"矩阵乘法结果形状: {mat_product.shape}")
    
    # 形状操作
    tensor = torch.randn((2, 3, 4))
    reshaped = tensor.reshape(2, 12)  # 形状变换
    flattened = tensor.flatten()      # 展平张量
    transposed = tensor.transpose(1, 2)  # 维度转置
    
    print(f"原始形状: {tensor.shape}")
    print(f"重塑后形状: {reshaped.shape}")
    print(f"展平后形状: {flattened.shape}")
    print(f"转置后形状: {transposed.shape}")
    
    # 索引和切片
    tensor = torch.randn((5, 5))
    print(f"第一行: {tensor[0]}")
    print(f"第一列: {tensor[:, 0]}")
    print(f"子矩阵:\n{tensor[1:4, 1:4]}")
    
    # CPU和GPU之间的数据移动
    if torch.cuda.is_available():
        print("\nCPU和GPU之间的数据移动:")
        tensor_cpu = torch.randn(1000, 1000)
        # 移动到GPU
        tensor_gpu = tensor_cpu.to(device)
        print(f"张量在GPU上: {tensor_gpu.device}")
        # 移动回CPU
        tensor_back = tensor_gpu.to("cpu")
        print(f"张量在CPU上: {tensor_back.device}")

# ------------------------------
# 2. 自动微分示例
# ------------------------------
def autograd_example():
    """展示PyTorch的自动微分功能"""
    print("\n=== 2. 自动微分示例 ===")
    
    # 创建需要计算梯度的张量
    print("\n创建需要计算梯度的张量:")
    x = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)
    print(f"初始张量: {x}")
    print(f"requires_grad: {x.requires_grad}")
    
    # 执行操作
    print("\n执行操作并计算梯度:")
    y = x * 2
    print(f"y = x * 2: {y}")
    z = y.mean()
    print(f"z = y.mean(): {z}")
    
    # 反向传播计算梯度
    z.backward()
    print(f"x的梯度: {x.grad}")
    
    # 梯度计算的数学解释：
    # z = (2x1 + 2x2 + 2x3) / 3
    # dz/dx1 = 2/3, dz/dx2 = 2/3, dz/dx3 = 2/3
    # 与计算结果一致
    
    # 禁用梯度计算
    print("\n禁用梯度计算:")
    with torch.no_grad():
        w = x * 2
        print(f"在no_grad上下文中: {w}")
        print(f"requires_grad: {w.requires_grad}")
        # w.backward()  # 这会报错，因为在no_grad上下文中
    
    # 停止张量的梯度跟踪
    x_detached = x.detach()
    print(f"分离后的张量: {x_detached}")
    print(f"requires_grad: {x_detached.requires_grad}")
    
    # 多变量梯度计算示例
    print("\n多变量梯度计算:")
    a = torch.tensor(2.0, requires_grad=True)
    b = torch.tensor(3.0, requires_grad=True)
    c = a**2 + b**3
    c.backward()
    print(f"a的梯度: {a.grad}")  # dc/da = 2a = 4
    print(f"b的梯度: {b.grad}")  # dc/db = 3b² = 27

# ------------------------------
# 3. 神经网络模块
# ------------------------------
# 定义一个简单的神经网络类
class SimpleNet(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super(SimpleNet, self).__init__()
        # 定义网络层
        self.fc1 = nn.Linear(input_size, hidden_size)  # 全连接层1
        self.dropout = nn.Dropout(0.2)  # Dropout层，用于防止过拟合
        self.fc2 = nn.Linear(hidden_size, output_size)  # 全连接层2
    
    def forward(self, x):
        # 定义前向传播
        x = F.relu(self.fc1(x))  # 应用ReLU激活函数
        x = self.dropout(x)      # 应用Dropout
        x = self.fc2(x)          # 输出层
        return x

# 定义一个卷积神经网络类
class ConvNet(nn.Module):
    def __init__(self, num_classes=10):
        super(ConvNet, self).__init__()
        self.conv1 = nn.Conv2d(1, 32, kernel_size=3, stride=1, padding=1)
        self.pool = nn.MaxPool2d(kernel_size=2, stride=2)
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, stride=1, padding=1)
        self.fc1 = nn.Linear(64 * 7 * 7, 128)  # 用于MNIST图像(28x28)
        self.fc2 = nn.Linear(128, num_classes)
    
    def forward(self, x):
        x = self.pool(F.relu(self.conv1(x)))
        x = self.pool(F.relu(self.conv2(x)))
        x = x.view(-1, 64 * 7 * 7)  # 展平
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        return x

def neural_network_example():
    """展示PyTorch神经网络模块的使用"""
    print("\n=== 3. 神经网络模块 ===")
    
    # 创建模型实例
    print("\n创建简单的全连接神经网络:")
    model = SimpleNet(input_size=784, hidden_size=128, output_size=10)
    print(model)
    
    # 将模型移动到设备上
    model = model.to(device)
    print(f"模型设备: {next(model.parameters()).device}")
    
    # 查看模型参数
    print("\n模型参数:")
    for name, param in model.named_parameters():
        print(f"参数名: {name}, 形状: {param.shape}, 设备: {param.device}")
    
    # 创建一个示例输入并前向传播
    print("\n前向传播示例:")
    input_tensor = torch.randn(16, 784).to(device)  # 16个样本，每个样本784个特征
    output = model(input_tensor)
    print(f"输入形状: {input_tensor.shape}")
    print(f"输出形状: {output.shape}")
    
    # 创建卷积神经网络
    print("\n创建卷积神经网络:")
    conv_model = ConvNet(num_classes=10)
    conv_model = conv_model.to(device)
    print(conv_model)
    
    # 卷积网络前向传播示例
    conv_input = torch.randn(16, 1, 28, 28).to(device)  # 16个样本，1个通道，28x28图像
    conv_output = conv_model(conv_input)
    print(f"卷积网络输入形状: {conv_input.shape}")
    print(f"卷积网络输出形状: {conv_output.shape}")

# ------------------------------
# 4. 数据加载与处理
# ------------------------------
# 自定义数据集类
class CustomDataset(Dataset):
    def __init__(self, data, labels, transform=None):
        self.data = data
        self.labels = labels
        self.transform = transform
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        sample = self.data[idx]
        label = self.labels[idx]
        
        if self.transform:
            sample = self.transform(sample)
        
        return sample, label

def data_processing_example():
    """展示PyTorch数据加载与处理功能"""
    print("\n=== 4. 数据加载与处理 ===")
    
    # 定义数据变换
    print("\n定义数据变换:")
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.5,), (0.5,))
    ])
    print(f"数据变换: {transform}")
    
    # 加载MNIST数据集
    print("\n加载MNIST数据集:")
    train_dataset = torchvision.datasets.MNIST(root='./data', train=True, download=True, transform=transform)
    test_dataset = torchvision.datasets.MNIST(root='./data', train=False, download=True, transform=transform)
    
    print(f"训练集大小: {len(train_dataset)}")
    print(f"测试集大小: {len(test_dataset)}")
    print(f"类别数: 10 (手写数字0-9)")
    
    # 创建DataLoader
    print("\n创建DataLoader:")
    train_loader = DataLoader(train_dataset, batch_size=64, shuffle=True, num_workers=2)
    test_loader = DataLoader(test_dataset, batch_size=64, shuffle=False, num_workers=2)
    
    print(f"训练DataLoader批次数量: {len(train_loader)}")
    print(f"测试DataLoader批次数量: {len(test_loader)}")
    
    # 查看一个批次的数据
    print("\n查看一个批次的数据:")
    dataiter = iter(train_loader)
    images, labels = next(dataiter)
    
    print(f"图像批次形状: {images.shape}")  # [batch_size, channels, height, width]
    print(f"标签批次形状: {labels.shape}")
    print(f"标签示例: {labels[:10]}")
    
    # 展示一些图像
    print("\n展示前4张图像:")
    fig, axes = plt.subplots(1, 4, figsize=(10, 3))
    for i in range(4):
        ax = axes[i]
        img = images[i].numpy().squeeze()
        ax.imshow(img, cmap='gray')
        ax.set_title(f"标签: {labels[i].item()}")
        ax.axis('off')
    plt.tight_layout()
    plt.savefig('mnist_samples.png')
    print("图像已保存为'mnist_samples.png'")

# ------------------------------
# 5. 模型训练与评估
# ------------------------------
def train_model():
    """展示PyTorch模型训练与评估流程"""
    print("\n=== 5. 模型训练与评估 ===")
    
    # 加载数据
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.1307,), (0.3081,))
    ])
    
    train_dataset = torchvision.datasets.MNIST(root='./data', train=True, download=True, transform=transform)
    test_dataset = torchvision.datasets.MNIST(root='./data', train=False, download=True, transform=transform)
    
    batch_size = 64
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=2)
    test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False, num_workers=2)
    
    # 创建模型
    model = ConvNet(num_classes=10)
    model = model.to(device)
    
    # 定义损失函数和优化器
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    
    # 定义学习率调度器
    scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=3, gamma=0.1)
    
    # 训练参数
    epochs = 3
    train_losses = []
    train_accs = []
    val_losses = []
    val_accs = []
    
    print("\n开始训练模型...")
    start_time = time.time()
    
    for epoch in range(epochs):
        # 训练阶段
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        
        for i, (inputs, labels) in enumerate(train_loader):
            inputs, labels = inputs.to(device), labels.to(device)
            
            # 清零梯度
            optimizer.zero_grad()
            
            # 前向传播
            outputs = model(inputs)
            
            # 计算损失
            loss = criterion(outputs, labels)
            
            # 反向传播
            loss.backward()
            
            # 更新参数
            optimizer.step()
            
            # 统计
            running_loss += loss.item()
            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
            
            # 每100个批次打印一次信息
            if (i+1) % 100 == 0:
                print(f'Epoch [{epoch+1}/{epochs}], Step [{i+1}/{len(train_loader)}], Loss: {running_loss/100:.4f}, Accuracy: {100*correct/total:.2f}%')
                running_loss = 0.0
        
        # 计算训练集的平均损失和准确率
        avg_train_loss = running_loss / len(train_loader)
        train_accuracy = 100 * correct / total
        train_losses.append(avg_train_loss)
        train_accs.append(train_accuracy)
        
        # 更新学习率
        scheduler.step()
        
        # 评估阶段
        model.eval()
        val_running_loss = 0.0
        val_correct = 0
        val_total = 0
        
        with torch.no_grad():
            for inputs, labels in test_loader:
                inputs, labels = inputs.to(device), labels.to(device)
                outputs = model(inputs)
                loss = criterion(outputs, labels)
                
                val_running_loss += loss.item()
                _, predicted = torch.max(outputs.data, 1)
                val_total += labels.size(0)
                val_correct += (predicted == labels).sum().item()
        
        # 计算验证集的平均损失和准确率
        avg_val_loss = val_running_loss / len(test_loader)
        val_accuracy = 100 * val_correct / val_total
        val_losses.append(avg_val_loss)
        val_accs.append(val_accuracy)
        
        print(f'Epoch [{epoch+1}/{epochs}], Train Loss: {avg_train_loss:.4f}, Train Accuracy: {train_accuracy:.2f}%, ' \
              f'Val Loss: {avg_val_loss:.4f}, Val Accuracy: {val_accuracy:.2f}%')
    
    end_time = time.time()
    print(f"训练完成! 总耗时: {end_time - start_time:.2f}秒")
    
    # 绘制训练曲线
    plt.figure(figsize=(12, 5))
    
    # 绘制损失曲线
    plt.subplot(1, 2, 1)
    plt.plot(train_losses, label='训练损失')
    plt.plot(val_losses, label='验证损失')
    plt.title('训练与验证损失')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend()
    plt.grid(True)
    
    # 绘制准确率曲线
    plt.subplot(1, 2, 2)
    plt.plot(train_accs, label='训练准确率')
    plt.plot(val_accs, label='验证准确率')
    plt.title('训练与验证准确率')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy (%)')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('training_curves.png')
    print("训练曲线已保存为'training_curves.png'")
    
    return model

# ------------------------------
# 6. 模型保存与加载
# ------------------------------
def model_save_load_example(model):
    """展示PyTorch模型保存与加载功能"""
    print("\n=== 6. 模型保存与加载 ===")
    
    # 保存模型状态字典
    print("\n保存模型状态字典:")
    torch.save(model.state_dict(), 'model_state_dict.pth')
    print("模型状态字典已保存为'model_state_dict.pth'")
    
    # 保存整个模型
    print("\n保存整个模型:")
    torch.save(model, 'entire_model.pth')
    print("整个模型已保存为'entire_model.pth'")
    
    # 保存检查点
    print("\n保存模型检查点:")
    checkpoint = {
        'epoch': 3,
        'model_state_dict': model.state_dict(),
        'optimizer_state_dict': optim.Adam(model.parameters()).state_dict(),
        'loss': 0.05,
        'accuracy': 98.0
    }
    torch.save(checkpoint, 'model_checkpoint.pth')
    print("模型检查点已保存为'model_checkpoint.pth'")
    
    # 加载模型状态字典
    print("\n加载模型状态字典:")
    loaded_model = ConvNet(num_classes=10)
    loaded_model.load_state_dict(torch.load('model_state_dict.pth'))
    loaded_model = loaded_model.to(device)
    loaded_model.eval()
    print("模型状态字典已加载")
    
    # 加载整个模型
    print("\n加载整个模型:")
    entire_loaded_model = torch.load('entire_model.pth')
    entire_loaded_model = entire_loaded_model.to(device)
    entire_loaded_model.eval()
    print("整个模型已加载")
    
    # 验证加载的模型
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.1307,), (0.3081,))
    ])
    test_dataset = torchvision.datasets.MNIST(root='./data', train=False, download=True, transform=transform)
    test_loader = DataLoader(test_dataset, batch_size=64, shuffle=False, num_workers=2)
    
    criterion = nn.CrossEntropyLoss()
    
    # 评估加载的模型
    def evaluate_loaded_model(loaded_model):
        loaded_model.eval()
        test_loss = 0.0
        test_correct = 0
        test_total = 0
        
        with torch.no_grad():
            for inputs, labels in test_loader:
                inputs, labels = inputs.to(device), labels.to(device)
                outputs = loaded_model(inputs)
                loss = criterion(outputs, labels)
                
                test_loss += loss.item()
                _, predicted = torch.max(outputs.data, 1)
                test_total += labels.size(0)
                test_correct += (predicted == labels).sum().item()
        
        test_accuracy = 100 * test_correct / test_total
        print(f'测试准确率: {test_accuracy:.2f}%')
        return test_accuracy
    
    print("\n评估加载的模型状态字典:")
    evaluate_loaded_model(loaded_model)
    
    print("\n评估加载的整个模型:")
    evaluate_loaded_model(entire_loaded_model)

# ------------------------------
# 7. 模型部署示例 (TorchScript)
# ------------------------------
def model_deployment_example(model):
    """展示PyTorch模型部署功能 (TorchScript)"""
    print("\n=== 7. 模型部署示例 (TorchScript) ===")
    
    # 将模型转换为TorchScript
    print("\n将模型转换为TorchScript:")
    # 创建一个示例输入
    example_input = torch.randn(1, 1, 28, 28).to(device)
    
    # 使用trace转换模型
    traced_model = torch.jit.trace(model, example_input)
    print("模型已转换为TorchScript (trace)")
    
    # 保存TorchScript模型
    torch.jit.save(traced_model, 'traced_model.pt')
    print("TorchScript模型已保存为'traced_model.pt'")
    
    # 加载TorchScript模型
    loaded_traced_model = torch.jit.load('traced_model.pt')
    loaded_traced_model = loaded_traced_model.to(device)
    loaded_traced_model.eval()
    print("TorchScript模型已加载")
    
    # 测试加载的TorchScript模型
    with torch.no_grad():
        output = loaded_traced_model(example_input)
        print(f"TorchScript模型输出形状: {output.shape}")
    
    # 比较原始模型和TorchScript模型的输出
    model.eval()
    with torch.no_grad():
        original_output = model(example_input)
        traced_output = traced_model(example_input)
        
        # 检查输出是否接近
        is_close = torch.allclose(original_output, traced_output, atol=1e-6)
        print(f"原始模型和TorchScript模型输出是否接近: {is_close}")

# ------------------------------
# 8. 完整应用示例：MNIST手写数字识别
# ------------------------------
def mnist_classification_demo():
    """完整的MNIST手写数字识别应用示例"""
    print("\n=== 8. 完整应用示例：MNIST手写数字识别 ===")
    
    # 1. 加载和预处理数据
    print("\n1. 加载和预处理数据...")
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.1307,), (0.3081,))
    ])
    
    train_dataset = torchvision.datasets.MNIST(root='./data', train=True, download=True, transform=transform)
    test_dataset = torchvision.datasets.MNIST(root='./data', train=False, download=True, transform=transform)
    
    batch_size = 64
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=2)
    test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False, num_workers=2)
    
    # 2. 定义模型
    print("\n2. 定义模型...")
    class MNISTNet(nn.Module):
        def __init__(self):
            super(MNISTNet, self).__init__()
            # CNN特征提取部分
            self.conv1 = nn.Conv2d(1, 32, kernel_size=3, stride=1, padding=1)
            self.bn1 = nn.BatchNorm2d(32)
            self.conv2 = nn.Conv2d(32, 64, kernel_size=3, stride=1, padding=1)
            self.bn2 = nn.BatchNorm2d(64)
            self.pool = nn.MaxPool2d(kernel_size=2, stride=2)
            
            # 全连接分类部分
            self.fc1 = nn.Linear(64 * 7 * 7, 128)
            self.dropout = nn.Dropout(0.5)
            self.fc2 = nn.Linear(128, 10)
        
        def forward(self, x):
            # CNN特征提取
            x = self.pool(F.relu(self.bn1(self.conv1(x))))
            x = self.pool(F.relu(self.bn2(self.conv2(x))))
            
            # 展平特征图
            x = x.view(-1, 64 * 7 * 7)
            
            # 全连接分类
            x = F.relu(self.fc1(x))
            x = self.dropout(x)
            x = self.fc2(x)
            
            return x
    
    model = MNISTNet()
    model = model.to(device)
    print(model)
    
    # 3. 定义损失函数和优化器
    print("\n3. 定义损失函数和优化器...")
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', factor=0.1, patience=3)
    
    # 4. 训练模型
    print("\n4. 训练模型...")
    epochs = 5
    best_val_acc = 0.0
    
    for epoch in range(epochs):
        # 训练阶段
        model.train()
        train_loss = 0.0
        train_correct = 0
        train_total = 0
        
        for batch_idx, (inputs, labels) in enumerate(train_loader):
            inputs, labels = inputs.to(device), labels.to(device)
            
            # 清零梯度
            optimizer.zero_grad()
            
            # 前向传播
            outputs = model(inputs)
            
            # 计算损失
            loss = criterion(outputs, labels)
            
            # 反向传播和优化
            loss.backward()
            optimizer.step()
            
            # 统计
            train_loss += loss.item()
            _, predicted = torch.max(outputs.data, 1)
            train_total += labels.size(0)
            train_correct += (predicted == labels).sum().item()
        
        # 计算训练集的准确率
        train_acc = 100 * train_correct / train_total
        
        # 评估阶段
        model.eval()
        val_loss = 0.0
        val_correct = 0
        val_total = 0
        
        with torch.no_grad():
            for inputs, labels in test_loader:
                inputs, labels = inputs.to(device), labels.to(device)
                outputs = model(inputs)
                loss = criterion(outputs, labels)
                
                val_loss += loss.item()
                _, predicted = torch.max(outputs.data, 1)
                val_total += labels.size(0)
                val_correct += (predicted == labels).sum().item()
        
        # 计算验证集的准确率
        val_acc = 100 * val_correct / val_total
        
        # 更新学习率
        scheduler.step(val_loss)
        
        # 保存最佳模型
        if val_acc > best_val_acc:
            best_val_acc = val_acc
            torch.save(model.state_dict(), 'best_mnist_model.pth')
            print(f"新的最佳模型已保存! 验证准确率: {best_val_acc:.2f}%")
        
        print(f'Epoch [{epoch+1}/{epochs}], 训练损失: {train_loss/len(train_loader):.4f}, ' \
              f'训练准确率: {train_acc:.2f}%, 验证损失: {val_loss/len(test_loader):.4f}, ' \
              f'验证准确率: {val_acc:.2f}%')
    
    print(f"训练完成! 最佳验证准确率: {best_val_acc:.2f}%")
    
    # 5. 加载最佳模型并进行预测
    print("\n5. 加载最佳模型并进行预测...")
    best_model = MNISTNet()
    best_model.load_state_dict(torch.load('best_mnist_model.pth'))
    best_model = best_model.to(device)
    best_model.eval()
    
    # 预测并可视化结果
    def visualize_predictions(model, test_loader, num_samples=6):
        model.eval()
        dataiter = iter(test_loader)
        images, labels = next(dataiter)
        
        # 只使用前几个样本
        images, labels = images[:num_samples].to(device), labels[:num_samples].to(device)
        
        # 进行预测
        with torch.no_grad():
            outputs = model(images)
            _, predicted = torch.max(outputs, 1)
        
        # 可视化结果
        fig = plt.figure(figsize=(12, 5))
        for i in range(num_samples):
            ax = fig.add_subplot(2, 3, i+1, xticks=[], yticks=[])
            ax.imshow(images[i].cpu().numpy().squeeze(), cmap='gray')
            ax.set_title(f"预测: {predicted[i].item()}\n真实: {labels[i].item()}", color="green" if predicted[i] == labels[i] else "red")
        plt.tight_layout()
        plt.savefig('mnist_predictions.png')
        print("预测结果已保存为'mnist_predictions.png'")
    
    visualize_predictions(best_model, test_loader)
    
    # 6. 模型导出为TorchScript
    print("\n6. 模型导出为TorchScript...")
    example_input = torch.randn(1, 1, 28, 28).to(device)
    traced_model = torch.jit.trace(best_model, example_input)
    torch.jit.save(traced_model, 'mnist_model.pt')
    print("模型已导出为TorchScript格式: 'mnist_model.pt'")
    
    return best_model

# ------------------------------
# 主函数
# ------------------------------
def main():
    """PyTorch基础示例主函数"""
    print("=== PyTorch框架基础示例 ===")
    print(f"PyTorch版本: {torch.__version__}")
    print(f"CUDA可用: {torch.cuda.is_available()}")
    
    # 1. 张量操作基础
    tensor_basics()
    
    # 2. 自动微分示例
    autograd_example()
    
    # 3. 神经网络模块
    neural_network_example()
    
    # 4. 数据加载与处理
    data_processing_example()
    
    # 5. 模型训练与评估
    model = train_model()
    
    # 6. 模型保存与加载
    model_save_load_example(model)
    
    # 7. 模型部署示例
    model_deployment_example(model)
    
    # 8. 完整应用示例：MNIST手写数字识别
    mnist_classification_demo()
    
    print("\n=== PyTorch框架基础示例已完成 ===")

if __name__ == "__main__":
    main()