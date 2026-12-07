---
id: "2026-W50-046"
type: paper
title: "GraphGram: Compressing LLM Input Embeddings with Shared Spelling Graphs"
url: "https://arxiv.org/abs/2612.07240"
discovered: "2026-12-07"
published: "2026-12-04"
authors: [Chenyang Zhao]
venue: "arXiv (cs.CL)"
models: [Qwen/Qwen3]
architectures: [transformer]
methods: []
tech: []
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
LLM は token ごとに input vector を持ち、spelling が近い token も独立に行を保持。**GraphGram は token の "exact spelling" から input row を再構築**する。同じ "ordered parts" を共有する spelling は hidden 表現を再利用。Qwen3.8-27B で、選択された dense ASCII/Latin 行は完全な GraphGram 展開の 35.5 倍のバイトを消費する(= GraphGram 側が 35.5× 圧縮)。

## 手法
- **Shared spelling graph**:token spelling を graph として表現、共通 part の hidden state を共有。
- **Exact reconstruction**:tokenizer / decoder は変更なし。
- 選択行のみ適用(全 vocab ではない)。

## 評価
- 対象モデル: Qwen3.8-27B
- 圧縮率: 35.5× on selected ASCII/Latin rows

## 注目度コメント
input embedding 圧縮は weight 量子化とは独立軸。語彙が巨大なモデル(DeepSeek V4 / GLM-5.3 等)で lossless に近い削減が可能なら価値あり。
