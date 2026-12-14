---
id: "2026-W49-049"
type: "hf-model"
title: "RadixArk/DaisyRose-27B-NVFP4 (GDN-Attn 派生あり)"
url: "https://huggingface.co/RadixArk/DaisyRose-27B-NVFP4"
discovered: "2026-11-30"
published: "2026-11-18"
base_model: "DaisyRose-27B"
models: []
architectures: [transformer, gla]
methods: [NVFP4]
tech: [weight-only, low-bit-fp4]
priority: "normal"
sources: [hf-models]
status: "new"
related: []
---

## 日本語要約

**RadixArk/DaisyRose-27B-NVFP4** (DL 1,922)。waseigo/DaisyRose-27B-NVFP4-MTP-GGUF (314) と **Enntity/DaisyRose-27B-NVFP4-GDN-Attn** (0 DL だが興味深い派生、**GDN attention 変種**) がペア。GDN は Gated DeltaNet 系で、NVFP4 × GDN の組合せは本週初出。

## 量子化仕様

- ベースモデル: DaisyRose-27B
- 量子化手法: NVFP4
- 派生: NVFP4-MTP-GGUF (MTP + GGUF)、NVFP4-GDN-Attn (GDN 置換)

## 注目度コメント

**GDN attention × NVFP4** は W47 の Kimi-K3.1-Pro (K3 の MLA → DSA 置換) に続く、attention 機構置換 + NVFP4 の潮流。Hiroya の mamba/GLA プロジェクトに繋がる可能性あり。
