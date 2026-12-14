---
id: "2026-W51-026"
type: paper
title: "Armint: Efficient INT8 Transformer Training on LineShine's Many-Core Armv9 CPUs"
url: "https://arxiv.org/abs/2612.14517"
discovered: "2026-12-14"
published: "2026-12-09"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [low-bit-fp8, qat]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
Armv9 (NEON + SME) の many-core CPU 上で **INT8 Transformer training** を実装する Armint。Dot-product dpi 系の命令で GEMM を INT8 化し、BF16 ベースライン比で 1.6-1.9x スループット、LineShine の 192-core プラットフォームで 1B クラスを CPU だけで訓練。

## 手法
SME (Scalable Matrix Extension) の 2D タイル命令と NEON INT8 を組み合わせた GEMM、BF16 accum を SVE レジスタに保持。

## 評価
- 対象モデル: 1B 相当 LLM
- ビット幅: W8A8 training
- 精度劣化: ~BF16 同等
- スループット/メモリ: BF16 比 1.6-1.9x

## 注目度コメント
CPU-side INT8 training。vLLM v0.35.0 / bitsandbytes 0.51.0 で CPU 側の BF16/int8 強化と連動。
