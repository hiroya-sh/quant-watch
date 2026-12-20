---
id: "2026-W52-045"
type: paper
title: "Distinct Semantic IDs for Generative Retrieval via Collision Separation with Stage-Aware Quantized Residuals"
url: "https://arxiv.org/abs/2612.27569"
discovered: "2026-12-21"
published: "2026-12-14"
authors: []
venue: "arxiv"
models: []
architectures: [transformer]
methods: []
tech: [calibration]
priority: normal
sources: [arxiv]
status: new
related: []
---

## 日本語要約

generative retrieval / recommendation は RQ-VAE が生成する短い code 列 (semantic ID) を decode する。RQ-VAE は複数 item (unseen 含む) に同じ SID を割当てることがあり、retrieval で正しく生成しても対象 item を特定できず collision が精度を下げる。本論文は **DSCS (Direct SID Collision Separation)**: SID を共有する item の encoding を引き離す RQ-VAE 学習目的を提案。

## 手法

- stage-aware residual quantization の各段階で collision pair を検出、encoding を引き離す loss を追加。
- 高強度では collision 減少 + reconstruction 悪化のトレードオフ、低強度なら reconstruction 保持しつつ collision 削減。

## 評価

- 対象タスク: generative retrieval (RQ-VAE + decoder)
- metric: unique SID 率、retrieval accuracy

## 注目度コメント

focus 外。W52 2612.21769 PPVQ (HF paper, 43 up) と並ぶ "VQ / RQ-VAE tokenizer 学習" の 2 本同時着地。
