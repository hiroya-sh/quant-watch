---
id: "2026-W49-031"
type: "paper"
title: "TempQuant: Learning Adaptive Temperatures for Quantized Language Models"
url: "https://arxiv.org/abs/2611.22128"
discovered: "2026-11-30"
published: "2026-11-17"
authors: [Mukund Athmaram, Liang Ma, Manoj Rao]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [TempQuant]
tech: [weight-only, activation-quant]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

量子化は model を **平均的に "温める"**ため、sampling temperature / top-p が full-precision より影響大。TempQuant は **sampling 温度を学習**して量子化と decoding 設定を同時に合わせる。

## 注目度コメント

W49-022 (Vulnerability Window) と同様の "aggregate では見えない分布 shift" を decoding 側から捉える。RL / agentic WL で量子化モデルを使う際に実用的な調整軸。
