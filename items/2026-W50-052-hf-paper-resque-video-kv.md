---
id: "2026-W50-052"
type: hf-paper
title: "ReSQue: Representative Surrogate Query for Streaming Video KV Cache Compression"
url: "https://huggingface.co/papers/2611.41446"
arxiv_url: "https://arxiv.org/abs/2611.41446"
discovered: "2026-12-07"
published: "2026-12-01"
authors: []
hf_upvotes: 17
models: []
architectures: [transformer]
methods: []
tech: [kv-cache-compression-non-quant, long-context-quant]
priority: normal
sources: [hf-papers, arxiv]
status: new
related: []
---

## 日本語要約
streaming video 理解で MLLM は future question が来る前に KV cache を圧縮せねばならず、relevant information の喪失リスクがある。**ReSQue(Representative Surrogate Query)** は "将来の質問に必要な情報を残す reusable query" を直接学習。**Oracle attention**(全ての future question に対する attention の平均)の higher-scoring token を優遇保持することが expected attention retention を最大化することを示し、実運用ではその surrogate として calibration video の question attention 平均を target として、head-level query vector を直接最適化。

## 手法
- **Oracle attention 定式化**:future question 分布における平均 attention。
- **Target attention(surrogate)**:校正動画の question attention 平均。
- **Head-level query optimization**:surrogate に合わせて head ごとに query を最適化。

## 評価
- 対象: streaming video MLLM
- KV 削減と task score の trade-off

## HF Papersでの注目度
- upvote 数: 17
- streaming video + KV 圧縮の組み合わせで現場のニーズが高い。

## 注目度コメント
PACE(GUI)、VP-OBS(VLM token pruning)と並ぶ MLLM KV 圧縮の最新研究。
