---
id: "2026-W49-002"
type: "paper"
title: "Fast 4-bit KV-Cache Decoding on Hopper GPUs: Why Existing Kernels Are Slow and How to Fix Them"
url: "https://arxiv.org/abs/2611.30027"
discovered: "2026-11-30"
published: "2026-11-23"
authors: [Jian Zhang]
venue: "arXiv"
models: []
architectures: [transformer]
methods: [NVFP4]
tech: [kv-cache-quant, low-bit-fp4, paged-attention]
priority: "high"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

**H200 上で vLLM の NVFP4 KV path (FlashInfer decode) は FP8 より最大 1.7× 遅い**ことを NVBit で計測し、原因が「issue budget を 2-6× 超過」「ロード/デコード/MMA の serialize」にあると特定。TMA producer + 2 compute warpgroup の overlap + register-resident decoded tiles で **ピーク帯域の 67-75% を達成、11 shape 全てで 1.12-1.49× 高速化**。

## 手法

- Hopper には FP4 HW がなく、4bit KV は SW デコードが必須
- NVBit instruction count で既存 kernel の bottleneck を精密測定
- 新 kernel: (1) TMA warp が L2 からロード、(2) cache を書込時にレイアウト、(3) 行列オペランド swap で small query group が padding 不要

## 評価

- 対象モデル: バッチ 32-128 の reasoning / long-context 想定
- ビット幅: 4-bit KV (NVFP4)
- 精度劣化: カーネルは bit-exact 置換
- スループット: 11 shape 全てで 1.12-1.49× vs FlashInfer NVFP4

## 既存手法との差分

W47 llama.cpp v1.0.0 の CUDA FP8 vec FA kernel は FP8 側、本論文は NVFP4 KV を Hopper で動かすときの参考実装。vLLM NVFP4 KV path の **既知の遅さ**を数値で定量化した初の論文。

## 注目度コメント

**focus = kv-cache-quant** に完全一致。vLLM v0.34.0 の NVFP4 KV を H200 で速くしたい実装案件に直結。W47 FP4 Pretraining と合わせ、NVFP4 の量産運用のネックが「kernel 側だった」ことを示す重要論文。
