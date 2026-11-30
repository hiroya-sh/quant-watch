---
id: "2026-W49-014"
type: "paper"
title: "AVQ-Attention-2: Adaptive Vector-Quantized Attention with Exact Local Blocks and Linear-Cost Training"
url: "https://arxiv.org/abs/2611.32989"
discovered: "2026-11-30"
published: "2026-11-24"
authors: [Winfried van den Dool, Patrick Forré, Amir Habibian]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [sparse-attention, kv-cache-compression-non-quant, long-context-quant]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

attention を vector-quantize する系統 (AVQ-Attention) の後継。**codeword ではなく cluster の mean を key に使う**、**exact local block と合流**、**training も O(NM) に**。O(N^2) → O(NM) のまま品質を回復。

## 注目度コメント

KV 量子化ではなく **KV 側を codebook 表現に落とす** 路線。W47 MiSTiQ の "codebook を VQ でなく trellis + MX で置換" と対照。長 context 時代の attention 設計の対案として押さえる。
