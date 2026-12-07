---
id: "2026-W50-037"
type: paper
title: "Native Compressed Attention: Trainable Attention with Non-Uniform KV Compression"
url: "https://arxiv.org/abs/2612.00550"
discovered: "2026-12-07"
published: "2026-11-30"
authors: [Yaosheng Fu]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-compression-non-quant]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
training-free KV 圧縮は既存モデルの KV を縮めるが、DeepSeek の Compressed Sparse Attention(CSA)は "pretraining の段階から" 圧縮 attention を導入する。**Native Compressed Attention (NCA)** は trainable attention メソッドで、**non-uniform な KV 圧縮**(位置 / 層ごとに異なる圧縮率)を学習する。CSA より柔軟な圧縮スケジュールを可能にする。

## 手法
- **Trainable non-uniform compression**:位置と層ごとに学習可能な圧縮係数。
- **CSA との差分**:CSA の uniform 圧縮に対し、NCA は分布適応型。

## 評価
- 長文脈 LLM(具体モデルは本文)
- 精度/メモリ trade-off を CSA + training-free 系と比較

## 注目度コメント
DeepSeek CSA の competitor。量子化とは異なる "軽量化" 戦略だが、同じ context window scalability 課題に答える。
