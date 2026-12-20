---
id: "2026-W52-032"
type: paper
title: "Certify with Cheap Keys, Attend with Exact Ones: Shadow-Key Mass Certificates for Sparse Attention"
url: "https://arxiv.org/abs/2612.23910"
discovered: "2026-12-21"
published: "2026-12-15"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [sparse-attention, kv-cache-quant, low-bit-4]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

sparse attention は skip した key の attention mass を bounding して certify できるが、既存の summary-based bound は全 key をその summary の最大 score で数えるため、大半の key を exact 計算せざるを得ない。本論文は **Penumbra**: skipped key を **4-bit shadow key + 格納済み error norm** で bound する。各 skipped key に quantization error 幅の score interval を割当。branch-and-bound で semantic chunk の tree を分割、low-precision scoring で絞って決定、attend は exact precision で実行。

## 手法

- 全 key の 4-bit copy (shadow) と error norm を保持。
- skipped key は shadow score の interval で bound、exact calc は少数の attend key のみ。
- branch-and-bound 探索で tree node を split / sharpen / select、low-precision で chunk 評価。

## 評価

- 対象モデル: standard long-context LLM
- 精度劣化: baseline sparse attention + 完全 exact 比で速度向上、精度 ≈ exact

## 注目度コメント

focus `kv-cache-quant` の **"量子化を certify に使う"** 発想。Shadow key は key quantization の副産物を活用、W52 2612.21533 (Learned Sink Rounding) と並ぶ "quantization の用途拡張" 例。
