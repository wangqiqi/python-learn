# 03-PyTorch框架基础

## 🎉 欢迎来到PyTorch的世界！

如果说TensorFlow是深度学习领域的"老大哥"，那么PyTorch就是近年来异军突起的"后起之秀"。由Facebook的AI研究团队开发的PyTorch，凭借其简洁的API设计、动态计算图的灵活性以及对科研人员的友好性，已经成为越来越多深度学习研究者和工程师的首选工具。今天，让我们一起走进PyTorch的世界，探索它的强大功能！

## 🧩 PyTorch是什么？

PyTorch是一个**开源的深度学习框架**，它提供了丰富的工具和库，用于构建和训练各种深度学习模型。PyTorch的核心是基于Python的科学计算库，它提供了类似于NumPy的张量计算功能，但增加了GPU加速支持和自动微分功能，使其特别适合深度学习研究和开发。

### PyTorch的主要特点

- **动态计算图**：PyTorch使用动态计算图（也称为"即时执行"或"eager execution"），这使得调试和原型设计更加直观和灵活。
- **Python化的API**：PyTorch的API设计与Python语言风格高度一致，学习曲线相对平缓，对Python用户非常友好。
- **强大的GPU加速**：PyTorch提供了简单的接口来使用GPU加速计算，可以轻松地在CPU和GPU之间切换。
- **自动微分系统**：PyTorch的自动微分系统（autograd）使梯度计算变得简单，极大地简化了神经网络的训练过程。
- **丰富的生态系统**：PyTorch拥有丰富的第三方库和工具，如TorchVision、TorchText、TorchAudio等，覆盖了计算机视觉、自然语言处理、语音处理等多个领域。
- **活跃的社区**：PyTorch拥有一个充满活力的社区，提供了大量的教程、示例和支持。

## 📚 PyTorch基础概念

在开始使用PyTorch之前，让我们先了解一些核心概念。

### 1. 张量(Tensor)：PyTorch的基本数据单元

张量是PyTorch中最基本的数据结构，可以看作是**多维数组**。PyTorch的张量与NumPy的ndarray类似，但增加了GPU支持和自动微分功能。

**张量的类型和创建方法：**
- **标量(0维张量)**：单个数值
- **向量(1维张量)**：一维数组
- **矩阵(2维张量)**：二维数组
- **高阶张量**：三维及以上的数组

```python
import torch
import numpy as np

# 创建张量
# 从Python列表创建
tensor1 = torch.tensor([1, 2, 3])
print("从列表创建的张量:", tensor1)

# 从NumPy数组创建
numpy_array = np.array([[1, 2], [3, 4]])
tensor2 = torch.from_numpy(numpy_array)
print("从NumPy数组创建的张量:", tensor2)

# 创建特殊张量
zeros = torch.zeros((2, 3))  # 全0张量
ones = torch.ones((2, 3))    # 全1张量
randn = torch.randn((3, 3))  # 标准正态分布随机张量
rand = torch.rand((3, 3))    # [0, 1)均匀分布随机张量
arange = torch.arange(0, 10, 2)  # 等差数列张量
print("全0张量:", zeros)
print("全1张量:", ones)
print("随机张量:", randn)
```

### 2. 张量的基本操作

PyTorch提供了丰富的张量操作，包括算术运算、矩阵运算、形状操作等。

```python
# 张量运算
a = torch.tensor([1, 2, 3])
b = torch.tensor([4, 5, 6])

# 算术运算
add = a + b  # 加法
sub = a - b  # 减法
mul = a * b  # 乘法（对应元素相乘）
div = a / b  # 除法

print("加法结果:", add)
print("减法结果:", sub)
print("乘法结果:", mul)
print("除法结果:", div)

# 矩阵运算
mat_a = torch.randn((3, 4))
mat_b = torch.randn((4, 2))
mat_product = torch.matmul(mat_a, mat_b)  # 矩阵乘法
print("矩阵乘法结果形状:", mat_product.shape)

# 形状操作
tensor = torch.randn((2, 3, 4))
reshaped = tensor.reshape(2, 12)  # 形状变换
flattened = tensor.flatten()      # 展平张量
transposed = tensor.transpose(1, 2)  # 维度转置

print("原始形状:", tensor.shape)
print("重塑后形状:", reshaped.shape)
print("展平后形状:", flattened.shape)
print("转置后形状:", transposed.shape)

# 索引和切片
tensor = torch.randn((5, 5))
print("第一行:", tensor[0])
print("第一列:", tensor[:, 0])
print("子矩阵:", tensor[1:4, 1:4])
```

### 3. GPU加速

PyTorch提供了简单的接口来使用GPU加速计算。我们可以轻松地将张量在CPU和GPU之间移动。

```python
# 检查是否有可用的GPU
if torch.cuda.is_available():
    device = torch.device("cuda")
    print("GPU可用")
else:
    device = torch.device("cpu")
    print("使用CPU")

# 创建张量并移动到设备上
tensor = torch.randn((1000, 1000))
tensor_gpu = tensor.to(device)

# 直接在GPU上创建张量
tensor_gpu2 = torch.randn((1000, 1000), device=device)

# 从GPU移回CPU
tensor_cpu = tensor_gpu.to("cpu")
```

### 4. 自动微分(Autograd)

PyTorch的自动微分系统是其最强大的功能之一，它可以自动计算张量操作的梯度。这对于训练神经网络至关重要。

```python
# 创建需要计算梯度的张量
tensor = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)
print("初始张量:", tensor)

# 执行操作
y = tensor * 2
y = y.mean()
print("计算结果:", y)

# 反向传播计算梯度
y.backward()

# 查看梯度
print("梯度:", tensor.grad)

# 禁用梯度计算
with torch.no_grad():
    z = tensor * 2
    print("禁用梯度计算后的结果:", z)
    # z.backward()  # 这会报错，因为在no_grad上下文中

# 停止张量的梯度跟踪
tensor_detached = tensor.detach()
print("分离后的张量requires_grad:", tensor_detached.requires_grad)
```

## 🚀 PyTorch神经网络模块

PyTorch提供了`torch.nn`模块，用于构建神经网络。这个模块包含了各种预定义的层、激活函数、损失函数等。

### 1. 神经网络的基本组件

**层(Layer)**：神经网络的基本构建块，用于执行特定的变换。
**激活函数(Activation Function)**：引入非线性，使网络能够学习复杂的模式。
**损失函数(Loss Function)**：用于衡量模型预测与真实值之间的差异。
**优化器(Optimizer)**：用于根据损失函数的梯度更新模型参数。

### 2. 使用nn.Module构建模型

在PyTorch中，我们通常通过继承`nn.Module`类来定义自己的神经网络模型。

```python
import torch.nn as nn
import torch.nn.functional as F

# 定义一个简单的神经网络类
class SimpleNet(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super(SimpleNet, self).__init__()
        # 定义网络层
        self.fc1 = nn.Linear(input_size, hidden_size)  # 全连接层1
        self.fc2 = nn.Linear(hidden_size, output_size)  # 全连接层2
        self.dropout = nn.Dropout(0.2)  # Dropout层，用于防止过拟合
    
    def forward(self, x):
        # 定义前向传播
        x = F.relu(self.fc1(x))  # 应用ReLU激活函数
        x = self.dropout(x)      # 应用Dropout
        x = self.fc2(x)          # 输出层
        return x

# 创建模型实例
model = SimpleNet(input_size=784, hidden_size=128, output_size=10)
print(model)

# 查看模型参数
for name, param in model.named_parameters():
    print(f"参数名: {name}, 形状: {param.shape}")
```

### 3. 常见的神经网络层

PyTorch提供了各种预定义的神经网络层，适用于不同的任务。

**全连接层(Linear)**：最基本的神经网络层，将输入的每个神经元与输出的每个神经元连接。
```python
fc = nn.Linear(in_features=10, out_features=5)
```

**卷积层(Conv2d)**：主要用于图像处理任务，提取局部特征。
```python
conv = nn.Conv2d(in_channels=3, out_channels=32, kernel_size=3, stride=1, padding=1)
```

**池化层(MaxPool2d/AvgPool2d)**：用于降低特征图的空间维度，减少计算量和参数数量。
```python
max_pool = nn.MaxPool2d(kernel_size=2, stride=2)
avg_pool = nn.AvgPool2d(kernel_size=2, stride=2)
```

**循环神经网络层(RNN/LSTM/GRU)**：主要用于处理序列数据。
```python
rnn = nn.RNN(input_size=10, hidden_size=20, num_layers=2, batch_first=True)
lstm = nn.LSTM(input_size=10, hidden_size=20, num_layers=2, batch_first=True)
```

**Dropout层**：用于防止过拟合，在训练过程中随机将部分神经元的输出置为0。
```python
dropout = nn.Dropout(p=0.5)
```

**Batch Normalization层**：用于加速训练和提高模型稳定性。
```python
bn = nn.BatchNorm2d(num_features=32)
```

### 4. 激活函数

激活函数引入非线性，使神经网络能够学习复杂的函数关系。

```python
# 在模块中使用预定义的激活函数层
model = nn.Sequential(
    nn.Linear(10, 5),
    nn.ReLU(),
    nn.Linear(5, 2)
)

# 使用functional中的激活函数
x = torch.randn(1, 10)
x = F.relu(x)
x = F.sigmoid(x)
x = F.tanh(x)
x = F.softmax(x, dim=1)
```

## 📊 PyTorch数据处理

PyTorch提供了`torch.utils.data`模块，用于数据加载和处理。同时，对于计算机视觉任务，还有`torchvision`库提供了常用的数据集和数据变换。

### 1. Dataset和DataLoader

`Dataset`类用于表示数据集，`DataLoader`类用于批量加载数据。

```python
from torch.utils.data import Dataset, DataLoader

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

# 创建数据集实例
dataset = CustomDataset(data=x_train, labels=y_train)

# 创建DataLoader
dataloader = DataLoader(dataset, batch_size=64, shuffle=True, num_workers=4)

# 使用DataLoader迭代数据
for batch_idx, (data, labels) in enumerate(dataloader):
    # 在这里进行训练步骤
    print(f"批次 {batch_idx+1}, 数据形状: {data.shape}, 标签形状: {labels.shape}")
    # 只打印一个批次的信息
    break
```

### 2. 使用TorchVision进行图像处理

`torchvision`库提供了常用的数据集、预定义的图像变换和预训练模型。

```python
import torchvision
import torchvision.transforms as transforms

# 定义数据变换
transform = transforms.Compose([
    transforms.Resize((224, 224)),  # 调整大小
    transforms.RandomHorizontalFlip(),  # 随机水平翻转
    transforms.ToTensor(),  # 转换为张量
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])  # 标准化
])

# 加载CIFAR-10数据集
train_dataset = torchvision.datasets.CIFAR10(root='./data', train=True, download=True, transform=transform)
test_dataset = torchvision.datasets.CIFAR10(root='./data', train=False, download=True, transform=transform)

# 创建DataLoader
train_loader = DataLoader(train_dataset, batch_size=64, shuffle=True, num_workers=4)
test_loader = DataLoader(test_dataset, batch_size=64, shuffle=False, num_workers=4)

# 查看数据集信息
print(f"训练集大小: {len(train_dataset)}")
print(f"测试集大小: {len(test_dataset)}")
print(f"类别数: {len(train_dataset.classes)}")
print(f"类别名称: {train_dataset.classes}")

# 可视化一些样本
import matplotlib.pyplot as plt

def imshow(img):
    img = img / 2 + 0.5  # 反标准化
    npimg = img.numpy()
    plt.imshow(np.transpose(npimg, (1, 2, 0)))
    plt.show()

# 获取一个批次的数据
dataiter = iter(train_loader)
images, labels = next(dataiter)

# 显示图像\imshow(torchvision.utils.make_grid(images))
print(' '.join(f'{train_dataset.classes[labels[j]]:5s}' for j in range(4)))
```

## 🏋️‍♂️ PyTorch模型训练与评估

现在，让我们了解如何使用PyTorch训练和评估神经网络模型。

### 1. 模型训练流程

PyTorch的模型训练流程通常包括以下步骤：
1. 定义模型
2. 定义损失函数和优化器
3. 训练循环（前向传播、计算损失、反向传播、更新参数）
4. 评估模型

```python
import torch.optim as optim

# 1. 定义模型
model = SimpleNet(input_size=784, hidden_size=128, output_size=10)

# 将模型移动到设备上
model.to(device)

# 2. 定义损失函数和优化器
criterion = nn.CrossEntropyLoss()  # 交叉熵损失，适用于分类问题
optimizer = optim.Adam(model.parameters(), lr=0.001)  # Adam优化器

# 3. 训练循环
epochs = 5
for epoch in range(epochs):
    running_loss = 0.0
    correct = 0
    total = 0
    
    # 设置模型为训练模式
    model.train()
    
    for i, (inputs, labels) in enumerate(train_loader):
        # 将数据移动到设备上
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
    
    # 每个epoch结束后，在验证集上评估
    model.eval()  # 设置模型为评估模式
    val_loss = 0.0
    val_correct = 0
    val_total = 0
    
    with torch.no_grad():
        for inputs, labels in val_loader:
            inputs, labels = inputs.to(device), labels.to(device)
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            
            val_loss += loss.item()
            _, predicted = torch.max(outputs.data, 1)
            val_total += labels.size(0)
            val_correct += (predicted == labels).sum().item()
    
    print(f'Epoch [{epoch+1}/{epochs}], Validation Loss: {val_loss/len(val_loader):.4f}, Validation Accuracy: {100*val_correct/val_total:.2f}%')

print('训练完成!')
```

### 2. 模型评估

在训练完成后，我们需要在测试集上评估模型的性能。

```python
# 设置模型为评估模式
model.eval()

test_loss = 0.0
test_correct = 0
test_total = 0

with torch.no_grad():
    for inputs, labels in test_loader:
        inputs, labels = inputs.to(device), labels.to(device)
        outputs = model(inputs)
        loss = criterion(outputs, labels)
        
        test_loss += loss.item()
        _, predicted = torch.max(outputs.data, 1)
        test_total += labels.size(0)
        test_correct += (predicted == labels).sum().item()

print(f'Test Loss: {test_loss/len(test_loader):.4f}, Test Accuracy: {100*test_correct/test_total:.2f}%')

# 可视化一些预测结果
def visualize_predictions(model, test_loader, classes, device):
    model.eval()
    dataiter = iter(test_loader)
    images, labels = next(dataiter)
    
    # 选择前4张图像进行预测
    images, labels = images[:4].to(device), labels[:4].to(device)
    outputs = model(images)
    _, predicted = torch.max(outputs, 1)
    
    # 显示结果
    imshow(torchvision.utils.make_grid(images.cpu()))
    print('真实标签: ', ' '.join(f'{classes[labels[j]]:5s}' for j in range(4)))
    print('预测标签: ', ' '.join(f'{classes[predicted[j]]:5s}' for j in range(4)))

visualize_predictions(model, test_loader, classes, device)
```

### 3. 训练技巧与调优

**学习率调度器**：动态调整学习率，可以提高训练效率和模型性能。
```python
# 创建学习率调度器
scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=30, gamma=0.1)

# 在每个epoch结束后更新学习率
scheduler.step()
```

**早停策略**：当验证损失不再下降时停止训练，防止过拟合。
```python
# 简单的早停实现
best_val_loss = float('inf')
patience = 5
counter = 0

for epoch in range(max_epochs):
    # 训练代码...
    
    # 验证代码...
    
    # 检查是否需要早停
    if val_loss < best_val_loss:
        best_val_loss = val_loss
        counter = 0
        # 保存最佳模型
        torch.save(model.state_dict(), 'best_model.pth')
    else:
        counter += 1
        if counter >= patience:
            print("早停!")
            break
```

## 💾 模型保存与加载

在PyTorch中，我们可以保存和加载模型的状态字典或整个模型。

### 1. 保存和加载模型状态字典

状态字典是包含模型所有参数的字典，保存状态字典是推荐的模型保存方式，因为它更加灵活。

```python
# 保存模型状态字典
torch.save(model.state_dict(), 'model_state_dict.pth')

# 加载模型状态字典
model = SimpleNet(input_size=784, hidden_size=128, output_size=10)
model.load_state_dict(torch.load('model_state_dict.pth'))
model.to(device)
model.eval()  # 记得将模型设置为评估模式
```

### 2. 保存和加载整个模型

除了保存状态字典，我们还可以保存整个模型（包括模型结构和参数）。

```python
# 保存整个模型
torch.save(model, 'entire_model.pth')

# 加载整个模型
model = torch.load('entire_model.pth')
model.to(device)
model.eval()
```

### 3. 保存和加载检查点

在训练过程中，我们通常会保存检查点，包括模型状态字典、优化器状态、训练轮数等。

```python
# 保存检查点
checkpoint = {
    'epoch': epoch,
    'model_state_dict': model.state_dict(),
    'optimizer_state_dict': optimizer.state_dict(),
    'loss': loss,
    # 可以添加其他需要保存的信息
}
torch.save(checkpoint, 'checkpoint.pth')

# 加载检查点
checkpoint = torch.load('checkpoint.pth')
model.load_state_dict(checkpoint['model_state_dict'])
optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
start_epoch = checkpoint['epoch'] + 1
```

## 🚚 模型部署

训练好的模型需要部署到实际环境中才能发挥价值。PyTorch提供了多种部署选项。

### 1. TorchScript

TorchScript是PyTorch模型的中间表示格式，可以在非Python环境中运行。

```python
# 将模型转换为TorchScript
torch.jit.save(torch.jit.trace(model, torch.randn(1, 784, device=device)), 'model.pt')

# 加载TorchScript模型
loaded_model = torch.jit.load('model.pt')
loaded_model.to(device)
loaded_model.eval()
```

### 2. ONNX (Open Neural Network Exchange)

ONNX是一种开放的神经网络交换格式，允许模型在不同的框架之间转换。

```python
import torch.onnx

# 导出为ONNX格式
dummy_input = torch.randn(1, 784, device=device)
torch.onnx.export(model, dummy_input, "model.onnx", export_params=True,
                  opset_version=10, do_constant_folding=True,
                  input_names=['input'], output_names=['output'])
```

### 3. PyTorch Mobile

PyTorch Mobile允许我们在移动设备上运行PyTorch模型。

**主要特点**：
- 轻量级，适合移动设备
- 支持GPU加速
- 低延迟推理
- 支持Android和iOS平台

## 🎯 动手实践：MNIST手写数字识别

现在，让我们通过一个完整的例子来巩固所学的PyTorch知识。我们将使用PyTorch来构建一个神经网络，用于识别MNIST数据集中的手写数字。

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

# 1. 数据加载和预处理
transform = transforms.Compose([
    transforms.ToTensor(),  # 转换为张量
    transforms.Normalize((0.1307,), (0.3081,))  # 标准化，使用MNIST数据集的均值和标准差
])

# 加载MNIST数据集
train_dataset = torchvision.datasets.MNIST(root='./data', train=True, download=True, transform=transform)
test_dataset = torchvision.datasets.MNIST(root='./data', train=False, download=True, transform=transform)

# 创建DataLoader
batch_size = 64
train_loader = torch.utils.data.DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
test_loader = torch.utils.data.DataLoader(test_dataset, batch_size=batch_size, shuffle=False)

# 2. 定义模型
class Net(nn.Module):
    def __init__(self):
        super(Net, self).__init__()
        self.fc1 = nn.Linear(28 * 28, 128)  # 输入层到隐藏层1
        self.fc2 = nn.Linear(128, 64)       # 隐藏层1到隐藏层2
        self.fc3 = nn.Linear(64, 10)        # 隐藏层2到输出层
        self.dropout = nn.Dropout(0.2)      # Dropout层
    
    def forward(self, x):
        x = x.view(-1, 28 * 28)  # 展平图像，从[batch_size, 1, 28, 28]变为[batch_size, 28*28]
        x = F.relu(self.fc1(x))  # 隐藏层1，ReLU激活
        x = self.dropout(x)      # Dropout
        x = F.relu(self.fc2(x))  # 隐藏层2，ReLU激活
        x = self.fc3(x)          # 输出层
        return x

model = Net().to(device)
print(model)

# 3. 定义损失函数和优化器
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 4. 训练模型
epochs = 5
train_losses = []
train_accs = []

def train(model, device, train_loader, optimizer, criterion, epoch):
    model.train()
    train_loss = 0
    correct = 0
    total = 0
    
    for batch_idx, (data, target) in enumerate(train_loader):
        data, target = data.to(device), target.to(device)
        
        # 清零梯度
        optimizer.zero_grad()
        
        # 前向传播
        output = model(data)
        
        # 计算损失
        loss = criterion(output, target)
        
        # 反向传播
        loss.backward()
        
        # 更新参数
        optimizer.step()
        
        # 统计
        train_loss += loss.item()
        _, predicted = torch.max(output.data, 1)
        total += target.size(0)
        correct += (predicted == target).sum().item()
        
        if batch_idx % 100 == 0:
            print(f'Train Epoch: {epoch} [{batch_idx*len(data)}/{len(train_loader.dataset)} ({100.*batch_idx/len(train_loader):.0f}%)]\tLoss: {loss.item():.6f}')
    
    # 计算平均损失和准确率
    avg_loss = train_loss / len(train_loader)
    accuracy = 100. * correct / total
    
    train_losses.append(avg_loss)
    train_accs.append(accuracy)
    
    print(f'\nTrain set: Average loss: {avg_loss:.4f}, Accuracy: {correct}/{total} ({accuracy:.2f}%)\n')

# 5. 测试模型
def test(model, device, test_loader, criterion):
    model.eval()
    test_loss = 0
    correct = 0
    
    with torch.no_grad():
        for data, target in test_loader:
            data, target = data.to(device), target.to(device)
            output = model(data)
            test_loss += criterion(output, target).item()
            pred = output.argmax(dim=1, keepdim=True)
            correct += pred.eq(target.view_as(pred)).sum().item()
    
    test_loss /= len(test_loader)
    
    print(f'Test set: Average loss: {test_loss:.4f}, Accuracy: {correct}/{len(test_loader.dataset)} ({100.*correct/len(test_loader.dataset):.2f}%)\n')

# 6. 运行训练和测试
print("开始训练模型...")
for epoch in range(1, epochs + 1):
    train(model, device, train_loader, optimizer, criterion, epoch)
    test(model, device, test_loader, criterion)

# 7. 可视化训练过程
plt.figure(figsize=(12, 5))

# 绘制损失曲线
plt.subplot(1, 2, 1)
plt.plot(train_losses, label='训练损失')
plt.title('训练损失')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()
plt.grid(True)

# 绘制准确率曲线
plt.subplot(1, 2, 2)
plt.plot(train_accs, label='训练准确率')
plt.title('训练准确率')
plt.xlabel('Epoch')
plt.ylabel('Accuracy (%)')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

# 8. 可视化预测结果
def visualize_predictions(model, device, test_loader):
    model.eval()
    dataiter = iter(test_loader)
    images, labels = next(dataiter)
    
    # 只使用前6张图像进行预测
    images, labels = images[:6].to(device), labels[:6].to(device)
    outputs = model(images)
    _, predicted = torch.max(outputs, 1)
    
    # 显示图像和预测结果
    fig = plt.figure(figsize=(10, 4))
    for i in range(6):
        ax = fig.add_subplot(2, 3, i+1, xticks=[], yticks=[])
        ax.imshow(images[i].cpu().numpy().squeeze(), cmap='gray')
        ax.set_title(f"预测: {predicted[i].item()}\n真实: {labels[i].item()}")
    plt.tight_layout()
    plt.show()

visualize_predictions(model, device, test_loader)

# 9. 保存模型
torch.save(model.state_dict(), "mnist_model.pth")
print("模型已保存为'mnist_model.pth'")
```

## 💡 小结与思考

在这一章节中，我们学习了PyTorch框架的基础知识，包括：
- PyTorch的核心概念（张量、动态计算图、自动微分）
- 神经网络的构建和训练（nn.Module、损失函数、优化器）
- 数据处理（Dataset、DataLoader、TorchVision）
- 模型的保存、加载和部署
- 一个完整的MNIST手写数字识别示例

**思考与讨论：**
1. PyTorch和TensorFlow的主要区别是什么？它们各自的优势是什么？
2. 什么是动态计算图？它与静态计算图相比有什么优缺点？
3. PyTorch的自动微分系统是如何工作的？它为什么对深度学习如此重要？
4. 在PyTorch中，为什么在评估模型时需要设置`model.eval()`？它做了什么？
5. 模型保存和加载的几种方式各有什么优缺点？在什么场景下应该选择哪种方式？

## 📚 拓展阅读

- [PyTorch官方文档](https://pytorch.org/docs/stable/index.html)
- [PyTorch教程](https://pytorch.org/tutorials/)
- [深度学习框架PyTorch：入门与实践](https://github.com/chenyuntc/pytorch-book)
- [Dive into Deep Learning](https://d2l.ai/)（有PyTorch实现版本）
- [PyTorch: Zero to GANs](https://jovian.ai/learn/pytorch-zero-to-gans)

下一章，我们将学习常见的神经网络架构和深度学习应用，让我们继续探索深度学习的精彩世界！🚀