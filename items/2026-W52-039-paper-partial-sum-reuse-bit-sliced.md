---
id: "2026-W52-039"
type: paper
title: "Selective Partial Sum Reuse for Bit-Sliced Matrix Multiplication"
url: "https://arxiv.org/abs/2612.22645"
discovered: "2026-12-21"
published: "2026-12-14"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, low-bit-4]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

bit-slicing は量子化 DNN の GEMM を shift-and-add に置き換え、bit-level sparsity を活用する。しかし bit-level sparsity 単体では加算の半分程度しか削減できない。従来の partial-sum 再利用は全 bit-vector pattern をカバーするルーティング or 指数関数的 LUT が必要で、HW 予算下でスケールしない。本論文は **selective partial-sum reuse** で中間 cardinality の reuse pattern のみ残す。

## 手法

- bit-vector pattern の発生確率分布を学習、frequent pattern のみ reuse storage に保持。
- HW overhead ∝ storage size、full reuse を近似しつつ scalability を確保。

## 評価

- 量子化 DNN (W8A8 / W4A4)、accelerator simulation
- 加算削減: full-reuse に近い削減率、HW cost は 1 桁小

## 注目度コメント

HW/accelerator 向け。vLLM / TRT-LLM の実機運用には即座の影響小、将来 accelerator 選定時の参考。
