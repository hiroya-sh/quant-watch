---
id: "2026-W52-040"
type: paper
title: "Quantization-Aware Non-Linear Primitives: A Self-Contained RVV ISA Extension for AI Inference"
url: "https://arxiv.org/abs/2612.21969"
discovered: "2026-12-21"
published: "2026-12-14"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [activation-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

aggressive 量子化と massively parallel tensor engine が GEMM を加速させる中、non-linear (softmax / GELU / silu / layer norm) が bottleneck に浮上。既存の programmable 解は 1 function targeting, CSR 設定必須, flexibility 低下のいずれか。本論文は **RISC-V Vector (RVV) 拡張 ISA** に量子化対応 non-linear primitive を追加、CSR 無しで flexible。

## 手法

- RVV に dequant/activation/requant の融合 primitive を追加、FP8/FP16/INT8 共通。
- CSR なし = loop body の自由記述、将来の non-linear に対応しやすい。

## 評価

- RISC-V 対応 edge SoC 想定、cycle-accurate simulation
- 速度: 既存 scalar non-linear 比で大幅加速

## 注目度コメント

HW 寄りだが、量子化 LLM の edge (RISC-V board) 推論には影響。vLLM の主戦場外だが、将来 llama.cpp RISC-V backend との交差点として記録。
