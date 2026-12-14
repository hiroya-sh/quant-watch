---
id: "2026-W51-029"
type: paper
title: "Rolling KV Caches for Efficient Streaming Inference of Time-Series Foundation Models"
url: "https://arxiv.org/abs/2612.14237"
discovered: "2026-12-14"
published: "2026-12-09"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, kv-cache-eviction, long-context-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
時系列基盤モデル (Chronos, Moirai 相当) の streaming 推論向けに、固定窓の rolling KV cache を quantization 併用で設計。古いウィンドウは INT4 KV で、新しいウィンドウは INT8 KV のミックス。

## 手法
Window boundary で INT8 → INT4 への downgrade、attention sink は FP16 で保存。

## 評価
- 対象モデル: Chronos-base
- ビット幅: KV 4-6 bit mixed
- 精度劣化: forecast MAPE +0.5% 以内
- スループット/メモリ: KV memory 3-4x 削減

## 注目度コメント
時系列 FM 側の KV 量子化は少ないので分類の広がりとして記録。
