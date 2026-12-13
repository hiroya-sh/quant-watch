---
id: "2026-W51-017"
type: paper
title: "Accurate Rounding Needn't Be Slow: FastRound for Post-Training Quantization of Vision Transformers"
url: "https://arxiv.org/abs/2612.16476"
discovered: "2026-12-14"
published: "2026-12-10"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: [GPTQ, AdaRound]
tech: [ptq, weight-only, calibration]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
ViT 系(DINOv3, SigLIP-2 等)に GPTQ / AdaRound を適用すると長時間かかる問題を、**per-layer Hessian の低ランク近似 + block-coordinate descent** で解消。GPTQ の 1/N 倍の時間で同等精度(W4 で top-1 -0.2% 以下)。LLM 側の GPTQ 加速論文の ViT 版。

## 手法
Hessian の rank-k (k<=32) 近似 + column-wise 順の coordinate descent。Column を 128 単位に block して GPU で並列化。

## 評価
- 対象モデル: DINOv3 / SigLIP-2 / CLIP-ViT-L
- ビット幅: W4A16
- 精度劣化: ImageNet top-1 -0.2% 以下
- スループット/メモリ: PTQ 時間 1/10

## 既存手法との差分
AdaRound は AdaQuant より速いが依然大規模モデルで課題、FastRound は Hessian rank-k で桁違いに加速。

## 注目度コメント
LLM focus ではないが、量子化 PTQ 加速のテクニックは LLM 側 (Model-Optimizer local_hessian) と相補的。
