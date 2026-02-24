#!/usr/bin/env python3
"""批量下载 VLA 学习计划中的 40 篇论文 PDF。

已下载的文件会自动跳过，支持断点续传。
用法：python Scripts/download_papers.py
"""

import os
import urllib.request
import time
from pathlib import Path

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

# 项目根目录
ROOT = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT / "PDFs"


def download_paper(week: str, filename: str, url: str) -> None:
    """下载单篇论文，已存在则跳过。"""
    dest = PDF_DIR / week / filename
    if dest.exists() and dest.stat().st_size > 1000:
        print(f"  [跳过] {filename} (已存在)")
        return

    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"  [下载] {filename} ← {url}")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as resp, open(dest, "wb") as f:
            f.write(resp.read())
        print(f"  [完成] {filename} ({dest.stat().st_size / 1024:.0f} KB)")
    except Exception as e:
        print(f"  [失败] {filename}: {e}")
        if dest.exists():
            dest.unlink()


def main():
    total = sum(len(papers) for papers in PAPERS.values())
    downloaded = 0
    skipped = 0
    failed = 0

    print(f"=== VLA 论文下载器 ===")
    print(f"共 {total} 篇论文，保存到 {PDF_DIR}\n")

    for week, papers in sorted(PAPERS.items()):
        print(f"\n--- {week} ---")
        for filename, url in papers:
            dest = PDF_DIR / week / filename
            existed = dest.exists() and dest.stat().st_size > 1000
            download_paper(week, filename, url)

            if existed:
                skipped += 1
            elif (dest.exists() and dest.stat().st_size > 1000):
                downloaded += 1
            else:
                failed += 1

            # 避免被 ArXiv 限流
            if not existed:
                time.sleep(2)

    print(f"\n=== 完成 ===")
    print(f"新下载: {downloaded} | 已跳过: {skipped} | 失败: {failed}")


if __name__ == "__main__":
    main()
