---
id: "2026-W49-011"
type: "paper"
title: "A Differential Computing Accelerator for LLM Inference Leveraging Bit-Slice Transition Sparsity"
url: "https://arxiv.org/abs/2611.34630"
discovered: "2026-11-30"
published: "2026-11-25"
authors: [Yifan Wang, Zetao Guo, You Xiao]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, mixed-precision, low-bit-4]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

bit-slice アーキテクチャの LLM 加速器で、**低位 slice の密な領域にも cluster 構造があること (bit-slice transition sparsity)**を利用し、**低位 bit の reuse**で GEMM を加速する "differential computing" 設計。従来は高位 slice の sparsity を使うのが主流だった。

## 注目度コメント

LLM GEMM のバイト単位処理を更に微細な bit 単位で見た最適化。短期では HW 実装依存だが、INT4/INT8 weight のレンジ利用率を上げる示唆として押さえる。
