---
id: "2026-W49-027"
type: "paper"
title: "Kameleo: In-Situ Activation-Precision Selection for Bit-Serial LLM Accelerators"
url: "https://arxiv.org/abs/2611.25971"
discovered: "2026-11-30"
published: "2026-11-19"
authors: [Robin Geens, Thomas Debelle, Marian Verhelst]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [activation-quant, weight-only, mixed-precision]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

bit-serial LLM 加速器の layer/operator ごとの activation 精度は従来 offline で PPL から探索されるが、モデル / workload 変化で silently 劣化する。Kameleo は **in-situ (推論中) に精度を選択**し、量子化感度を実時間で追跡。

## 注目度コメント

W49-023 (PLoQ, prompt-adaptive activation) と対になる **HW 側の prompt 単位精度切替**。bit-serial HW のロードマップ上重要。
