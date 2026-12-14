---
id: "2026-W50-053"
type: hf-paper
title: "Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents"
url: "https://huggingface.co/papers/2611.39694"
arxiv_url: "https://arxiv.org/abs/2611.39694"
discovered: "2026-12-07"
published: "2026-12-01"
authors: []
hf_upvotes: 14
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-compression-non-quant, latent-compaction]
priority: normal
sources: [hf-papers, arxiv]
status: new
related: []
---

## 日本語要約
Looped Transformer は固定 parameter 数で計算深さをスケールするが、通常の attention では KV cache が recursion depth に線形増加する。同じ sequence を処理する recursion 間で KV 表現は **shared + recursion-specific** 情報に分解可能。memory-sharing policy を pretraining 中に学習すると、simulated storage 圧下で **早期 KV は広範に再利用され、中間表現は依然有用**。これを踏まえ KV 表現を **shared base + stage-specific compact latents** に分離、物理層をまたいで base を共有することで、KV ストレージ削減 + モデル品質向上。

## 手法
- **Shared base latents**:複数 recursion / 物理層をまたいで共有。
- **Stage-specific compact latents**:recursion ごとに小さな追加表現。
- **Pretraining-learned sharing policy**:学習時に何を共有するか決定。

## 評価
- 対象: Looped Transformer with varying recursion depth
- KV 削減率 + perplexity

## HF Papersでの注目度
- upvote 数: 14

## 注目度コメント
[[items/2026-W50-050-paper-ced-loop|CED-Loop]] と並ぶ Looped Transformer 系最新研究。固定 parameter + 深さスケールの文脈で KV を抑える方向性。
