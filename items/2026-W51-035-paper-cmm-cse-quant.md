---
id: "2026-W51-035"
type: paper
title: "Compression of Constant Matrix Multiplication with Column-Paired Common Subexpression-based Quantization"
url: "https://arxiv.org/abs/2612.10603"
discovered: "2026-12-14"
published: "2026-12-07"
authors: []
venue: "arxiv"
models: []
architectures: []
methods: []
tech: [weight-only, low-bit-2]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
Constant Matrix Multiplication (CMM, 固定重み行列) を CSE (Common Subexpression Elimination) × quantization で ASIC 向けに最適化。Column-pair を見て shared sub-expression を抽出する手法で、既存 CSE+quant を 10-15% 上回る回路面積削減。

## 手法
Column pair ごとに shift-add tree を構築、quant level ごとに CSE。

## 評価
- 対象モデル: Transformer 的 固定重み層
- ビット幅: W2
- 精度劣化: n/a (回路設計)
- スループット/メモリ: 面積 10-15% 削減

## 注目度コメント
ASIC hardware 設計面、GPU 推論と直接関係は薄いが分類の広がり。
