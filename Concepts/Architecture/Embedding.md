---
aliases: [Embedding, Position Embedding, Positional Encoding, 嵌入]
tags: [concept, architecture]
created: 2026-02-26
---

# 嵌入 (Embedding & Position Embedding)

## 一句话解释
> Embedding 将离散或非结构化输入映射为连续向量，使模型能在语义空间中计算相似度；Position Embedding 额外编码序列中的位置信息，弥补 Transformer 天然缺失的顺序感知。

## 直觉理解
> **Embedding** 像给每个 token 分配一个"坐标"：语义相近的 token 在高维空间中距离近。"猫"和"狗"的 embedding 比"猫"和"汽车"更靠近。
>
> **Position Embedding** 像给排队的人发号码牌：Transformer 的 attention 天然不区分顺序（把输入打乱结果一样），position embedding 告诉模型"你是第几个"。对 ViT 来说，就是告诉模型每个 patch 在图像中的空间位置。

## 数学定义

**Token/Patch Embedding**：
$$\mathbf{e}_i = \mathbf{x}_i \mathbf{E}, \quad \mathbf{E} \in \mathbb{R}^{d_{\text{patch}} \times D}$$
将展平的 patch $\mathbf{x}_i \in \mathbb{R}^{P^2 \cdot C}$ 线性投影为 $D$ 维向量。

**Position Embedding**：
$$\mathbf{z}_i = \mathbf{e}_i + \mathbf{p}_i, \quad \mathbf{p}_i \in \mathbb{R}^{D}$$

两种主流方案：
| 方案 | 方式 | 代表模型 |
|------|------|---------|
| **Learnable** | $\mathbf{p}_i$ 作为可学习参数，随训练更新 | ViT, BERT |
| **Sinusoidal (fixed)** | 用不同频率的 sin/cos 函数生成 | 原始 Transformer |

$$\text{PE}(pos, 2k) = \sin\left(\frac{pos}{10000^{2k/D}}\right), \quad \text{PE}(pos, 2k+1) = \cos\left(\frac{pos}{10000^{2k/D}}\right)$$

## 为什么 Position Embedding 必不可少

Self-attention 的计算是 **排列不变 (permutation invariant)** 的：
$$\text{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \text{softmax}\left(\frac{\mathbf{Q}\mathbf{K}^T}{\sqrt{d_k}}\right)\mathbf{V}$$

打乱输入 token 的顺序，attention 输出只是跟着重排，模型无法区分不同排列。position embedding 打破了这种对称性，让模型感知 "谁在前谁在后" 或 "谁在左上谁在右下"。

## 在 VLA 中的作用
- **用在哪里**：几乎所有 Transformer-based 模型的输入层 — 视觉 patch embedding、文本 token embedding、动作 token embedding
- **为什么重要**：embedding 质量直接决定模型对输入的理解能力；position embedding 对空间敏感的机器人任务尤其关键（抓取位置、物体方位）
- **哪些模型用了它**：[[01_ViT]] (learnable 1D), [[02_CLIP]] (learnable), [[05_LLaMA2]] (RoPE 旋转位置编码)

## 代码片段
```python
import torch
import torch.nn as nn

# Patch Embedding (ViT style) — 等价于大 kernel 卷积
patch_embed = nn.Conv2d(3, 768, kernel_size=16, stride=16)  # (B,3,224,224) → (B,768,14,14)
# 展平为序列: (B, 768, 14, 14) → (B, 196, 768)

# Learnable Position Embedding
num_patches = 196  # 14 * 14
pos_embed = nn.Parameter(torch.randn(1, num_patches + 1, 768))  # +1 for [CLS]

# 组合
# z = patch_tokens + pos_embed
```

## 相关概念
- [[01_ViT]] — ViT 使用 learnable 1D position embedding，实验表明 2D 无显著优势
- [[Hidden_Layer]] — embedding 后的向量进入隐藏层做特征变换
- [[Activation_Functions]] — 隐藏层中非线性激活让 embedding 空间的表征更丰富
