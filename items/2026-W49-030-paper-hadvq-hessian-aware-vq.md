---
id: "2026-W49-030"
type: "paper"
title: "HADVQ: Hessian Aware Directional Vector Quantization"
url: "https://arxiv.org/abs/2611.22721"
discovered: "2026-11-30"
published: "2026-11-17"
authors: [Daniil Li, Mars Davletshin, Vadim Klyzhenko]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [HADVQ]
tech: [weight-only, low-bit-2, low-bit-3, block-wise]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

ultra-low-bit 量子化で感度の高い channel が劣化する問題に対し、**random preconditioning → polar 座標 → direction と magnitude を分離** して量子化。direction は E8 格子由来の構造 codebook で表現。

## 注目度コメント

W36 Transforms Great Inversion の方向性 (低 bit は "平坦化" が正解) と結ぶ理論的 VQ。W49-021 (Ultra-Low-Bit Accelerator) と layering 可能。
