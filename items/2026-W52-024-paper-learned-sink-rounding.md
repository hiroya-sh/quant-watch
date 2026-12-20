---
id: "2026-W52-024"
type: paper
title: "Round the Sink, Not the Basis: Learned Sink Rounding for Low-Bit LLM Quantization"
url: "https://arxiv.org/abs/2612.21533"
discovered: "2026-12-21"
published: "2026-12-14"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [rotation, ptq, weight-only, outlier-handling, low-bit-4]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

低ビット PTQ は学習済み orthogonal rotation (learned basis) が固定 Hadamard より精度を保つが、**dense rotation が何を学んでいるか** は不透明だった。本論文は bidirectional attribution across architecture / bit width / method で、global rotation の主作用が **単一の near-input-invariant 位置 (attention sink)** に集中し、static discrete code の選択に等しいと指摘。さらに sink を full precision に保持すれば dense rotation の大半は不要と示す。**Learned Sink Rounding (LSR)** は sink のみ学習 + basis は固定 Hadamard という単純化を提案。

## 手法

- Bidirectional attribution: 入力 → rotation → 出力の gradient 経路を双方向解析。
- Attention sink 位置に rotation エネルギの大部分が集中することを 3 architecture × 4 bit width × 3 method で統計確認。
- LSR: sink の rounding 戦略だけ学習 (basis は fixed Hadamard)、dense learned basis を廃止。
- dense rotation の計算オーバーヘッド (QuaRot / SpinQuant 系) を削減しつつ精度保持。

## 評価

- 対象モデル: Llama-3 / Mistral / Gemma 系 (本文参照)
- ビット幅: 4 bit weight-only (W4A16)
- 精度劣化: SpinQuant / QuaRot と同等、計算コスト削減

## 既存手法との差分

- 既存 SpinQuant / QuaRot: dense learned orthogonal rotation、計算コスト大。
- LSR: sink rounding のみ学習 + fixed Hadamard basis = **dense learned rotation 不要**という発見。

## 注目度コメント

**強推し**。focus tech `rotation` の **"dense rotation の必要性を問い直す"** 論文で、計算コスト削減の実用価値高い。llm-compressor 0.16.0 (W52-006) の AWQ dynamic mapping + Gemma4 対応と対で、"rotation なしで AWQ 相当精度を達成" の経路が成立する可能性。
