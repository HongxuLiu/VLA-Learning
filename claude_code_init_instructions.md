# Claude Code 初始化指令：VLA 学习项目

## 任务
在 `D:\project\VLA_Papers` 下初始化一个完整的 VLA 论文学习项目，包含 Obsidian vault、论文 PDF 存储、下载脚本。

## 目录结构

```
D:\project\VLA_Papers/
├── .obsidian/                     # Obsidian 配置（创建空目录即可）
├── Templates/                     # Obsidian 模板
│   ├── Paper_Reading_Template.md  # 论文精读模板
│   ├── Concept_Template.md        # 概念笔记模板
│   └── Weekly_Review_Template.md  # 周报模板
├── Papers/                        # 论文笔记（按周）
│   ├── Week01/
│   ├── Week02/
│   ├── Week03/
│   ├── Week04/
│   ├── Week05/
│   ├── Week06/
│   ├── Week07/
│   └── Week08/
├── Concepts/                      # 概念笔记（按类别）
│   ├── Vision/                    # ViT, CLIP, DINOv2, SigLIP 等
│   ├── Language/                  # LLM, VLM 相关
│   ├── Action/                    # Diffusion Policy, Flow Matching, Action Chunking 等
│   └── Architecture/             # VLA, Dual System 等
├── Weekly/                        # 周报
├── Overview/                      # 总览文档
│   ├── VLA_Roadmap.md            # 总路线图（内容见下方）
│   └── Paper_Dependency_Graph.md  # 论文依赖关系图（内容见下方）
├── PDFs/                          # 论文 PDF 存储（按周）
│   ├── Week01/                    # 已有4篇PDF（ViT, CLIP, DINOv2, SigLIP）
│   ├── Week02/
│   ├── Week03/
│   ├── Week04/
│   ├── Week05/
│   ├── Week06/
│   ├── Week07/
│   └── Week08/
├── Scripts/                       # 工具脚本
│   └── download_papers.py         # 论文批量下载脚本（内容见下方）
├── CLAUDE.md                      # Claude Code 项目上下文
└── README.md                      # 项目说明
```

## 关键文件内容

### 1. CLAUDE.md（Claude Code 读取的项目上下文）

```markdown
# VLA Team Lead 学习计划

## 项目背景
这是一个 VLA（Vision-Language-Action）方向的 12-18 个月学习计划。
当前处于 Month 1-2 阶段，目标是精读 40 篇核心论文并建立 Obsidian 知识图谱。

## 用户背景
- 在职：Agile Robots，有软件开发 + 视觉算法 + 机器人背景
- 硬件：笔记本 RTX 3000 Ada 8GB / A6000×5 服务器 240GB VRAM
- 每天 2 小时学习时间
- 用中文交流，保留英文技术术语

## 项目结构
- Templates/: Obsidian 模板，勿修改
- Papers/: 论文笔记，按 Week 分文件夹
- Concepts/: 概念笔记，按类别分
- Weekly/: 周报
- PDFs/: 论文 PDF 原文
- Scripts/: 工具脚本

## 常用操作
- 生成论文笔记：使用 Templates/Paper_Reading_Template.md 模板
- 生成概念笔记：使用 Templates/Concept_Template.md 模板
- 下载论文：python Scripts/download_papers.py
- 每日 commit：git add -A && git commit -m "daily: YYYY-MM-DD"
```

### 2. Templates/Paper_Reading_Template.md

```markdown
---
aliases: [{{short_name}}]
tags: [paper, {{layer}}, {{status}}]
arxiv: "{{arxiv_id}}"
year: {{year}}
venue: "{{venue}}"
date_read: {{date}}
rating: /5
---

# {{paper_title}}

> **一句话总结**：

## 📋 基本信息
| 项目 | 内容 |
|------|------|
| 作者 |  |
| 机构 |  |
| ArXiv |  |
| 代码 |  |
| 层级 | `基础` / `策略` / `VLA核心` / `前沿` |
| 前置论文 | [[]] |
| 后续论文 | [[]] |

## 🎯 核心贡献 (3 句话以内)
1. 
2. 
3. 

## 🏗️ 架构
### 输入 → 处理 → 输出
- **输入**：
- **骨干网络**：
- **输出**：

### 关键设计选择
| 设计点 | 本文方案 | 为什么这样选 |
|--------|---------|-------------|
|  |  |  |

## 🔑 关键概念
- **概念 A**：
- **概念 B**：

## 📐 核心公式
$$

$$
> 直觉解释：

## 📊 关键实验结果
| 方法 | 指标 | 结果 |
|------|------|------|
|  |  |  |

## 🔗 与其他论文的关系
- **vs [[]]**：
- **启发了 [[]]**：

## 💡 个人思考
### 对我的 VLA 项目有什么启发？
- 

## ❓ 未解决的疑问
- [ ] 
```

### 3. Templates/Concept_Template.md

```markdown
---
aliases: [{{concept_en}}]
tags: [concept, {{category}}]
created: {{date}}
---

# {{concept_cn}} ({{concept_en}})

## 一句话解释
> 

## 直觉理解
> 用类比或图解帮助理解

## 数学定义
$$

$$

## 在 VLA 中的作用
- **用在哪里**：
- **为什么重要**：
- **哪些模型用了它**：[[]], [[]]

## 代码片段
```python
# 最简实现 / 调用方式
```

## 相关概念
- [[]] — 区别：
- [[]] — 联系：
```

### 4. Templates/Weekly_Review_Template.md

```markdown
---
tags: [weekly-review]
week: {{week_number}}
date: {{date}}
mood: /5
---

# Week {{week_number}} 周报

## ✅ 完成内容
### 论文阅读
- [ ] [[]] — ⭐ /5
- [ ] [[]] — ⭐ /5

### 动手实践
- [ ] 

## 🧠 本周关键收获
1. 
2. 
3. 

## ❓ 遗留问题
- [ ] 

## 📋 下周计划
| 天 | 论文 / 任务 |
|:---:|------------|
| Day 1 |  |
| Day 2 |  |

## 💬 心理状态
- 精力: /5
- 动力: /5
```

### 5. Overview/VLA_Roadmap.md

```markdown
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
```

### 6. Overview/Paper_Dependency_Graph.md

```markdown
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
```

### 7. Scripts/download_papers.py

生成一个批量下载脚本，包含全部 40 篇论文的 ArXiv PDF 链接，按周分文件夹存储到 `PDFs/` 目录。使用 `urllib` 下载，支持断点续传（已下载的跳过）。论文列表：

```python
PAPERS = {
    "Week01": [
        ("01_ViT.pdf", "https://arxiv.org/pdf/2010.11929"),
        ("02_CLIP.pdf", "https://arxiv.org/pdf/2103.00020"),
        ("03_DINOv2.pdf", "https://arxiv.org/pdf/2304.07193"),
        ("04_SigLIP.pdf", "https://arxiv.org/pdf/2303.15343"),
    ],
    "Week02": [
        ("05_LLaMA2.pdf", "https://arxiv.org/pdf/2307.09288"),
        ("06_LLaVA.pdf", "https://arxiv.org/pdf/2304.08485"),
        ("07_PaliGemma.pdf", "https://arxiv.org/pdf/2407.07726"),
    ],
    "Week03": [
        ("08_DDPM.pdf", "https://arxiv.org/pdf/2006.11239"),
        ("09_Flow_Matching.pdf", "https://arxiv.org/pdf/2210.02747"),
        ("10_Transfusion.pdf", "https://arxiv.org/pdf/2408.11039"),
    ],
    "Week04": [
        ("11_BeT.pdf", "https://arxiv.org/pdf/2206.11251"),
        ("12_Diffusion_Policy.pdf", "https://arxiv.org/pdf/2303.04137"),
        ("13_ACT_ALOHA.pdf", "https://arxiv.org/pdf/2304.13705"),
        ("14_Mobile_ALOHA.pdf", "https://arxiv.org/pdf/2401.02117"),
    ],
    "Week05": [
        ("15_RT1.pdf", "https://arxiv.org/pdf/2212.06817"),
        ("16_RT2.pdf", "https://arxiv.org/pdf/2307.15818"),
        ("17_OXE.pdf", "https://arxiv.org/pdf/2310.08864"),
        ("18_Octo.pdf", "https://arxiv.org/pdf/2405.12213"),
        ("19_OpenVLA.pdf", "https://arxiv.org/pdf/2406.09246"),
    ],
    "Week06": [
        ("20_pi0.pdf", "https://arxiv.org/pdf/2410.24164"),
        ("21_CogACT.pdf", "https://arxiv.org/pdf/2411.19650"),
        ("22_GR00T_N1.pdf", "https://arxiv.org/pdf/2503.14734"),
        ("24_SmolVLA.pdf", "https://arxiv.org/pdf/2506.01844"),
        ("25_X-VLA.pdf", "https://arxiv.org/pdf/2510.10274"),
        ("26_InternVLA-M1.pdf", "https://arxiv.org/pdf/2510.13778"),
    ],
    "Week07": [
        ("27_pi0.5.pdf", "https://arxiv.org/pdf/2504.16054"),
        ("28_FAST.pdf", "https://arxiv.org/pdf/2501.09747"),
        ("29_RTC.pdf", "https://arxiv.org/pdf/2506.07339"),
        ("30_TinyVLA.pdf", "https://arxiv.org/pdf/2409.12514"),
        ("31_UMI.pdf", "https://arxiv.org/pdf/2402.10329"),
        ("32_AgiBot_World.pdf", "https://arxiv.org/pdf/2503.06669"),
        ("33_DROID.pdf", "https://arxiv.org/pdf/2403.12945"),
        ("34_Fast-in-Slow.pdf", "https://arxiv.org/pdf/2506.01953"),
    ],
    "Week08": [
        ("35_HIL-SERL.pdf", "https://arxiv.org/pdf/2410.21845"),
        ("36_SimpleVLA-RL.pdf", "https://arxiv.org/pdf/2509.09674"),
        ("37_CoT-VLA.pdf", "https://arxiv.org/pdf/2503.22020"),
        ("38_ThinkAct.pdf", "https://arxiv.org/pdf/2507.16815"),
        ("39_UniVLA.pdf", "https://arxiv.org/pdf/2506.19850"),
        ("40_Cosmos_Policy.pdf", "https://arxiv.org/pdf/2601.16163"),
    ],
}
```

### 8. README.md

```markdown
# VLA Team Lead 学习计划

12-18 个月成为 VLA 方向 Team Lead 的系统学习项目。

## 当前阶段
Month 1-2：论文精读（40 篇核心论文）

## 快速开始
1. 用 Obsidian 打开此文件夹作为 Vault
2. 安装插件：Templater, Dataview
3. 下载论文：`python Scripts/download_papers.py`
4. 从 Week 1 第一篇 ViT 开始阅读

## 工具链
| 用途 | 工具 |
|------|------|
| 论文精读 / 概念问答 | Claude Project |
| 代码 / 文件管理 / 环境搭建 | Claude Code |
| 笔记 / 知识图谱 | Obsidian (本 vault) |
| 实验管理 | wandb |
| 进度追踪 | GitHub 热力图 + 周报 |
```

## 初始化后的额外操作
1. `git init` 并做首次 commit
2. 创建 `.gitignore`，排除 `PDFs/` 和 `.obsidian/workspace.json`
3. 运行 `python Scripts/download_papers.py` 下载全部论文 PDF
