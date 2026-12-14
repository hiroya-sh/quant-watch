---
id: "2026-W51-018"
type: paper
title: "ASIQ: Adaptive-Scale Integer Quantization and FeFET-RRAM Computing-in-Memory Co-Design for Accurate Low-Bit Transformers"
url: "https://arxiv.org/abs/2612.16186"
discovered: "2026-12-14"
published: "2026-12-10"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [low-bit-4, low-bit-3, mixed-precision]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
FeFET-RRAM の **計算誤差分布 (非正規、drift あり)** を考慮して integer quant の scale を adaptive に選ぶ ASIQ。Transformer を 3-bit CIM 上で動かすときの精度崩壊を、drift-aware scale search で Llama-3-125M クラスで 0.5% 以内に収める。

## 手法
Scale 探索時に RRAM cell の drift model を入れた objective を解く。weight を 3-bit、accum を 8-bit に固定。

## 評価
- 対象モデル: 小規模 Transformer (BERT-base, Llama-3-125M)
- ビット幅: W3
- 精度劣化: 0.5% 以内
- スループット/メモリ: CIM 回路の energy 1/5

## 既存手法との差分
既存 CIM 量子化は idealized device、ASIQ は drift 込み。

## 注目度コメント
エッジ CIM 向け、GPU/CUDA 直接の意義は低いが分類の広がりとして。
