---
id: "2026-W49-009"
type: "paper"
title: "EchoMoE: Efficient Expert Parallelism via Activation Compression (Communicate the Change)"
url: "https://arxiv.org/abs/2611.22215"
discovered: "2026-11-30"
published: "2026-11-17"
authors: [Fengyuan Liu, Jay Gala, Siva Reddy, Dzmitry Bahdanau]
venue: "arXiv"
models: []
architectures: [moe, transformer]
methods: []
tech: [moe-quant, activation-quant, mixed-precision]
priority: "high"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

MoE の expert parallelism で **dispatch / combine の allreduce に流す activation の "変化量" だけを低精度で送る EchoMoE**。既存 MoE に **約 8,500× 少ないトークンで retrofit** でき、interconnect を bottleneck から外す lightweight 改修。

## 手法

- 観察: transformer block は residual stream を**更新**するので、送るべきは hidden state 全体ではなく "Δ" に近い量
- EchoMoE: 残差更新の低ランク/低精度圧縮を allreduce の両端で適用
- full pretraining の ~1/8500 の tokens で retrofit 可能 (post-training 寄り)

## 評価

- 対象: MoE モデル (expert parallel)
- 削減: dispatch / combine の通信量
- 精度: activation compression による劣化が従来比で小さい

## 既存手法との差分

W47 GC-MoE (SM120 FP8×FP4 block-scaled MMA) は **compute 側**、本論文は **interconnect 側**。vLLM v0.34.0 の "GEMM + communication+norm fusions (#65438, #64638)" や TRT-LLM の MegaMoE AlltoAll と相補。

## 注目度コメント

**focus = moe-quant** 直撃。MoE 推論は compute より AlltoAll で詰まることが W47 vLLM/TRT-LLM の note からも明らか。**retrofit コストが低い**点が運用上重要。
