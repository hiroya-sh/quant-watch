---
id: "2026-W52-035"
type: paper
title: "Learned Rotations for Low-Bandwidth Pipeline-Parallel GRPO"
url: "https://arxiv.org/abs/2612.25732"
discovered: "2026-12-21"
published: "2026-12-16"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [qat, mixed-precision, rotation, activation-quant, low-bit-fp4, low-bit-fp8]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

通信効率的なモデル並列は低帯域ネットワーク上の RL 協調学習に必須だが、online RL は policy 自身が訓練データを生成するため aggressive な通信圧縮が特に難しい。本論文は **pipeline-parallel GRPO** での activation / activation-gradient の圧縮を調査。hybrid 量子化は中程度圧縮比で学習を保持するが、より強い圧縮は rollout quality と trainer/sampler 整合を損なう。**learned rotation** で解決。

## 手法

- Hadamard rotation を learnable に拡張、activation / gradient の outlier 方向に対称性を導入。
- rotation parameter は RL update と同時に学習、通信路での量子化誤差を分散吸収。
- pipeline parallel の各 stage 境界に rotation を挿入。

## 評価

- 対象モデル: Llama 系、GRPO (Group Relative Policy Optimization)
- ビット幅: activation FP8 / FP4
- 精度劣化: hybrid-quant baseline 比で精度保持 + 通信削減

## 注目度コメント

focus tech `rotation` と focus method `NVFP4/MXFP4` の **RL training 側応答**。W52 2612.18291 (Stochastic Rounding end-to-end low-precision RL) と対で、"量子化 × RL" の 2 軸が同週に揃う。
