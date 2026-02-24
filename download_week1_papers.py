"""
VLA Team Lead 学习计划 — Week 1 论文批量下载脚本
下载目标文件夹: D:\project\VLA_Papers\Week1

使用方法:
    1. 将此脚本放到 D:\project\VLA_Papers\ 目录下
    2. 运行: python download_week1_papers.py

论文列表 (Week 1: 视觉基础):
    #1 ViT   - An Image is Worth 16x16 Words (2020)
    #2 CLIP  - Learning Transferable Visual Models (2021)
    #3 DINOv2 - Learning Robust Visual Features (2023)
    #4 SigLIP - Sigmoid Loss for Language Image Pre-Training (2023)
"""

import os
import urllib.request
import sys
import time

# ============================================================
# 配置区
# ============================================================
BASE_DIR = r"D:\project\VLA_Papers"
WEEK_DIR = os.path.join(BASE_DIR, "Week1")

PAPERS = [
    {
        "id": "01",
        "filename": "01_ViT_An_Image_is_Worth_16x16_Words.pdf",
        "url": "https://arxiv.org/pdf/2010.11929",
        "title": "ViT: An Image is Worth 16x16 Words",
        "arxiv": "2010.11929",
    },
    {
        "id": "02",
        "filename": "02_CLIP_Learning_Transferable_Visual_Models.pdf",
        "url": "https://arxiv.org/pdf/2103.00020",
        "title": "CLIP: Learning Transferable Visual Models",
        "arxiv": "2103.00020",
    },
    {
        "id": "03",
        "filename": "03_DINOv2_Learning_Robust_Visual_Features.pdf",
        "url": "https://arxiv.org/pdf/2304.07193",
        "title": "DINOv2: Learning Robust Visual Features without Supervision",
        "arxiv": "2304.07193",
    },
    {
        "id": "04",
        "filename": "04_SigLIP_Sigmoid_Loss_for_Language_Image_PreTraining.pdf",
        "url": "https://arxiv.org/pdf/2303.15343",
        "title": "SigLIP: Sigmoid Loss for Language Image Pre-Training",
        "arxiv": "2303.15343",
    },
]

# ============================================================
# 下载逻辑
# ============================================================
def download_paper(paper, dest_dir):
    """下载单篇论文 PDF"""
    filepath = os.path.join(dest_dir, paper["filename"])

    if os.path.exists(filepath):
        print(f"  [跳过] 已存在: {paper['filename']}")
        return True

    print(f"  [下载中] {paper['title']}")
    print(f"           arxiv: {paper['arxiv']}")

    try:
        req = urllib.request.Request(
            paper["url"],
            headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"},
        )
        with urllib.request.urlopen(req, timeout=60) as response:
            data = response.read()

        with open(filepath, "wb") as f:
            f.write(data)

        size_mb = len(data) / (1024 * 1024)
        print(f"  [完成] {paper['filename']} ({size_mb:.1f} MB)")
        return True

    except Exception as e:
        print(f"  [失败] {paper['title']}: {e}")
        return False


def main():
    print("=" * 60)
    print("  VLA 学习计划 — Week 1 论文下载")
    print("  目标文件夹:", WEEK_DIR)
    print("=" * 60)
    print()

    # 创建目录
    os.makedirs(WEEK_DIR, exist_ok=True)
    print(f"[✓] 文件夹已就绪: {WEEK_DIR}\n")

    # 逐篇下载
    success = 0
    failed = 0

    for paper in PAPERS:
        ok = download_paper(paper, WEEK_DIR)
        if ok:
            success += 1
        else:
            failed += 1
        time.sleep(1)  # 对 arxiv 友好，间隔 1 秒
        print()

    # 汇总
    print("=" * 60)
    print(f"  下载完成!  成功: {success}  失败: {failed}")
    print(f"  文件位置: {WEEK_DIR}")
    print("=" * 60)

    if failed > 0:
        print("\n提示: 如果下载失败，可能是网络问题，请重新运行脚本（已下载的会自动跳过）。")
        sys.exit(1)


if __name__ == "__main__":
    main()