---
id: "2026-W49-021"
type: "paper"
title: "Exploring the Potential of Ultra-Low-Bit Inference on LLM Accelerators"
url: "https://arxiv.org/abs/2611.27561"
discovered: "2026-11-30"
published: "2026-11-20"
authors: [Hao Wang, Yang Shi, Jiageng Shi]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, low-bit-2, low-bit-3]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

VQ による ultra-low-bit 圧縮は codebook lookup が LLM 加速器の dataflow と不整合で、専用 HW が必要とされてきた。本論文は **systolic-array LLM 加速器が既に VQ を実行できる primitive を持つ**と主張し、既存 HW で ultra-low-bit を動かす設計を提案。

## 注目度コメント

VQ 系超低ビット (W47 TQIR / W49 HADVQ) の実行 HW 議論。既存のテンソルコアで動くなら実展開は加速する。
