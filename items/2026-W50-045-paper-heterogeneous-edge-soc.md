---
id: "2026-W50-045"
type: paper
title: "Optimizing LLM Inference on Heterogeneous Edge SoCs with Operator-Level Controls"
url: "https://arxiv.org/abs/2612.05714"
discovered: "2026-12-07"
published: "2026-12-03"
authors: [Hanzhang Ma, Qianjun Zheng, Bohua Zou]
venue: "arXiv (cs.AR)"
models: []
architectures: [transformer]
methods: []
tech: []
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
エッジ SoC(CPU + NPU)での on-device LLM 推論は privacy/latency/energy で魅力的だが、CPU-NPU heterogeneity の活用は難しい。matrix multiplication(MM)の性能は tensor geometry とアクセラレータ configuration で大きく変動し、NPU の addressable memory も限定的。本論文は **2 段の shape-aware MM 配置フレーム** を提案。Stage 1 で shape → device 選択、Stage 2 で operator-level control を発行。

## 手法
- **Stage 1: shape-aware placement**:MM shape に応じて CPU か NPU か選ぶ。
- **Stage 2: operator-level controls**:kernel tuning + memory footprint 制約。

## 評価
- 対象 SoC: heterogeneous CPU-NPU
- スループット: dense 配置より改善

## 注目度コメント
エッジ量子化推論の実装系論文。Snapdragon / Dimensity / M 系 NPU などで量子化モデルを走らせる現場の参考。
