---
aliases: [Activation Function, 激活函数, ReLU, GELU]
tags: [concept, architecture]
created: 2026-02-26
---

# 激活函数 (Activation Functions)

## 一句话解释
> 激活函数为神经网络引入非线性，没有它，多层网络等价于单层线性变换。ReLU 简单高效但存在 "死亡神经元" 问题，GELU 是 Transformer 时代的默认选择。

## 直觉理解
> 激活函数像一个阀门：决定神经元的信号是通过、衰减还是截断。ReLU 是一个硬阀门（负数直接关闭），GELU 是一个软阀门（负数有小概率通过），更平滑的梯度让优化更稳定。

## 数学定义

**ReLU (Rectified Linear Unit)**：
$$\text{ReLU}(x) = \max(0, x)$$
- 正数原样通过，负数变为 0
- 导数：$x > 0$ 时为 1，$x \leq 0$ 时为 0

**GELU (Gaussian Error Linear Unit)**：
$$\text{GELU}(x) = x \cdot \Phi(x) = x \cdot \frac{1}{2}\left[1 + \text{erf}\left(\frac{x}{\sqrt{2}}\right)\right]$$
- 用高斯 CDF 加权输入，负值不完全截断而是平滑衰减
- 近似实现：$\text{GELU}(x) \approx 0.5x\left(1 + \tanh\left[\sqrt{2/\pi}(x + 0.044715x^3)\right]\right)$

## ReLU vs GELU 对比

| 特性 | ReLU | GELU |
|------|------|------|
| 计算开销 | 极低（一次比较） | 较高（需要 erf 或近似） |
| 梯度 | 不连续，$x=0$ 处不可导 | 处处光滑，梯度连续 |
| 死亡神经元 | 有（负值梯度永远为 0） | 无（负值仍有小梯度） |
| 适用场景 | CNN、轻量模型 | Transformer (GPT, BERT, ViT) |
| 输出范围 | $[0, +\infty)$ | $\approx [-0.17, +\infty)$ |

## 在 VLA 中的作用
- **用在哪里**：Transformer FFN 层的激活函数，ViT/LLaMA/CLIP 均使用 GELU 或其变体
- **为什么重要**：激活函数的选择直接影响训练稳定性和收敛速度；GELU 的平滑性对大模型训练尤其关键
- **哪些模型用了它**：[[01_ViT]] (GELU), [[05_LLaMA2]] (SwiGLU, GELU 变体), [[02_CLIP]] (QuickGELU)

## 代码片段
```python
import torch
import torch.nn as nn

# ReLU
relu = nn.ReLU()
out = relu(torch.tensor([-1.0, 0.0, 1.0]))  # [0, 0, 1]

# GELU
gelu = nn.GELU()
out = gelu(torch.tensor([-1.0, 0.0, 1.0]))  # [-0.1587, 0, 1.0]

# GELU 近似实现（GPT-2 用法）
def gelu_approx(x):
    return 0.5 * x * (1 + torch.tanh(
        (2 / torch.pi) ** 0.5 * (x + 0.044715 * x ** 3)
    ))
```

## 非线性的深层意义
> 如果去掉所有激活函数，无论堆多少层 Transformer，整个网络都退化为一个线性变换 $\mathbf{y} = \mathbf{W}_L \cdots \mathbf{W}_2 \mathbf{W}_1 \mathbf{x} = \mathbf{W}' \mathbf{x}$，表达能力和单层一样。非线性激活使得：
> 1. 网络能在 embedding 空间中构造**复杂的决策边界**（不只是超平面）
> 2. 每一层都能对上一层的特征做**非线性重组**，逐层提取更抽象的模式
> 3. FFN 中的 GELU 让 Transformer 不只是在做 token 之间的线性混合，而是能学到复杂的特征变换

## 相关概念
- [[Hidden_Layer]] — 激活函数作用在隐藏层每个神经元的输出上
- [[Embedding]] — 非线性激活让 embedding 空间的表征能力更丰富
- [[01_ViT]] — ViT FFN 使用 GELU 作为激活函数
