# 论文依赖关系图

```mermaid
graph TD
    subgraph 视觉基础
        ViT["#1 ViT"]
        CLIP["#2 CLIP"]
        DINOv2["#3 DINOv2"]
        SigLIP["#4 SigLIP"]
    end

    subgraph 语言与多模态
        LLaMA2["#5 LLaMA 2"]
        LLaVA["#6 LLaVA"]
        PaliGemma["#7 PaliGemma"]
    end

    subgraph 生成模型
        DDPM["#8 DDPM"]
        FM["#9 Flow Matching"]
        TF["#10 Transfusion"]
    end

    subgraph 策略方法
        BeT["#11 BeT"]
        DP["#12 Diffusion Policy"]
        ACT["#13 ACT/ALOHA"]
    end

    subgraph VLA核心
        RT1["#15 RT-1"]
        RT2["#16 RT-2"]
        Octo["#18 Octo"]
        OpenVLA["#19 OpenVLA"]
        pi0["#20 π0"]
    end

    ViT --> CLIP --> SigLIP
    ViT --> DINOv2
    CLIP --> LLaVA
    LLaMA2 --> LLaVA --> PaliGemma
    SigLIP --> OpenVLA
    DINOv2 --> OpenVLA
    DDPM --> DP
    DDPM --> FM --> TF --> pi0
    BeT --> ACT
    RT1 --> RT2 --> Octo --> OpenVLA
    PaliGemma --> pi0
    OpenVLA --> pi0
```
