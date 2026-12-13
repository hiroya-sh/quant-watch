---
id: "2026-W51-013"
type: paper
title: "SuBitKV: Sub-Bit KV Cache Compression for Autoregressive Video Generation"
url: "https://arxiv.org/abs/2612.15740"
discovered: "2026-12-14"
published: "2026-12-09"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-quant, low-bit-1bit, diffusion-llm-quant, long-context-quant]
priority: high
sources: [arxiv]
status: new
related: []
---

## 日本語要約
自己回帰型 video 生成モデル(Sora / CogVideoX 系)の long KV を **サブビット** (~0.6-0.9 bit/token) まで圧縮する SuBitKV。video の時間軸冗長性を利用し、同一フレーム内の patch token の KV を "共通 codebook + 1-bit residual" で表現。既存の INT4 KV / NVFP4 と比べて、video 生成特有の "時間方向の繰り返し" を明示的に利用した点が新しい。16K video token で memory 6-8x 削減し FVD 変化 <= 2%。

## 手法
Frame ごとに **shared VQ codebook + per-token 1-bit sign residual**、cross-frame では temporal predictor で codebook ずれを log-space で保存。prefill 時に 8-token chunk で codebook update、decode は 1-bit residual のみ更新。

## 評価
- 対象モデル: CogVideoX-5B / Mochi-1 相当 の autoregressive video LLM
- ビット幅: KV 平均 0.6-0.9 bit/token
- 精度劣化: FVD 変化 <= 2%、16K video token
- スループット/メモリ: KV memory 6-8x 削減

## 既存手法との差分
既存 VQ-VAE KV は static codebook で時間方向冗長性を使わず 2 bit 下限、SuBitKV は "frame=chunk" の自然粒度で VQ を update する点が autoregressive video 特有。

## 注目度コメント
focus kv-cache-quant の video 側適用。VLA / diffusion-LLM 系の KV 量子化は W24-25 (SplitQ-VLM, Q-ARVD) から継続、本週も VLM/video-gen の KV が厚い週。
