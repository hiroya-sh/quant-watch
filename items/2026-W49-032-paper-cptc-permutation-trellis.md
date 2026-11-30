---
id: "2026-W49-032"
type: "paper"
title: "Computed Permutation Trellis Coding: Near-Optimal Quantization from Two Multiplications and a 64-Byte Table"
url: "https://arxiv.org/abs/2611.22019"
discovered: "2026-11-30"
published: "2026-11-17"
authors: [Muhammed Fatih Balın]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [CPTC]
tech: [weight-only, low-bit-3, low-bit-4]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

trellis code は値を joint 符号化して INT4/FP4 の情報理論ロスを取り戻すが、decoder が巨大 LUT か制約付きハッシュを要した。CPTC は **state を 2 回乗算し top-bit を 64-byte table index にする** decoder で、near-optimal を実現。

## 注目度コメント

trellis 系 (W27 Block-GTQ, W47 TQIR, W49 NariQ) の **軽量 decoder の最終形**候補。llama.cpp / mlx / GPTQModel への移植可能性が高く、配布 format 候補になりうる。
