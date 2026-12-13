---
id: "2026-W51-020"
type: paper
title: "Trajectory-Aware Precision Scheduling for FP4 Attention in Video Diffusion Transformers"
url: "https://arxiv.org/abs/2612.13017"
discovered: "2026-12-14"
published: "2026-12-08"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: [NVFP4, MXFP4]
tech: [low-bit-fp4, mixed-precision, diffusion-llm-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
Video Diffusion Transformer (DiT 系) の attention を FP4 (NVFP4/MXFP4) で動かすとき、**ノイズ除去 trajectory の中盤だけが FP4 で破綻する**ことを定量し、その region のみ FP8 に動的 escalate する trajectory-aware schedule を提案。Wan 2.2 / CogVideoX 相当で FVD 変化 <= 1.5%。

## 手法
Diffusion step ごとに activation の outlier norm を測り、閾値越えで FP8 escalate。中盤 20-30% が escalate 対象で、残りは FP4 のまま。

## 評価
- 対象モデル: Wan 2.2 / CogVideoX-5B
- ビット幅: 平均 FP4.4 相当
- 精度劣化: FVD 変化 <= 1.5%
- スループット/メモリ: 平均 attention 時間 1/2

## 既存手法との差分
既存 diffusion 量子化は全 step 同一 bit、trajectory 側の局所性を使わない。本論文は "どの step が壊れやすいか" を利用。

## 注目度コメント
NVFP4 focus の video / diffusion 版、TRT-LLM v1.4.0rc6 の Wan 2.2 FP8 (本週 002) と直接対応。
