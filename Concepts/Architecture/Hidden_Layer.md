---
aliases: [Hidden Layer, 隐藏层]
tags: [concept, architecture]
created: 2026-02-26
---

# 隐藏层与神经元 (Hidden Layer & Neuron)

## 一句话解释
> 隐藏层是输入层和输出层之间的计算层，每个神经元执行线性变换 + 非线性激活，逐层提取越来越抽象的特征。

## 直觉理解
> 把神经网络想象成一个工厂流水线：输入层是原材料，输出层是成品，隐藏层就是中间的加工车间。每个神经元是一个工人，接收上一层的半成品，加权组合后通过激活函数决定"是否传递信号"。层数越深，提取的特征越抽象（边缘 → 纹理 → 部件 → 物体）。

## 数学定义

**单个神经元**：
$$z = \sum_{i=1}^{n} w_i x_i + b = \mathbf{w}^T \mathbf{x} + b$$
$$a = \sigma(z)$$

其中 $\mathbf{w}$ 是权重，$b$ 是偏置，$\sigma$ 是激活函数。

**隐藏层（矩阵形式）**：
$$\mathbf{h} = \sigma(\mathbf{W}\mathbf{x} + \mathbf{b})$$

其中 $\mathbf{W} \in \mathbb{R}^{d_{\text{out}} \times d_{\text{in}}}$，一次计算整层所有神经元。

**为什么叫 "hidden"**：训练时我们只能直接观察输入和输出，中间层的值在外部不可见，是网络自己学到的内部表征。

## 在 VLA 中的作用
- **用在哪里**：Transformer 的 FFN 层本质就是两层隐藏层；MLP Head 用于最终输出
- **为什么重要**：FFN 中的隐藏层是 Transformer 存储知识的主要位置，隐藏维度 (hidden_size) 直接决定模型容量
- **哪些模型用了它**：所有基于 Transformer 的模型 — [[01_ViT]], [[02_CLIP]], [[05_LLaMA2]]

## 代码片段
```python
import torch.nn as nn

# 单个隐藏层
linear = nn.Linear(in_features=768, out_features=3072)  # 权重矩阵 W + 偏置 b
activation = nn.GELU()

# Transformer FFN 典型结构：expand → activate → project
ffn = nn.Sequential(
    nn.Linear(768, 3072),   # hidden_size → 4 * hidden_size
    nn.GELU(),
    nn.Linear(3072, 768),   # 4 * hidden_size → hidden_size
)
```

## 相关概念
- [[Activation_Functions]] — 神经元的非线性部分，决定信号如何传递
- [[01_ViT]] — ViT 中 hidden_size=768/1024，FFN 内部扩展到 4 倍
