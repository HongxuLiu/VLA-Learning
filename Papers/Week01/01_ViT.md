---
aliases: [ViT]
tags: [paper, 基础, reading]
arxiv: "2010.11929"
year: 2020
venue: "ICLR 2021"
date_read: 2026-02-25
rating: 5/5
---

# An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale

> **一句话总结**：将图像切分为 patch 序列作为 token 输入标准 Transformer，证明了在大规模数据下 Vision Transformer 可以匹敌甚至超越 CNN，使 LLM 领域的 scaling law 在视觉领域同样适用。

## 📋 基本信息
| 项目 | 内容 |
|------|------|
| 作者 | Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov et al. |
| 机构 | Google Research, Brain Team |
| ArXiv | [2010.11929](https://arxiv.org/abs/2010.11929) |
| 代码 | [google-research/vision_transformer](https://github.com/google-research/vision_transformer) |
| 层级 | `基础` |
| 前置论文 | [[Transformer (Attention Is All You Need)]] |
| 后续论文 | [[02_CLIP]], [[03_DINOv2]], [[04_SigLIP]] |

## 🎯 核心贡献 (3 句话以内)
1. 提出将图像视为 patch 序列，直接用标准 Transformer encoder 处理视觉任务，无需 CNN 归纳偏置
2. 证明在足够大规模数据（JFT-300M）预训练下，ViT 超越当时最强 CNN（BiT/EfficientNet）
3. 打通了 NLP 和 CV 的架构统一之路，使 scaling law 在视觉领域同样成立

## 🏗️ 架构
### 输入 → 处理 → 输出
- **输入**：图像 $x \in \mathbb{R}^{H \times W \times C}$ 切分为 $N = HW/P^2$ 个 patch，每个 patch 大小 $P \times P$
- **骨干网络**：标准 Transformer Encoder（Multi-Head Self-Attention + FFN + LayerNorm）
- **输出**：[CLS] token 经 MLP Head 得到分类结果

### 关键设计选择
| 设计点 | 本文方案 | 为什么这样选 |
|--------|---------|-------------|
| 图像表示 | 切分为 16×16 patch → 线性投影为 embedding | 最小改动复用 NLP Transformer，patch = token |
| 位置编码 | 1D learnable positional embedding | 实验发现 2D 位置编码没有显著优势 |
| 分类方式 | 额外的 [CLS] token | 沿用 BERT 的设计 |
| 预训练策略 | 有监督大规模预训练 (JFT-300M) | 证明数据量是关键，克服缺少归纳偏置的问题 |

## 🔑 关键概念
- **Patch Embedding**：将图像 patch 展平后通过线性投影映射为 $D$ 维向量，等价于一个大 kernel 的卷积操作
- **Scaling Law in Vision**：与 LLM 类似，ViT 的性能随模型规模和数据量增大而持续提升，且未出现饱和
- **归纳偏置 (Inductive Bias)**：CNN 天然具有局部性和平移不变性；ViT 几乎没有这些偏置，完全依赖数据学习空间关系

## 📐 核心公式
$$z_0 = [x_{\text{class}}; \; x_p^1 E; \; x_p^2 E; \; \cdots; \; x_p^N E] + E_{\text{pos}}$$
$$z_\ell = \text{MSA}(\text{LN}(z_{\ell-1})) + z_{\ell-1}$$
$$z_\ell = \text{FFN}(\text{LN}(z_\ell)) + z_\ell$$
$$y = \text{MLP Head}(\text{LN}(z_L^0))$$
> 直觉解释：图像 patch 经过线性投影 $E$ 加上位置编码后，送入 $L$ 层标准 Transformer，最终取 [CLS] token 输出分类。

## 📊 关键实验结果
| 方法 | ImageNet Top-1 | 预训练数据 |
|------|------|------|
| ViT-H/14 (JFT) | **88.55%** | JFT-300M |
| BiT-L (ResNet152x4) | 87.54% | JFT-300M |
| ViT-L/16 (ImageNet-21k) | 85.30% | ImageNet-21k |
| ViT-L/16 (ImageNet-1k only) | ~76% | ImageNet-1k |

> 关键发现：在小数据集上 ViT 不如 CNN（缺少归纳偏置），但随数据规模增大优势显现。

## 🔗 与其他论文的关系
- **vs CNN (ResNet/EfficientNet)**：ViT 去掉了卷积归纳偏置，用 global attention 替代 local convolution，代价是需要更多数据
- **启发了 [[02_CLIP]]**：CLIP 使用 ViT 作为视觉编码器，结合文本对比学习
- **启发了 [[03_DINOv2]]**：DINOv2 使用 ViT 进行自监督视觉表征学习
- **启发了 [[04_SigLIP]]**：SigLIP 改进了 CLIP 中 ViT 的训练方式

## 💡 个人思考
### 对我的 VLA 项目有什么启发？
- ViT 是整个 VLA 架构的视觉基石 — RT-2、OpenVLA、π0 都使用 ViT 变体作为视觉编码器
- Patch embedding 的思想非常优雅：把图像变成 "视觉句子"，让 Transformer 统一处理多模态输入
- Scaling law 在视觉领域的验证，意味着 VLA 同样可以通过扩大数据和模型来持续提升
- 理解 ViT 的位置编码机制对后续理解 VLA 中如何编码空间信息很关键

### 2026-02-26 补充理解
- **Embedding 的本质**：embedding 不只是降维或编码，而是把离散/非结构化的输入（patch、word）映射到一个连续的语义空间，让"相似的东西靠得近"。ViT 的 patch embedding 就是让相似视觉内容在高维空间中聚集
- **Position Embedding 为什么必要**：Transformer 的 self-attention 本身是排列不变的（permutation invariant），不区分 token 顺序。position embedding 注入了空间位置信息，让模型知道每个 patch "在图像的哪里"。没有它，模型会把打乱顺序的 patch 当成同一张图
- **Transformer → ViT 的关系**：ViT 的核心洞察是 Transformer 本身并不关心输入是什么模态，它只处理一组向量序列。ViT 做的唯一改动就是把图像 patch 变成向量序列，其余完全复用 NLP Transformer — 这正是 "模态无关架构" 的起点
- **非线性的深层意义**：FFN 中的 GELU 激活不只是 "加个非线性"，它使得网络能在高维空间中构造复杂的决策边界。如果没有非线性，无论堆多少层 Transformer，整个网络都只能做线性变换，表达能力和单层线性层一样

## ❓ 未解决的疑问
- [ ] ViT 在机器人视觉中的 patch size 选择如何影响细粒度操作识别？
- [ ] 后续 VLA 模型是否都使用预训练 ViT 权重，还是从头训练？
