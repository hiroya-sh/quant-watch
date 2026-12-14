---
id: "2026-W50-033"
type: paper
title: "CARVE: Efficient Cache-Fused RAG with Task-Aware Recomputation and KV-Scaling"
url: "https://arxiv.org/abs/2612.01288"
discovered: "2026-12-07"
published: "2026-12-01"
authors: [Yanting Chen, Shijie Yu, Leyi Yang]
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
RAG は retrieved context が増えると full-prompt prefill の TTFT が悪化。既存の cache-stitching(chunk 単位 KV を request 時に繋ぐ)は cross-chunk 相互作用を失う。**CARVE は task-aware に "何を再計算するか" を選ぶ + KV-scaling で安価に補正**する cache-fused RAG。task 種別によって必要な cross-chunk 情報が異なる点を利用。

## 手法
- **Task-aware recomputation**:task 種別ごとに再計算対象 span を選択。
- **KV-scaling 補正**:chunk 境界の attention mismatch を scaling で軽減。

## 評価
- 対象ワークロード: RAG 各種 downstream task
- スループット: TTFT 削減 + accuracy 維持

## 注目度コメント
RAG serving の KV cache 効率化。sglang hicache(MXFP8 KV page storage)との組み合わせで実運用に乗せる想定。
