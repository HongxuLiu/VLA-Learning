# VLA Team Lead 学习计划 — Month 1-2 论文精读路线图

> **目标**：在 8 周内建立从基础视觉/语言模型到前沿 VLA 的完整知识体系，产出 Obsidian 论文知识图谱（≥40 篇核心论文）。
>
> **每日投入**：2 小时（1 小时精读 + 0.5 小时笔记整理 + 0.5 小时轻量动手复现）
>
> **参考综述**：
> - Kawaharazuka et al., *"Vision-Language-Action Models for Robotics: A Review Towards Real-World Applications"*, IEEE Access, 2025 → [vla-survey.github.io](https://vla-survey.github.io/)
> - Ma et al., *"A Survey on Vision-Language-Action Models for Embodied AI"*, arXiv 2405.14093, 2024（持续更新至 2026.02）
> - Chen et al., *"A Survey on VLA Models: An Action Tokenization Perspective"*, arXiv 2507.01925, 2025

---

## 论文列表总览

按**依赖关系**排列，分为 4 个层级：基础组件 → 策略方法 → VLA 核心 → 前沿进展。共 42 篇（2026-08-04 增补 #41–42）。

| 编号 | 层级 | 论文 | 年份 | 会议/期刊 | 关键词 |
|:---:|:---:|------|:---:|:---:|------|
| 1 | 基础 | ViT: An Image is Worth 16x16 Words | 2020 | ICLR 2021 | Vision Transformer 基础 |
| 2 | 基础 | CLIP: Learning Transferable Visual Models | 2021 | ICML 2021 | 视觉-语言对齐 |
| 3 | 基础 | DINOv2: Learning Robust Visual Features | 2023 | TMLR 2024 | 自监督视觉特征 |
| 4 | 基础 | SigLIP: Sigmoid Loss for Language Image Pre-Training | 2023 | ICCV 2023 | 高效对比学习 |
| 5 | 基础 | LLaMA 2: Open Foundation and Fine-Tuned Chat Models | 2023 | — | 开源 LLM 骨干 |
| 6 | 基础 | LLaVA: Visual Instruction Tuning | 2023 | NeurIPS 2023 | 视觉指令微调 |
| 7 | 基础 | PaliGemma: A Versatile 3B VLM for Transfer | 2024 | — | 轻量 VLM，π0 基座 |
| 8 | 基础 | DDPM: Denoising Diffusion Probabilistic Models | 2020 | NeurIPS 2020 | 扩散模型基础 |
| 9 | 基础 | Flow Matching for Generative Modeling | 2022 | ICLR 2023 | 流匹配基础 |
| 10 | 基础 | Transfusion: Predict the Next Token and Diffuse Images | 2024 | — | AR + Diffusion 混合，π0 架构基础 |
| 11 | 策略 | Behavior Transformers (BeT) | 2022 | NeurIPS 2022 | 多模态动作离散化 |
| 12 | 策略 | Diffusion Policy: Visuomotor Policy via Action Diffusion | 2023 | RSS 2023 | 扩散策略，动作序列预测 |
| 13 | 策略 | ACT: Learning Fine-Grained Bimanual Manipulation (ALOHA) | 2023 | RSS 2023 | Action Chunking，CVAE，双臂 |
| 14 | 策略 | ALOHA 2 / Mobile ALOHA | 2024 | CoRL 2024 | 低成本双臂遥操作 |
| 15 | VLA核心 | RT-1: Robotics Transformer for Real-World Control | 2022 | RSS 2023 | 第一个大规模机器人 Transformer |
| 16 | VLA核心 | RT-2: VLA Models Transfer Web Knowledge to Robotic Control | 2023 | — | VLM → VLA 范式开创 |
| 17 | VLA核心 | Open X-Embodiment (OXE) | 2023 | ICRA 2024 | 1M+ 轨迹，22 种机器人 |
| 18 | VLA核心 | Octo: An Open-Source Generalist Robot Policy | 2024 | ICRA 2024 | 开源通用策略，模块化设计 |
| 19 | VLA核心 | OpenVLA: An Open-Source Vision-Language-Action Model | 2024 | CoRL 2024 | 开源 7B VLA，LoRA 微调 |
| 20 | VLA核心 | π0: A Vision-Language-Action Flow Model | 2024 | RSS 2025 | 流匹配 + VLM，多平台通用 |
| 21 | 前沿 | CogACT: VLM + DiT Action Head | 2024 | — | VLM + 扩散 Transformer 动作头 |
| 22 | 前沿 | GR00T N1: Open Foundation Model for Humanoid Robots | 2025 | — | 2B 参数，人形机器人 |
| 23 | 前沿 | Helix: System 1 & 2 VLA for Humanoid Control | 2025 | — | 双系统架构，7B + 80M |
| 24 | 前沿 | SmolVLA: Compact VLA for Affordable Robotics | 2025 | — | 450M 参数，异步推理 |
| 25 | 前沿 | X-VLA: Cross-Embodiment via Soft Prompts | 2025 | — | 跨体态泛化 |
| 26 | 前沿 | InternVLA-M1 | 2025 | — | 空间定位 → 动作生成 |
| 27 | 前沿 | π0.5: VLA with Open-World Generalization | 2025 | — | 开放世界泛化 |
| 28 | 前沿 | FAST: Efficient Action Tokenization for VLA | 2025 | — | DCT 动作压缩 |
| 29 | 前沿 | RTC: Real-Time Control | 2025 | — | 异步推理优化 |
| 30 | 前沿 | TinyVLA: Fast Data-Efficient VLA | 2024 | RA-L 2025 | 小模型快推理 |
| 31 | 数据 | UMI: Universal Manipulation Interface | 2024 | RSS 2024 | 低成本数据收集 |
| 32 | 数据 | AgiBot World: 1M+ Trajectories, 217 Tasks | 2025 | — | 大规模高质量数据集 |
| 33 | 数据 | DROID: A Large-Scale In-the-Wild Manipulation Dataset | 2024 | — | 真实世界多样化数据 |
| 34 | 推理优化 | Fast-in-Slow: Dual-System End-to-End Trainable | 2025 | — | 端到端可训双系统 |
| 35 | RL微调 | HIL-SERL: Human-in-the-Loop Sample Efficient RL | 2024 | — | 人在回路 RL |
| 36 | RL微调 | SimpleVLA-RL: RL Fine-tuning for Autoregressive VLA | 2025 | — | 结果导向奖励 |
| 37 | 推理 | CoT-VLA: Visual Chain-of-Thought Reasoning | 2025 | — | 视觉思维链 |
| 38 | 推理 | ThinkAct: Decoupled Reasoning + Execution | 2025 | — | 推理与执行解耦 |
| 39 | 世界模型 | UniVLA: Unified AR VLA with World Modeling | 2025 | — | 世界模型训练目标 |
| 40 | 世界模型 | Cosmos Policy: Video FM as Robot Policy Backbone | 2026 | — | 视频基础模型做策略 |
| 41 | 世界模型 | Fast-WAM: Do WAMs Need Test-time Future Imagination? | 2026 | — | 推理时去掉未来想象,单次前向出动作,190ms;直击 RFP 实时性矛盾 |
| 42 | 世界模型 | WAM4D: Fast 4D World Action Model via Spatial Register Tokens | 2026 | — | 空间寄存 token 加速 4D WAM |

---

## 每周阅读计划

### Week 1：视觉基础 (Paper #1–4)

**主题**：理解 VLA 中视觉编码器的基础

| 天 | 论文 | 精读重点 | 动手任务 |
|:---:|------|----------|----------|
| Day 1–2 | #1 ViT | Patch embedding、Position encoding、Self-attention 在图像上的应用 | HuggingFace 跑 ViT 推理 |
| Day 3–4 | #2 CLIP | 对比学习、双塔结构、Zero-shot transfer | 用 CLIP 做图文匹配 demo |
| Day 5 | #3 DINOv2 | 自监督 vs 对比学习，为什么 VLA 需要 DINOv2 | 对比 CLIP vs DINOv2 特征可视化 |
| Day 6 | #4 SigLIP | Sigmoid loss vs Softmax loss，batch size 影响 | — |
| Day 7 | 整理笔记 | 建立 Obsidian 知识图谱节点，画出视觉编码器演进线 | 周报 |

**核心理解**：OpenVLA 使用 DINOv2 + SigLIP 双编码器；π0 使用 PaliGemma (内含 SigLIP)。理解这些编码器的差异是后续理解 VLA 架构的基础。

---

### Week 2：语言与多模态基础 (Paper #5–7)

**主题**：理解 VLA 中语言骨干和视觉-语言融合

| 天 | 论文 | 精读重点 | 动手任务 |
|:---:|------|----------|----------|
| Day 1–2 | #5 LLaMA 2 | 架构细节（RoPE、GQA）、Scale law | — |
| Day 3–4 | #6 LLaVA | Visual instruction tuning、MLP projector、训练流程 | 跑一个 LLaVA demo |
| Day 5–6 | #7 PaliGemma | 3B 轻量 VLM、Transfer 能力、π0 如何复用它 | — |
| Day 7 | 整理笔记 | 画出 LLM → VLM → VLA 的演进图 | 周报 |

**核心理解**：VLA 本质上是 VLM + Action Head/Expert。理解 LLaVA 的"视觉 token 注入 LLM"范式，是理解后续所有 VLA 架构的关键。

---

### Week 3：生成模型基础 (Paper #8–10)

**主题**：理解 Diffusion 和 Flow Matching，VLA 动作生成的数学基础

| 天 | 论文 | 精读重点 | 动手任务 |
|:---:|------|----------|----------|
| Day 1–2 | #8 DDPM | 前向/反向过程、ELBO、噪声预测 | 跑 toy diffusion demo |
| Day 3–4 | #9 Flow Matching | ODE 视角、条件概率路径、与 DDPM 的对比 | MIT 6.S184 Labs 1–2 |
| Day 5–6 | #10 Transfusion | AR + Diffusion 在同一 Transformer 中共存 | — |
| Day 7 | 整理笔记 | 画出 DDPM → Flow Matching → Transfusion → π0 的技术演进 | 周报 |

**核心理解**：Diffusion Policy 和 π0 分别基于 DDPM 和 Flow Matching 生成动作。Transfusion 是 π0 的架构灵感来源，理解它如何在一个模型里同时做 AR（文本）和 Diffusion（连续信号）。

**推荐课程**：[MIT 6.S184 — Introduction to Flow Matching and Diffusion Models](https://diffusion.csail.mit.edu/2025/index.html)

---

### Week 4：机器人策略方法 (Paper #11–14)

**主题**：理解 VLA 之前的策略方法，以及 Action Chunking 的核心思想

| 天 | 论文 | 精读重点 | 动手任务 |
|:---:|------|----------|----------|
| Day 1 | #11 BeT | K-means 动作离散化 + offset | — |
| Day 2–3 | #12 Diffusion Policy | 扩散模型做动作预测，Action sequence | 在笔记本 LeRobot 环境跑 Diffusion Policy eval |
| Day 4–5 | #13 ACT/ALOHA | Action Chunking、CVAE、temporal ensemble | 在笔记本 LeRobot 环境跑 ACT eval |
| Day 6 | #14 ALOHA 2 / Mobile ALOHA | 低成本硬件方案，对 Agile Robots 数据接入的启发 | — |
| Day 7 | 整理笔记 | 对比三种策略方法的优劣、适用场景 | 周报 |

**核心理解**：Action Chunking（一次预测 K 步未来动作）是后续几乎所有 VLA 的基础技术。Diffusion Policy 处理多模态动作分布的能力使其成为最流行的 action decoder。

---

### Week 5：VLA 核心架构 — 开创与奠基 (Paper #15–19)

**主题**：VLA 概念的建立和开源生态

| 天 | 论文 | 精读重点 | 动手任务 |
|:---:|------|----------|----------|
| Day 1 | #15 RT-1 | 35M 参数，FiLM conditioning，动作离散化 | — |
| Day 2–3 | #16 RT-2 | 55B VLM，动作作为文本 token，Web knowledge transfer | — |
| Day 3 | #17 OXE | 数据标准化（RLDS 格式），22 种机器人 | 浏览 OXE 数据格式 |
| Day 4–5 | #18 Octo | 27M–93M，Diffusion head，模块化设计 | — |
| Day 5–6 | #19 OpenVLA | 7B，DINOv2 + SigLIP + LLaMA 2，LoRA fine-tune | 浏览 OpenVLA 代码结构 |
| Day 7 | 整理笔记 | 画出 RT-1 → RT-2 → Octo → OpenVLA 演进图 | 周报 |

**核心理解**：RT-1（无 VLM）→ RT-2（VLM + 动作文本化）建立了 VLA 概念。Octo 和 OpenVLA 是第一批开源通用机器人策略，使社区迭代成为可能。OpenVLA 的 LoRA 微调方案是你 Month 4 实操的基础。

---

### Week 6：VLA 前沿架构 (Paper #20–26)

**主题**：当前 SOTA VLA 架构设计

| 天 | 论文 | 精读重点 | 动手任务 |
|:---:|------|----------|----------|
| Day 1–2 | #20 π0 | Flow matching + Action Expert、PaliGemma 复用、7 平台 68 任务 | — |
| Day 3 | #21 CogACT | VLM + DiT action head，只用 VLM 最后隐层 | — |
| Day 4 | #22 GR00T N1 | 2B 参数，SigLIP + Gemma，条件流匹配 | — |
| Day 5 | #23 Helix | 双系统（System 1: 80M@200Hz, System 2: 7B@7-9Hz） | — |
| Day 6 | #24 SmolVLA, #25 X-VLA, #26 InternVLA-M1 | 快速浏览：小模型/跨体态/空间定位 | — |
| Day 7 | 整理笔记 | 画出 VLA 架构分类图：Action Head vs Action Expert vs Dual System | 周报 |

**核心理解**：当前 VLA 架构可分为三类 —— (1) VLM + Action Head（CogACT, GR00T N1）只用 VLM 最后隐层；(2) VLM + Action Expert（π0）访问 VLM 内部隐层；(3) 双系统（Helix）分离快慢推理。

---

### Week 7：效率、数据与推理优化 (Paper #27–34)

**主题**：实际部署需要解决的工程问题

| 天 | 论文 | 精读重点 | 动手任务 |
|:---:|------|----------|----------|
| Day 1 | #27 π0.5 | 开放世界泛化策略 | — |
| Day 2 | #28 FAST, #29 RTC | 动作 tokenization 优化（DCT 压缩）、异步推理 | — |
| Day 3 | #30 TinyVLA | 小模型设计策略 | — |
| Day 4 | #31 UMI | 低成本数据采集（<$200 硬件） | 评估 Agile Robots 是否可用类似方案 |
| Day 5 | #32 AgiBot World, #33 DROID | 大规模数据集设计 | — |
| Day 6 | #34 Fast-in-Slow | 端到端可训双系统 | — |
| Day 7 | 整理笔记 | 数据飞轮设计初步构想 | 周报 |

**核心理解**：VLA 落地的三大瓶颈 — 推理延迟、数据规模、部署效率。FAST/RTC 解决推理速度，UMI/DROID 解决数据采集，SmolVLA/TinyVLA 解决模型大小。

---

### Week 8：RL 微调、推理与世界模型 (Paper #35–40)

**主题**：VLA 的前沿研究方向

| 天 | 论文 | 精读重点 | 动手任务 |
|:---:|------|----------|----------|
| Day 1 | #35 HIL-SERL | 人在回路 RL，sample efficient | — |
| Day 2 | #36 SimpleVLA-RL | 自回归 VLA 的 RL 微调方法 | — |
| Day 3 | #37 CoT-VLA | 视觉思维链（预测未来图像再动作） | — |
| Day 4 | #38 ThinkAct | 推理与执行解耦，RL grounding | — |
| Day 5 | #39 UniVLA | 世界模型作为训练目标 | — |
| Day 6 | #40 Cosmos Policy | 视频基础模型做机器人策略 | — |
| Day 7 | **Month 1-2 总复盘** | 更新完整知识图谱，撰写总结报告 | 总结周报 |

**核心理解**：VLA 的三个前沿方向 — (1) RL 微调突破 imitation learning 天花板；(2) 推理能力让机器人"先想后做"；(3) 世界模型让 VLA 理解物理规律。这些是你 Month 6-9 深入研究的基础。

---

## 论文 ArXiv 链接速查

| # | 论文 | ArXiv / Link |
|:---:|------|-------------|
| 1 | ViT | [2010.11929](https://arxiv.org/abs/2010.11929) |
| 2 | CLIP | [2103.00020](https://arxiv.org/abs/2103.00020) |
| 3 | DINOv2 | [2304.07193](https://arxiv.org/abs/2304.07193) |
| 4 | SigLIP | [2303.15343](https://arxiv.org/abs/2303.15343) |
| 5 | LLaMA 2 | [2307.09288](https://arxiv.org/abs/2307.09288) |
| 6 | LLaVA | [2304.08485](https://arxiv.org/abs/2304.08485) |
| 7 | PaliGemma | [2407.07726](https://arxiv.org/abs/2407.07726) |
| 8 | DDPM | [2006.11239](https://arxiv.org/abs/2006.11239) |
| 9 | Flow Matching | [2210.02747](https://arxiv.org/abs/2210.02747) |
| 10 | Transfusion | [2408.11039](https://arxiv.org/abs/2408.11039) |
| 11 | BeT | [2206.11251](https://arxiv.org/abs/2206.11251) |
| 12 | Diffusion Policy | [2303.04137](https://arxiv.org/abs/2303.04137) |
| 13 | ACT/ALOHA | [2304.13705](https://arxiv.org/abs/2304.13705) |
| 14 | Mobile ALOHA | [2401.02117](https://arxiv.org/abs/2401.02117) |
| 15 | RT-1 | [2212.06817](https://arxiv.org/abs/2212.06817) |
| 16 | RT-2 | [2307.15818](https://arxiv.org/abs/2307.15818) |
| 17 | OXE | [2310.08864](https://arxiv.org/abs/2310.08864) |
| 18 | Octo | [2405.12213](https://arxiv.org/abs/2405.12213) |
| 19 | OpenVLA | [2406.09246](https://arxiv.org/abs/2406.09246) |
| 20 | π0 | [2410.24164](https://arxiv.org/abs/2410.24164) |
| 21 | CogACT | [2411.19650](https://arxiv.org/abs/2411.19650) |
| 22 | GR00T N1 | [2503.14734](https://arxiv.org/abs/2503.14734) |
| 23 | Helix | [figure.ai/news/helix](https://www.figure.ai/news/helix) |
| 24 | SmolVLA | [2506.01844](https://arxiv.org/abs/2506.01844) |
| 25 | X-VLA | [2510.10274](https://arxiv.org/abs/2510.10274) |
| 26 | InternVLA-M1 | [2510.13778](https://arxiv.org/abs/2510.13778) |
| 27 | π0.5 | [2504.16054](https://arxiv.org/abs/2504.16054) |
| 28 | FAST | [2501.09747](https://arxiv.org/abs/2501.09747) |
| 29 | RTC | [2506.07339](https://arxiv.org/abs/2506.07339) |
| 30 | TinyVLA | [2409.12514](https://arxiv.org/abs/2409.12514) |
| 31 | UMI | [2402.10329](https://arxiv.org/abs/2402.10329) |
| 32 | AgiBot World | [2503.06669](https://arxiv.org/abs/2503.06669) |
| 33 | DROID | [2403.12945](https://arxiv.org/abs/2403.12945) |
| 34 | Fast-in-Slow | [2506.01953](https://arxiv.org/abs/2506.01953) |
| 35 | HIL-SERL | [2410.21845](https://arxiv.org/abs/2410.21845) |
| 36 | SimpleVLA-RL | [2509.09674](https://arxiv.org/abs/2509.09674) |
| 37 | CoT-VLA | [2503.22020](https://arxiv.org/abs/2503.22020) |
| 38 | ThinkAct | [2507.16815](https://arxiv.org/abs/2507.16815) |
| 39 | UniVLA | [2506.19850](https://arxiv.org/abs/2506.19850) |
| 40 | Cosmos Policy | [2601.16163](https://arxiv.org/abs/2601.16163) |

---

## 依赖关系图（Obsidian 可用 Mermaid 渲染）

```
ViT ──→ CLIP ──→ SigLIP ──→ OpenVLA ──→ π0
  │        │                    ↑          ↑
  │        └──→ LLaVA ──→ PaliGemma ──────┘
  │                ↑
  └──→ DINOv2     │
                   │
LLaMA 2 ──────────┘

DDPM ──→ Flow Matching ──→ π0
  │              ↑          ↑
  └──→ Diffusion Policy    Transfusion
              ↑
BeT ──→ ACT/ALOHA

RT-1 ──→ RT-2 ──→ OXE ──→ Octo ──→ OpenVLA ──→ π0
                                         │        │
                                         ↓        ↓
                              CogACT / GR00T N1  SmolVLA / Helix
                                                    │
                                          HIL-SERL / CoT-VLA / UniVLA
```

---

## 补充资源

### 推荐课程（有免费视频）
| 领域 | 课程 | 讲师 | 说明 |
|------|------|------|------|
| 深度学习基础 | MIT 6.S191 | Alexander Amini | 1 周速通，CNN/Transformer/生成模型 |
| 扩散与流匹配 | MIT 6.S184 | Holderrieth & Erives | **强烈推荐**，Week 3 的配套课程 |
| 计算机视觉 | Stanford CS231n | Fei-Fei Li | ViT/检测/分割，2025 版有新内容 |
| NLP/Transformer | Stanford CS224n | Christopher Manning | 词向量到 LLM |
| 深度强化学习 | UC Berkeley CS285 | Sergey Levine | 策略梯度、Model-based RL |

### GitHub 参考仓库
- [MilkClouds/awesome-vla-study](https://github.com/MilkClouds/awesome-vla-study) — 按阅读顺序排列的 VLA 论文列表
- [Psi-Robot/Awesome-VLA-Papers](https://github.com/Psi-Robot/Awesome-VLA-Papers) — 综述配套论文列表
- [jonyzhang2023/awesome-embodied-vla-va-vln](https://github.com/jonyzhang2023/awesome-embodied-vla-va-vln) — 具身 AI 全景论文库
- [MilkClouds/vla0-trl](https://github.com/MilkClouds/vla0-trl) — ~1200 行 Python 实现完整 VLA，适合快速理解

---

## Month 2 末 Checkpoint 交付物

- [ ] Obsidian 论文知识图谱（≥40 篇，含 Mermaid 依赖关系图）
- [ ] 每周周报 × 8
- [ ] 视觉编码器对比笔记（ViT / CLIP / DINOv2 / SigLIP）
- [ ] 策略方法对比笔记（BeT / Diffusion Policy / ACT）
- [ ] VLA 架构分类笔记（Action Head vs Action Expert vs Dual System）
- [ ] 在笔记本上跑通至少 2 个轻量 demo（CLIP 推理、LeRobot ACT/Diffusion Policy eval）
