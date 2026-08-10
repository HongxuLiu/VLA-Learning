---
aliases: [DiT, Diffusion Transformer]
tags: [paper, diffusion, backbone]
created: 2026-08-10
status: 精读中(读到 3.2 上半场 patchify,adaLN-Zero 未读)
---

# DiT — Scalable Diffusion Models with Transformers

> Peebles & Xie, 2023 · [arXiv 2212.09748](https://arxiv.org/abs/2212.09748)
> 读法:第一遍只读图/架构/实验,推导跳过。对照 [[Diffusion_Intuition]] 八站寻宝。

## 一句话定位

把扩散模型的去噪骨干从卷积 U-Net 换成 Transformer,并证明"算力越大 → FID 越低"这条 scaling 曲线成立。**主流 WAM(视频扩散类)的骨干就是它。**

## 已读部分

### Abstract

1. 扩散玩法不变(加噪造题、猜噪声、小步采样),只换"做题的网络":U-Net → Transformer。
2. 在 **latent** 上做扩散、对 **latent patch** 操作(latent = VAE 压出的 32×32×4 精华小图)。
3. 用 **Gflops(前向计算量)** 而非参数量度量复杂度,发现算力↑ 则 FID↓ 一致成立。
4. DiT-XL/2 在 ImageNet 256×256 达 FID 2.27,超此前所有扩散模型。

> 🏷️ U-Net:DDPM 时代默认去噪网络,沙漏形卷积网络。本文立场:**它没那么特殊**。
> 🏷️ FID:生成分布与真实分布的距离,**越低越好**。

### Section 1 Introduction(三幕故事)

1. Transformer 收编各领域,但图像生成是钉子户——扩散一直用卷积 U-Net。
2. 钉子户地位可能只是**惯性**:DDPM 当年从更早工作继承 U-Net,没人验证过"扩散必须用它"。
3. 宣言:U-Net 的归纳偏置 "not crucial",换标准 Transformer 照样行,还白送 scaling。

**对称记忆:DiT 之于 U-Net = ViT 之于 CNN**,同一剧本重演(扔掉归纳偏置,靠大数据+大模型硬学,换来可扩展性)。

**⚠️ 严谨性辨析(重要思维习惯)**:论文证明的是"不用 U-Net 也行、Transformer 能 scale",**没有**证明"U-Net 不能 scale"(未做同规模对比)。读论文别把"A 能行"听成"B 不行"。

### Section 3.1 前向加噪闭式公式(销账:笔记里原来的 ⏳ 待补)

$$x_t = \sqrt{\bar\alpha_t}\, x_0 + \sqrt{1-\bar\alpha_t}\, \varepsilon$$

- $\bar\alpha_t$ = **信号存活率**:t=0 时≈1,t=1000 时≈0,单调下降。
- 下降曲线由**日程表(noise schedule)**规定 —— 一张训练前定死的表(t = 行号,查表得存活率)。所以前向"不用学"。线性 vs 余弦见下方 Improved DDPM。
- 取平方根是为让混合图能量恒定(不越混越亮/暗)。
- **杀手锏:一步直达。** 要第 737 步噪图,不必真加 737 次噪,查表一次混合即得。
- **没有它训练就瘫痪**:造题成本 = t均值(~500) × batch(256) × 总步数 → 一个 batch 光造题 12.5 万次加噪,还没开始做题算力就烧光了。
- 为何成立:高斯噪声可合并——737 次小加噪 ≡ 一次大混合。

### Section 3.2(上)Patchify

- 输入 latent 32×32×4 → 切 p×p → 展平线性投影成 token → 加 sin-cos 位置编码 → 喂 Transformer。
- 与 ViT 差别:切的是 **latent 不是原图**;**没有 [CLS]**(不做分类)。
- **p 是新旋钮**,p ∈ {8,4,2},token 数 = (32/p)²= {16, 64, 256}。
- **命名解码:DiT-XL/2 = XL 尺寸档 + patch 边长 2**(斜杠不是除法)。
- **全文第一个反直觉证据**:p 从 8→2,token 数 ×16、Gflops 暴涨,**参数量几乎不变**,而质量大幅提升 ⇒ **"参数量"这把尺子失灵**,这是作者坚持用 Gflops 的第一发子弹。

## ⏭️ 未读(下次从这继续)

- **Section 3.2 下半场:adaLN-Zero(今天唯一的硬骨头)** —— 条件(t 和类别标签)如何注入网络。论文比较四种方案:in-context / cross-attention / adaLN / adaLN-Zero,adaLN-Zero 胜出。是 DiT 的核心创新点之一。
- Section 5 实验与 scaling 图(Gflops vs FID)。读到实验节时需要现场补讲 **CFG(classifier-free guidance)**,因为 FID 2.27 是开着 cfg 跑出来的。

## 三个寻宝问题(带着读,读完自答)

1. ✅ DiT 的输入是什么?切 patch 切的是什么?→ **latent(VAE 精华小图),不是原图**。理由:自注意力代价随序列长度平方涨,原图切 patch 序列太长算不起。**"在小空间里做事"是视频世界模型能活着的前提。**
2. ⏳ t 和类别标签怎么进入网络?三种(四种)方案哪种赢?→ 待读 3.2 下半场。
3. ⏳ 凭什么说这个骨干值得无限加大?→ 待读第 5 节 scaling 曲线。

## 相关概念

- [[Diffusion_Intuition]] — 八站主线与黑白微型世界证明,本文 3.1 是其精确化。
- [[01_ViT]] — DiT 的直系祖先,patchify 与 Transformer 块几乎照搬。
- [[Embedding]] — 位置编码;t 的注入也是同源思想(升级版见 adaLN)。
