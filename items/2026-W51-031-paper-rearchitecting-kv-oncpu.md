---
id: "2026-W51-031"
type: paper
title: "Rearchitecting the KV Cache for On-CPU LLM Serving"
url: "https://arxiv.org/abs/2612.12029"
discovered: "2026-12-14"
published: "2026-12-07"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, kv-cache-compression-non-quant, paged-attention]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
CPU-only LLM serving で KV cache をキャッシュ階層 (L2 / L3 / DRAM) に合わせて再設計。INT8 KV + L2 locality-aware paging で CPU serving スループット 2-3x。

## 手法
AVX-512 の cache line 単位で KV を page、L2 fit page を prioritize するスケジューラ。

## 評価
- 対象モデル: Llama-3-8B
- ビット幅: INT8 KV
- 精度劣化: 既存 INT8 KV と同じ
- スループット/メモリ: CPU serving 2-3x

## 注目度コメント
On-CPU inference。bitsandbytes 0.51.0 の CPU LLM.int8() 改善と連動。
