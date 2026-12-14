---
id: "2026-W49-026"
type: "paper"
title: "NariQ: Sub-3-Bit Quantization for Long-Horizon Agentic Tasks"
url: "https://arxiv.org/abs/2611.26157"
discovered: "2026-11-30"
published: "2026-11-19"
authors: [Doyeob Kim]
venue: "arXiv"
models: [Qwen/Qwen3]
architectures: [transformer]
methods: [NariQ]
tech: [weight-only, low-bit-2, low-bit-3, long-context-quant]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

既存 2.5-3.0bit 量子化は短い web text + PPL で校正されるが、**100K+ token の agent session では BF16 の 72% しかタスクを解けない**。NariQ は **BF16 model が agent 内で生成したトークンで校正する trellis-coded PTQ**。Qwen3.8-27B 3.0bit/2.5bit で BF16 近傍。

## 注目度コメント

W26-27 の trellis quantization 系 (TQIR, Block-GTQ) と同系統、**agent 用途の calibration 分布**という視点が新しい。Qwen3.8 系の agent 評価に直結。
