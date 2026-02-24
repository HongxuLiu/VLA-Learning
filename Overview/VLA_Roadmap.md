# VLA 40 篇论文学习路线图

## 阶段概览
| 周 | 主题 | 论文数 |
|:---:|------|:---:|
| Week 1 | 视觉基础 | 4 |
| Week 2 | 语言与多模态 | 3 |
| Week 3 | 生成模型基础 | 3 |
| Week 4 | 机器人策略方法 | 4 |
| Week 5 | VLA 核心架构 | 5 |
| Week 6 | VLA 前沿架构 | 7 |
| Week 7 | 效率、数据与推理优化 | 8 |
| Week 8 | RL、推理与世界模型 | 6 |

## 全部 40 篇论文

### 基础组件 (1-10)
| # | 论文 | ArXiv | 周 |
|:---:|------|-------|:---:|
| 1 | ViT | 2010.11929 | W1 |
| 2 | CLIP | 2103.00020 | W1 |
| 3 | DINOv2 | 2304.07193 | W1 |
| 4 | SigLIP | 2303.15343 | W1 |
| 5 | LLaMA 2 | 2307.09288 | W2 |
| 6 | LLaVA | 2304.08485 | W2 |
| 7 | PaliGemma | 2407.07726 | W2 |
| 8 | DDPM | 2006.11239 | W3 |
| 9 | Flow Matching | 2210.02747 | W3 |
| 10 | Transfusion | 2408.11039 | W3 |

### 策略方法 (11-14)
| # | 论文 | ArXiv | 周 |
|:---:|------|-------|:---:|
| 11 | BeT | 2206.11251 | W4 |
| 12 | Diffusion Policy | 2303.04137 | W4 |
| 13 | ACT/ALOHA | 2304.13705 | W4 |
| 14 | Mobile ALOHA | 2401.02117 | W4 |

### VLA 核心 (15-20)
| # | 论文 | ArXiv | 周 |
|:---:|------|-------|:---:|
| 15 | RT-1 | 2212.06817 | W5 |
| 16 | RT-2 | 2307.15818 | W5 |
| 17 | OXE | 2310.08864 | W5 |
| 18 | Octo | 2405.12213 | W5 |
| 19 | OpenVLA | 2406.09246 | W5 |
| 20 | π0 | 2410.24164 | W6 |

### 前沿进展 (21-40)
| # | 论文 | ArXiv | 周 |
|:---:|------|-------|:---:|
| 21 | CogACT | 2411.19650 | W6 |
| 22 | GR00T N1 | 2503.14734 | W6 |
| 23 | Helix | figure.ai/news/helix | W6 |
| 24 | SmolVLA | 2506.01844 | W6 |
| 25 | X-VLA | 2510.10274 | W6 |
| 26 | InternVLA-M1 | 2510.13778 | W6 |
| 27 | π0.5 | 2504.16054 | W7 |
| 28 | FAST | 2501.09747 | W7 |
| 29 | RTC | 2506.07339 | W7 |
| 30 | TinyVLA | 2409.12514 | W7 |
| 31 | UMI | 2402.10329 | W7 |
| 32 | AgiBot World | 2503.06669 | W7 |
| 33 | DROID | 2403.12945 | W7 |
| 34 | Fast-in-Slow | 2506.01953 | W7 |
| 35 | HIL-SERL | 2410.21845 | W8 |
| 36 | SimpleVLA-RL | 2509.09674 | W8 |
| 37 | CoT-VLA | 2503.22020 | W8 |
| 38 | ThinkAct | 2507.16815 | W8 |
| 39 | UniVLA | 2506.19850 | W8 |
| 40 | Cosmos Policy | 2601.16163 | W8 |

## 依赖关系图

```mermaid
graph LR
    ViT --> CLIP --> SigLIP --> OpenVLA --> pi0
    ViT --> DINOv2 --> OpenVLA
    CLIP --> LLaVA --> PaliGemma --> pi0
    LLaMA2 --> LLaVA
    DDPM --> DiffusionPolicy
    DDPM --> FlowMatching --> pi0
    FlowMatching --> Transfusion --> pi0
    BeT --> ACT
    RT1 --> RT2 --> OXE --> Octo --> OpenVLA
    OpenVLA --> CogACT
    OpenVLA --> SmolVLA
    pi0 --> GR00T_N1
    pi0 --> Helix
    pi0 --> pi0.5
```
