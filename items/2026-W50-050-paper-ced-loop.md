---
id: "2026-W50-050"
type: paper
title: "CED-Loop: Depth Looping for Memory-Bound Decoder Inference"
url: "https://arxiv.org/abs/2612.07005"
discovered: "2026-12-07"
published: "2026-12-04"
authors: [Xinyu Nan, Zinan Wang, He Huang]
venue: "arXiv (cs.LG)"
models: []
architectures: [transformer]
methods: []
tech: [latent-compaction]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約
長文脈エージェント推論で prefill-decode(PD)分離が標準化。Causal Encoder-Decoder(CED)は encoder/decoder 分割で prefill を半減するが、decoder が encoder の global KV を再利用する構造上、**少数トークンのために全モデル重みを読む bandwidth-bound な prefill tail** を導入する。Looped Transformer は parameter 保存を r 倍圧縮。CED-Loop は **CED + Loop の融合で "decoder 側を浅く + depth loop で深さを稼ぐ"** memory-bound decode を狙う。

## 手法
- **CED 継承**:encoder-decoder 分離で prefill 半減。
- **Depth looping on decoder**:少層 decoder を複数回 loop、parameter を圧縮。

## 評価
- 対象: long-context agentic inference
- memory bandwidth 削減 + accuracy 維持

## 注目度コメント
CED / Looped Transformer の融合論文。decode を memory-bound として扱うアプローチ。
