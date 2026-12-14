---
id: "2026-W51-034"
type: paper
title: "Where the Weights Are: Embedding-Aware Pruning, Distillation, and Quantization of BiLSTM Sentiment Classifiers"
url: "https://arxiv.org/abs/2612.11281"
discovered: "2026-12-14"
published: "2026-12-07"
authors: []
venue: "arxiv"
models: []
architectures: []
methods: []
tech: [weight-only, low-bit-4]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
BiLSTM sentiment classifier を **embedding の冗長性を利用した pruning + distillation + W4 量子化**で 30-50 倍小型化。モバイル/組み込み向け。LLM ではないが量子化手法の BiLSTM 側適用。

## 手法
Embedding 行の importance scoring → pruning → 学生 BiLSTM に distill → W4 PTQ。

## 評価
- 対象モデル: BiLSTM-100 (sentiment)
- ビット幅: W4
- 精度劣化: F1 -0.5 以内
- スループット/メモリ: 30-50x 削減

## 注目度コメント
LLM focus ではないが週報の分類広がりとして。
