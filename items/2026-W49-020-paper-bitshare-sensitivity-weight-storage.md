---
id: "2026-W49-020"
type: "paper"
title: "BitShare: Sensitivity-Aware Binning and Bit Sharing for Compacting LLM Weight Storage"
url: "https://arxiv.org/abs/2611.28607"
discovered: "2026-11-30"
published: "2026-11-21"
authors: [Qiuyu Ren, Sudipta Paria, Aritra Dasgupta]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, mixed-precision, per-channel, block-wise]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

group-wise 整数量子化は group 内の全 weight を同精度で格納するが、**入力 channel 単位の感度が異なる**。BitShare は **sensitivity-aware binning** で group を 3 bin に分け、感度の低い weight が bit を共有するレイアウトで codebook-free に compact 化。

## 注目度コメント

GPTQModel v7.11 系の変動 bit MoE と方向性が一致。W47 LazyWeights (配布を壊さず Huffman) と近傍。weight 配布サイズを更に下げる方向。
