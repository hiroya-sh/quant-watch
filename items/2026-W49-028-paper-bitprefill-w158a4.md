---
id: "2026-W49-028"
type: "paper"
title: "BitPrefill: W1.58A4 Tensor-Core Acceleration for Compute-Bound LLM Prefill"
url: "https://arxiv.org/abs/2611.26657"
discovered: "2026-11-30"
published: "2026-11-18"
authors: [Fang Chen, Xuming Chen, Sanmukh Kuppannagari]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, activation-quant, low-bit-1bit, low-bit-4]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

低 bit 推論の実装は decode (memory-bound) 用に最適化されており、**prefill (compute-bound) は BF16 Tensor Core で動いている**ことが多い。W1.58 (ternary) × A4 を **native INT4 GEMM Tensor Core** で実行する演算子を提案し、long-context や multimodal など prefill 比率の高い WL を低 bit で捌く。

## 注目度コメント

long-context / multimodal で prefill TTFT が支配的なため、W47 の 1.58 bit 系 Micaela と layering 可能。Blackwell 時代の活性化 4bit 運用の決定的ピース。
