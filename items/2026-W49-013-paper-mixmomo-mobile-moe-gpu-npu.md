---
id: "2026-W49-013"
type: "paper"
title: "MixMoMo: Accelerating Extra-Large MoE Inference with Mixed-Precision GPU-NPU Execution on Mobile Devices"
url: "https://arxiv.org/abs/2611.33981"
discovered: "2026-11-30"
published: "2026-11-25"
authors: [Hailong Zou, Maoliang Li, Taohong Han]
venue: "arXiv"
models: []
architectures: [moe]
methods: []
tech: [moe-quant, mixed-precision, weight-only]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

スマホで動く extra-large MoE を **mobile GPU + NPU の二段 execution** で捌く MixMoMo。offline metric と routing score では expert の量子化感度を正しく推定できないため、オンラインの感度評価と bit 割当を併用。

## 注目度コメント

W36 の llm-compressor REAP / W47 TraceKV と並び、「on-device MoE をどう畳むか」の実装系。Qwen3.8 / Gemma-4 MoE 系の mobile 展開に接続する枠組み。
