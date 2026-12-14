---
id: "2026-W49-019"
type: "paper"
title: "Estimating Silenced Tokens in Quantized LLMs"
url: "https://arxiv.org/abs/2611.29536"
discovered: "2026-11-30"
published: "2026-11-22"
authors: [Giuseppe Pappalardo]
venue: "arXiv"
models: []
architectures: [transformer]
methods: []
tech: [weight-only, faithfulness-eval]
priority: "normal"
sources: [arxiv]
status: "new"
related: []
---

## 日本語要約

量子化後に **「greedy decoder が二度と選べない token」** = silenced token を scalable に見積もる。方向性チェック + 行の near-trap 上界 + 完全一致検査の 3 本で。PPL / 精度では捉えられない "語彙の損失" を測る新しい指標。

## 注目度コメント

W47 Capability Fail Under Compression / W36 SemKV と系列。**量子化 LLM の出力語彙が静かに狭まる**ことを初めて scalable に測った。Multilingual や長尾クエリの劣化評価に使える。
