---
id: "2026-W51-033"
type: paper
title: "MiniMax-H3 on Ascend NPUs: Comprehensive Optimization for Efficient Deployment"
url: "https://arxiv.org/abs/2612.09934"
discovered: "2026-12-14"
published: "2026-12-06"
authors: []
venue: "arxiv"
models: [MiniMaxAI/MiniMax-M3]
architectures: [moe, hybrid]
methods: []
tech: [moe-quant, kv-cache-quant, low-bit-fp8]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
MiniMax-H3 (本家論文) を **華為 Ascend 910B NPU** 向けに FP8 weight + INT8 KV + MoE tuning でデプロイ。NVIDIA 外の NPU で MiniMax-H3 をフルスループット動作させた最初のレポート。

## 手法
Ascend の Cube unit に合わせて FP8 weight を re-pack、INT8 KV は group=32。MoE expert を 8-way TP で配置。

## 評価
- 対象モデル: MiniMax-H3
- ビット幅: W8A16 + KV INT8
- 精度劣化: 公開ベンチで NVIDIA 側と同等
- スループット/メモリ: 910B で 480 tokens/s decode

## 注目度コメント
NVIDIA 外 HW の MoE + FP8 + INT8 KV 実装レポート。TRT-LLM の MiniMax-H3 対応 (本週 002) と対で、HW 多様化の文脈。
