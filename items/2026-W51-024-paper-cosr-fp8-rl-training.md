---
id: "2026-W51-024"
type: paper
title: "CoSR: Memory-Efficient FP8 Training for Multitask Reinforcement Learning"
url: "https://arxiv.org/abs/2612.10972"
discovered: "2026-12-14"
published: "2026-12-07"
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
Multitask RL ポストトレーニング (RLHF / GRPO) を FP8 のみで安定実行する CoSR。既存の FP8 training が RL の高分散勾配で不安定になる問題を、**scale buffer の共有 (CoSR = Co-Shared Rescale)** と task-aware gradient clipping で解決。32B 規模の RL post を FP8 forward+backward で 2-2.3x メモリ削減。

## 手法
Task ごとの rescale scalar を buffer に共有 → scale の揺れを smoothing。Gradient の task-side clipping で outlier task の影響を抑制。

## 評価
- 対象モデル: Qwen3-32B-Reasoner
- ビット幅: FP8 forward + FP8 backward (BF16 optimizer)
- 精度劣化: RL reward 同等
- スループット/メモリ: forward+backward memory -55%

## 注目度コメント
FP8 training の RL 延長。vLLM v0.35.0 の RL post-training serving と合わせて議論可能。
