---
id: "2026-W52-048"
type: paper
title: "ReAdam: Reformulating Adam for Low-bit Quantization"
url: "https://arxiv.org/abs/2612.29311"
discovered: "2026-12-21"
published: "2026-12-17"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [qat, mixed-precision, low-bit-4, low-bit-fp8]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

Adam は model 学習で非常に効果的、first/second moment で learning rate を parameter ごとに調整。だが moment 保持は memory footprint を大幅増加。既存の memory-efficient optimizer は Adam の optimizer state 表現を維持したまま first/second moment を独立量子化する。しかしこの raw moment は bounded でなく outlier に弱いため、精緻で memory-intensive な量子化が必要。**ReAdam** は Adam を別の等価形に reformulate、量子化しやすい bounded quantity を使う。

## 手法

- Adam 更新を bounded ratio で reformulate、first/second moment の生値ではなく正規化量を保存。
- bounded quantity は simple uniform quantizer (int4/int8) で十分。
- optimizer state memory を Adam 比で大幅削減。

## 評価

- 対象モデル: Llama / Mistral 系 fine-tuning
- 精度: Adam と同等の convergence、state memory 削減

## 注目度コメント

QAT / low-bit fine-tuning の底上げ。W52 2612.24385 SALTQ (saliency-allocated low-bit trainability) / 2612.18291 Stochastic Rounding end-to-end low-precision RL と合わせて "量子化 × trainability" 3 本連続。
