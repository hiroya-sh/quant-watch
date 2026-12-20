---
id: "2026-W52-020"
type: paper
title: "Coda: Efficient Long-Context LLM Serving via Lossless KV Cache Offloading"
url: "https://arxiv.org/abs/2612.22688"
discovered: "2026-12-21"
published: "2026-12-14"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, kv-cache-compression-non-quant, lossless-compression, speculative-decoding]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約

Long-context LLM 推論は sequence 長とともに KV cache が GPU メモリを食い潰す。KV offloading (hierarchical KV caching) で host memory を使って GPU 容量を拡張できるが、host-GPU 間帯域がボトルネック。既存の offloading は lossy sparsity / quantization で traffic を削減するが token 品質を損なう。Coda は **self-speculative decoding と hierarchical KV caching を co-design** し、**lossless** で serving する engine。

## 手法

- **Self-speculative decoding**: 同一モデル内で draft/verify を分離、draft 時は KV cache の一部のみ必要。
- **Hierarchical KV caching**: full KV は host memory、GPU は recent/active KV のみ (hot tier)。
- **Co-design**: speculative draft が host → GPU の KV 転送帯域要件を減らす (draft は近傍 KV のみ消費)、verify は hot tier で full attention。
- 結果: lossless に token 品質保持しつつ host-GPU 帯域を offloading engine 比で削減。

## 評価

- 対象モデル: Llama / Qwen 系 long-context (本文参照)
- ビット幅: KV は full precision (lossless の意味)
- スループット/メモリ: 既存 offloading engine (CachedAttention, FlexGen 系) 比で throughput 改善 (abstract)

## 既存手法との差分

- 既存: lossy KV (quantization / eviction) で GPU メモリ拡大。
- Coda: speculative decoding の性質 (draft は小、verify は大) を活かし **lossless** で offloading。

## 注目度コメント

**強推し**。focus tech `kv-cache-quant` 隣接の "lossless" 側の答え。本週 vLLM 側では v0.35.0 (W51) の prefix cache / FlashInfer NVLink one-sided all2all と対、host-GPU 帯域 bottleneck の新アプローチ。TRT-LLM rc7 (W52-001) の Mooncake cold-page codec (lossy TurboQuant) との対比で、"lossless vs lossy offloading" の両翼が揃った週。
