---
id: "2026-W49-024"
type: "paper"
title: "A Continuous Relaxation of Quantization-Aware Training"
url: "https://arxiv.org/abs/2611.27056"
discovered: "2026-11-30"
published: "2026-11-20"
authors: [Kartikeya Bhardwaj, Mohammed Almousa, Chaitanya Mullapudi]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [qat, low-bit-2, per-channel]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

2bit / sub-2bit の channelwise QAT は loss 曲面が平坦で saddle に陥る。bit precision を **動的に連続変化**させる緩和を導入し、平坦領域を通過。

## 注目度コメント

W28 系の超低ビット QAT の後継。NVFP4 / MXFP4 の PTQ 側が成熟する中、2-bit 以下は QAT 側で底上げする流れ。
